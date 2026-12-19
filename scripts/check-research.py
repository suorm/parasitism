"""Audit the Git index so a handoff cannot rely on unstaged local files."""

import posixpath
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
REGISTER = "research/concepts/README.md"
QUESTIONS = "research/questions.md"
HYPOTHESES = "research/hypotheses.md"
CONTINUITY = "research/continuity.md"
EXPERIMENTS = "experiments/README.md"
FOLLOW_UP = {
    "Deferred": "Revisit when",
    "Rejected": "Reason",
    "Superseded": "Reason",
    "Evaluated": "Evidence",
}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT).decode("utf-8")


def check_links(docs, paths):
    # Repository convention: inline links and plain ATX headings.
    anchors = {}
    for path, text in docs.items():
        headings = re.findall(r"^#{1,6} (.+)$", text, re.M)
        anchors[path] = {
            re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings
        }

    for path, text in docs.items():
        for href in re.findall(r"\[[^\]\n]*\]\(([^)\s]+)\)", text):
            url = urlsplit(href)
            if url.scheme or url.netloc:
                continue
            target = path
            if url.path:
                relative = posixpath.join(posixpath.dirname(path), unquote(url.path))
                target = posixpath.normpath(relative)
            if target not in paths:
                yield f"{path}: missing target {href}"
            elif target in docs and url.fragment and unquote(url.fragment) not in anchors[target]:
                yield f"{path}: missing heading {href}"


def check_records(docs):
    for path in (REGISTER, QUESTIONS, HYPOTHESES, CONTINUITY, EXPERIMENTS):
        if path not in docs:
            yield f"Missing required record: {path}"
            return

    questions = {}
    for section in re.split(r"(?m)^#{2,3} ", docs[QUESTIONS]):
        title, _, body = section.partition("\n")
        if re.fullmatch(r"RQ\d{3}", title):
            if title in questions:
                yield f"Duplicate question: {title}"
            questions[title] = body

    lifecycle = docs[CONTINUITY].partition("## Status and evidence\n")[2].split("\n## ")[0]
    statuses = set(re.findall(r"^\| (\w+) \|", lifecycle, re.M)) - {"Status"}
    registered = set()
    rows = re.findall(
        r"^\| \[(C\d{3}) [^\]\n]+\]\(([^)\n]+)\) \| (\w+) \| "
        r"\[(RQ\d{3})\]\(\.\./questions\.md#(rq\d{3})\)", docs[REGISTER], re.M
    )
    if not rows:
        yield f"{REGISTER}: no concept rows"
    ids = set()
    for cid, filename, status, rq, anchor in rows:
        path = "research/concepts/" + filename
        if cid in ids or not filename.startswith(cid + "-"):
            yield f"{path}: duplicate or mismatched ID {cid}"
        ids.add(cid)
        registered.add(path)
        if status not in statuses:
            yield f"{cid}: unknown status {status}"
        if rq.lower() != anchor or f"(concepts/{filename})" not in questions.get(rq, ""):
            yield f"{cid}: check the two-way link with {rq}"
        text = docs.get(path, "")
        if not text.startswith(f"# {cid}: "):
            yield f"{path}: missing concept title for {cid}"
        for label in ("Origin", FOLLOW_UP.get(status, "Next")):
            if not re.search(rf"^\*\*{label}:\*\* +\S", text, re.M):
                yield f"{path}: missing {label} for {status} concept"

    for path in docs:
        if path.startswith("research/concepts/") and path != REGISTER and path not in registered:
            yield f"{path}: missing or malformed register row"

    predictions = re.findall(r"^## (H\d{3})$", docs[HYPOTHESES], re.M)
    if not predictions or len(predictions) != len(set(predictions)):
        yield f"{HYPOTHESES}: missing or duplicate hypothesis IDs"
    for hid in predictions:
        anchor = "#" + hid.lower()
        if not any(
            f"(hypotheses.md{anchor})" in body
            and f"(questions.md#{rq.lower()})" in row and f"({anchor})" in row
            for rq, body in questions.items() for row in docs[HYPOTHESES].splitlines()
        ):
            yield f"{hid}: no two-way link to a research question"

    protocol_ids = set()
    for path, text in docs.items():
        if not path.startswith("experiments/protocols/"):
            continue
        title = re.match(r"# (E\d{3}): ", text)
        if not title or title[1] in protocol_ids:
            yield f"{path}: missing or duplicate protocol ID"
            continue
        protocol_ids.add(title[1])
        link = f"({posixpath.relpath(path, 'experiments')})"
        row = next((r for r in docs[EXPERIMENTS].splitlines() if link in r), "")
        refs = set(re.findall(r"hypotheses\.md#(h\d{3})\)", text))
        if f"[{title[1]}:" not in row or not refs or refs != set(re.findall(r"#(h\d{3})\)", row)):
            yield f"{path}: check ID and hypothesis links in {EXPERIMENTS}"


def main():
    index = subprocess.run([sys.executable, "scripts/build-index.py", "--check"], cwd=ROOT)
    paths = set(git("ls-files", "-z").strip("\0").split("\0"))
    docs = {
        p: re.sub(r"^```.*?^```[ \t]*$", "", git("show", ":" + p), flags=re.M | re.S)
        for p in sorted(paths) if p.endswith(".md")
        # Avoid hundreds of obsolete links obscuring the original error.
        if index.returncode == 0 or not p.startswith("research/words/")
    }
    errors = [*check_links(docs, paths), *check_records(docs)]
    if errors:
        raise SystemExit("\n".join(errors))
    if index.returncode:
        raise SystemExit(index.returncode)
    print(f"Research continuity checks passed for {len(docs)} staged Markdown files.")


if __name__ == "__main__":
    main()
