"""Build or search the word index from the Git staging area."""

import argparse
import io
import posixpath
import re
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath
from urllib.parse import quote
from xml.parsers import expat


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = "research/words"
SOURCES = {".md", ".bib", ".cff", ".nls", ".nlogox", ".xml", ".py", ".ps1", ".java"}
VOLUMES = ("ab", "cd", "efg", "hijkl", "mno", "pqr", "st", "uvwxyz")
OMIT = set("a an and are as at be been being by for from in is of on or "
           "that the this to was were with".split())
PUNCTUATION = str.maketrans({"’": "'", "‐": "-", "‑": "-", "–": "-"})
WORD = re.compile(r"[^\W_]+(?:[-_'][^\W_]+)*")
URL = re.compile(r"https?://[^\s<>`]+", re.I)


def staged():
    # Read the exact staged blobs in one batch, including on Windows.
    entries = subprocess.check_output(["git", "ls-files", "--stage", "-z"], cwd=ROOT)
    blobs = {}
    for entry in entries.rstrip(b"\0").split(b"\0"):
        if not entry:
            continue
        meta, name = entry.split(b"\t", 1)
        mode, oid, stage = meta.split()
        path = name.decode("utf-8")
        if stage != b"0":
            raise SystemExit(f"Resolve the merge conflict in {path} before indexing.")
        if (mode.startswith(b"100") and PurePosixPath(path).suffix in SOURCES
                and path != "research/index.md"):
            blobs[path] = oid
    requests = b"".join(oid + b"\n" for oid in blobs.values())
    data = io.BytesIO(subprocess.check_output(
        ["git", "cat-file", "--batch"], cwd=ROOT, input=requests
    ))
    sources, pages = {}, {}
    for path in blobs:
        size = int(data.readline().split()[2])
        group = pages if path.startswith(OUTPUT + "/") else sources
        group[path] = data.read(size).decode("utf-8")
        data.read(1)  # Git adds a newline after each blob.
    return sources, pages


def words(text):
    text = unicodedata.normalize("NFC", text).translate(PUNCTUATION).casefold()
    for word in WORD.findall(text):
        if not any(c.isalpha() for c in word):
            continue
        if re.fullmatch(r"[0-9a-f]{7,64}", word) and not word.isalpha():
            continue  # Revision or checksum.
        yield word


def xml_lines(text):
    """Retain widget vocabulary and executable text, not drawing coordinates."""
    parser = expat.ParserCreate()
    lines = defaultdict(list)

    def start(tag, attrs):
        for key, value in attrs.items():
            if key in {"variable", "display", "xAxis", "yAxis", "tickCounterLabel"} or (
                tag == "experiment" and key == "name"
            ):
                lines[parser.CurrentLineNumber].append(value)

    def content(value):
        lines[parser.CurrentLineNumber].append(value)

    parser.StartElementHandler = start
    parser.CharacterDataHandler = content
    parser.Parse(text, True)
    for number, values in lines.items():
        yield number, " ".join(values)


def occurrences(path, text):
    suffix = PurePosixPath(path).suffix
    lines = xml_lines(text) if suffix in {".nlogox", ".xml"} else enumerate(text.splitlines(), 1)
    heading = ""
    fence = False
    for number, line in lines:
        if suffix == ".md":
            if line.startswith("```"):
                fence = not fence
                continue
            title = re.match(r"^#{1,6} (.+)$", line)
            if title and not fence:
                slug = re.sub(r"[^\w -]", "", title[1].lower()).replace(" ", "-")
                heading = "#" + slug if slug else ""
            line = re.sub(r"\]\([^\s)]+\)", " ", line)
        elif suffix == ".bib":
            # The project bibliography uses one braced field per line.
            field = re.fullmatch(r"\s*(\w+)\s*=\s*\{(.*)\},?", line)
            if not field or field[1] in {"doi", "url", "pages", "year", "volume", "number", "eprint"}:
                continue
            line = field[2]
        elif suffix == ".cff":
            line = re.sub(r"^\s*(- )?[\w-]+:\s*", "", line)
        elif suffix in {".java", ".py"}:
            # A newline escape before a word is not part of its spelling.
            line = re.sub(r"\\[nrt]", " ", line)
            line = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m[1], 16)), line)
        fragment = heading if suffix == ".md" else f"#L{number}"
        for word in words(URL.sub(" ", line)):
            yield word, number, fragment


