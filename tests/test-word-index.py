"""Exercise the word index against an isolated staging area."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


BUILDER = Path(__file__).resolve().parents[1] / "scripts/build-index.py"


class WordIndexTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.output = self.root / "research/words"
        self.command("git", "init", "-q")
        (self.root / "scripts").mkdir()
        shutil.copy(BUILDER, self.root / "scripts")

    def command(self, *args, check=True):
        return subprocess.run(args, cwd=self.root, check=check, capture_output=True,
                              encoding="utf-8")

    def stage(self, path, text):
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(text.encode("utf-8"))
        self.command("git", "add", "--", path)
        return file

    def index(self, *args, check=True):
        return self.command(sys.executable, "scripts/build-index.py", *args, check=check)

    def rows(self):
        return [line for page in self.output.glob("*.md")
                for line in page.read_text(encoding="utf-8").splitlines()
                if line.startswith("| `")]

    def test_counts_distinguish_visible_words_archive_and_bibliography(self):
        self.stage("research/field notes.md",
                   "## First sighting\n[Écho](misleading.md) e\u0301cho and echoes.\n")
        self.stage("research/archive/old.md", "ÉCHO\n")
        self.stage("research/literature/references.bib",
                   "@article{misleading,\n  title = {Écho},\n  doi = {10.0000/misleading}\n}\n")
        self.index()
        rows = self.rows()
        self.assertEqual(len(rows), 4)  # first, sighting, écho, echoes
        row = next(line for line in rows if "`écho`" in line)
        _, _, total, project, bibliography, archive, _ = row.split("|")
        self.assertEqual(total.strip(), "4")
        self.assertIn("×2](../field%20notes.md#first-sighting)", project)
        self.assertIn("references.bib#L2", bibliography)
        self.assertIn("archive/old.md", archive)
        self.assertIn("`echoes` | 1 |", "\n".join(rows))

    def test_names_and_source_locations(self):
        self.stage("research/glossary.md", "Mention cue-switch.\n\n## Cue–switch\n")
        self.stage("model/test.nls", "cue-switch\n\nto cue-switch\nend\n")
        self.stage("model/test.nlogox",
                   '<model>\n<slider display="cue-switch" height="99"/>\n'
                   '<note>RQ003</note><point x="6" y="1"/>\n</model>')
        self.stage("tests/probe.py", 'print("Check\\ncue-switch")\n')
        self.index()
        rows = self.rows()
        row = next(line for line in rows if "`cue-switch`" in line)
        self.assertIn("| 6 |", row)
        self.assertIn("glossary.md#cueswitch", row)
        self.assertIn("test.nls#L3", row)
        self.assertIn("test.nlogox#L2", row)
        self.assertIn("probe.py#L1", row)
        self.assertIn("`rq003` | 1 |", "\n".join(rows))
        self.assertNotIn("`point`", "\n".join(rows))

    def test_lookup_and_freshness_follow_the_staging_area(self):
        path = "research/notes.md"
        file = self.stage(path, "One of\na kind.\n\nOne\n\nof a kind.\n")
        file.write_text("Local draft", encoding="utf-8")
        self.index()
        result = self.index("--find", "one of a kind").stdout
        self.assertIn("notes.md:1: One of a kind.", result)
        self.assertEqual(result.splitlines()[-1], "1 match")
        self.assertNotIn("`draft`", "\n".join(self.rows()))
        self.command("git", "add", "research/words")
        self.index("--check")
        self.command("git", "add", path)
        self.index()
        # Regeneration alone must not make a stale staged copy pass.
        stale = self.index("--check", check=False)
        self.assertNotEqual(stale.returncode, 0)
        self.assertIn("Stale word index", stale.stderr)
        self.command("git", "add", "research/words")
        self.index("--check")


if __name__ == "__main__":
    unittest.main()
