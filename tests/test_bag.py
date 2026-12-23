"""python -m unittest discover tests"""
import json, os, subprocess, sys, tempfile, unittest
from pathlib import Path

BAG = Path(__file__).resolve().parent.parent / "plugin/skills/satchel/scripts/bag.py"


class Bag(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name) / "my bag"

    def bag(self, *args):
        return subprocess.run([sys.executable, str(BAG), *args], capture_output=True, text=True, encoding="utf-8",
                              env={**os.environ, "SATCHEL_HOME": str(self.home)})

    def look(self, name, **meta):
        folder = Path(self.tmp.name) / name
        folder.mkdir()
        (folder / "meta.json").write_text(json.dumps(meta), encoding="utf-8")
        (folder / "overview.jpg").write_bytes(b"jpg")
        return str(folder)

    def data(self):
        page = (self.home / "taste.html").read_text(encoding="utf-8")
        return page, json.loads(page.split("const D=")[1].split(";\n")[0])

    def test_new_user_starts_full_and_without_anyones_taste(self):
        run = self.bag()
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("126 ideas, 0 of them yours", run.stdout)
        self.assertEqual(self.data()[1]["taste"], {"qualities": [], "looks": [], "log": []})

    def test_running_again_keeps_the_users_files(self):
        self.bag()
        (self.home / "choices.md").write_text("mine", encoding="utf-8")
        (self.home / "sources.md").write_text("mine too", encoding="utf-8")
        self.bag()
        self.assertEqual((self.home / "choices.md").read_text(encoding="utf-8"), "mine")
        self.assertEqual((self.home / "sources.md").read_text(encoding="utf-8"), "mine too")

    def test_save_numbers_sources_and_reuses_the_same_link(self):
        self.bag()
        a = self.look("a", source="https://x.test/p/1?igsh=abc", author="A | B\nC")
        self.assertEqual(self.bag("add", a, "one").stdout.strip(), "S1")
        self.assertEqual(self.bag("add", self.look("b", source="shot.png"), "two").stdout.strip(), "S2")
        self.assertEqual(self.bag("add", a, "again").stdout.strip(), "S1")
        rows = (self.home / "sources.md").read_text(encoding="utf-8")
        self.assertIn("| S1 | https://x.test/p/1 | A B C | one |", rows)
        self.assertTrue((self.home / "frames/S2.jpg").exists())

    def test_own_entry_replaces_starter_and_hostile_text_stays_text(self):
        self.bag()
        self.bag("add", self.look("a", source="https://x.test/1"), "one")
        (self.home / "entries/transitions.md").write_text(
            "# Mine\n\n## Mask reveal\n> </script><script>alert(1)</script>; always\n- **Source:** S1\n", encoding="utf-8")
        self.assertIn("126 ideas, 1 of them yours", self.bag().stdout)
        page, data = self.data()
        self.assertNotIn("<script>alert", page)
        entry = [e for e in data["entries"] if e["name"] == "Mask reveal"]
        self.assertEqual([(e["mine"], e["frames"]) for e in entry], [(True, ["frames/S1.jpg"])])

    def test_incomplete_entries_are_named_but_the_page_still_builds(self):
        self.bag()
        (self.home / "entries/new.md").write_text("# New\n\n## Half\n> no source\n\n## Odd\n> x; y\n- **Source:** S9\n", encoding="utf-8")
        run = self.bag()
        self.assertEqual(run.returncode, 1)
        self.assertIn("'Half' needs", run.stderr)
        self.assertIn("unknown S9", run.stderr)
        self.assertEqual(len(self.data()[1]["entries"]), 127)


if __name__ == "__main__":
    unittest.main()