def find(sources, query):
    """Match whole words, including grammatical words inside phrases."""
    phrase = list(words(query))
    if not phrase:
        raise SystemExit("Supply a word or phrase containing letters.")
    total = 0
    for path, text in sources.items():
        hits = list(occurrences(path, text))
        tokens = [word for word, _, _ in hits]
        lines = text.splitlines()
        locations = Counter()
        for i, token in enumerate(tokens):
            if token != phrase[0] or tokens[i:i + len(phrase)] != phrase:
                continue
            start, end = hits[i][1], hits[i + len(phrase) - 1][1]
            if all(line.strip() for line in lines[start - 1:end]):
                locations[start, end] += 1
        for (start, end), count in locations.items():
            excerpt = " ".join(line.strip() for line in lines[start - 1:end])
            repeat = f" x{count}" if count > 1 else ""
            print(f"{path}:{start}{repeat}: {excerpt}")
            total += count
    print("1 match" if total == 1 else f"{total} matches")


def link(path, label, fragment=""):
    target = quote(posixpath.relpath(path, OUTPUT))
    return f"[{label}]({target}{fragment})"


def label(path):
    file = PurePosixPath(path)
    if file.name == "README.md" and file.parent.name:
        return file.parent.name + "/"
    if file.suffix != ".md":
        return file.name
    record = re.match(r"^(C\d{3}|\d{4})-", file.stem)
    return record[1] if record else file.stem


def word_row(word, uses):
    project, bibliography, archive = [], [], []
    total = 0
    for path, (count, fragment) in uses.items():
        total += count
        target = project
        if path.startswith("research/archive/"):
            target = archive
        elif path.endswith(".bib"):
            target = bibliography
        name = label(path) + (f" ×{count}" if count > 1 else "")
        target.append(link(path, name, fragment))
    cells = [" ".join(group) for group in (project, bibliography, archive)]
    return f"| `{word}` | {total} | " + " | ".join(cells) + " |"


def build(sources):
    index = defaultdict(dict)
    inventory = []
    total = 0
    for path in sorted(sources, key=lambda p: (p != "research/glossary.md", p)):
        counts = Counter()
        targets = {}
        lines = sources[path].splitlines()
        for word, number, fragment in occurrences(path, sources[path]):
            if word in OMIT:
                continue
            counts[word] += 1
            targets.setdefault(word, fragment)
            # Prefer a definition to an earlier cross-reference or procedure call.
            line = lines[number - 1]
            if path == "research/glossary.md" and line.startswith("## "):
                targets[word] = fragment
            elif path.endswith(".nls"):
                definition = re.match(r"^to(?:-report)?\s+(\S+)", line)
                if definition and word == definition[1].casefold().rstrip("?"):
                    targets[word] = fragment
        for word, count in counts.items():
            index[word][path] = count, targets[word]
        uses = sum(counts.values())
        total += uses
        inventory.append(f"| {link(path, path)} | {len(counts)} | {uses} |")

    sections = defaultdict(list)
    for word in sorted(index):
        initial = unicodedata.normalize("NFD", word)[0]
        key = initial if "a" <= initial <= "z" else "other"
        sections[key].append(word_row(word, index[word]))

    nav = "[Word index](../index.md) · [Glossary](../glossary.md)"
    pages = {}
    volumes = {f"{group[0]}-{group[-1]}": group for group in VOLUMES}
    volumes["other"] = ["other"]
    for name, letters in volumes.items():
        lines = [
            f"# Words: {name.upper()}", "", nav + " · [Counts and exclusions](sources.md)",
            "", "Each link represents one use in that source unless a count follows (×2, ×3, …).",
        ]
        for letter in letters:
            lines += [
                "", f"## {letter.upper()}", "",
                "| Word | Uses | Project sources | Bibliography | Archive |",
                "|---|---:|---|---|---|",
                *sections[letter],
            ]
        pages[f"{OUTPUT}/{name}.md"] = "\n".join(lines) + "\n"

    pages[f"{OUTPUT}/sources.md"] = "\n".join([
        "# Word counts by source", "", nav, "",
        f"**{len(index):,} distinct words · {total:,} uses · {len(sources)} files**", "",
        "Omitted from the tables but searchable with `--find`:", "",
        " ".join(f"`{word}`" for word in sorted(OMIT)), "",
        "| Source | Distinct words | Uses |", "|---|---:|---:|", *inventory,
    ]) + "\n"
    return pages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="verify the staged pages without writing")
    mode.add_argument("--find", metavar="TEXT", help="print staged occurrences with source lines")
    args = parser.parse_args()
    sources, staged_pages = staged()
    if args.find is not None:
        find(sources, args.find)
        return
    pages = build(sources)
    if args.check:
        stale = sorted(p for p in pages.keys() | staged_pages.keys()
                       if pages.get(p) != staged_pages.get(p))
        if stale:
            raise SystemExit("Stale word index: " + ", ".join(stale) +
                             "\nRun python scripts/build-index.py and stage research/words/.")
        print(f"Word index matches {len(sources)} staged sources.")
        return
    (ROOT / OUTPUT).mkdir(parents=True, exist_ok=True)
    for path, page in pages.items():
        (ROOT / path).write_bytes(page.encode("utf-8"))
    print(f"Wrote {len(pages)} pages from {len(sources)} staged sources to {OUTPUT}/.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
