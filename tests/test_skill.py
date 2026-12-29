"""Regression tests for the distributed skill and local checker."""
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "scripts" / "check_site.py"


class SkillPackageTests(unittest.TestCase):
    def test_metadata(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(skill.startswith("---\n"))
        metadata = skill.split("---", 2)[1]
        self.assertIn("name: write-developer-docs\n", metadata)
        match = re.search(r"^description: (.+)$", metadata, re.M)
        self.assertIsNotNone(match)
        self.assertTrue(1 <= len(match.group(1)) <= 1024)

    def test_referenced_resources(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        paths = re.findall(r"\]\(((?:references|scripts)/[^)]+)\)", skill)
        self.assertGreaterEqual(len(paths), 5)
        for path in paths:
            self.assertTrue((ROOT / path).is_file(), path)


class SiteCheckerTests(unittest.TestCase):
    def setUp(self):
        self.workspace = tempfile.TemporaryDirectory()
        self.addCleanup(self.workspace.cleanup)
        self.site = Path(self.workspace.name)

    def write(self, path, content):
        target = self.site / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    def check_site(self, *args, code=0):
        result = subprocess.run(
            [sys.executable, str(CHECKER), str(self.site), *args],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout

    def test_healthy_links_with_base(self):
        self.write("index.html", '<title>Home</title><h1>Home</h1>'
                   '<a href="help/#intro">Help</a>')
        self.write("help/index.html", '<title>Help</title><h1 id="intro">Help</h1>'
                   '<a href="../">Home</a><a href="../file%201.html#ok">More</a>')
        self.write("file 1.html", '<title>More</title><h1 id="ok">More</h1>')
        self.assertIn("0 errors, 0 warnings", self.check_site())
        self.assertIn("0 errors, 0 warnings", self.check_site("--base", "/docs/"))

    def test_absolute_same_origin(self):
        self.write("index.html", '<title>Home</title><h1>Home</h1>'
                   '<a href="https://docs.example.com/docs/help/#intro">Help</a>'
                   '<a href="https://another.example/missing">External</a>')
        self.write("help/index.html", '<title>Help</title><h1 id="intro">Help</h1>')
        self.assertIn("0 errors, 0 warnings", self.check_site(
            "--origin", "https://docs.example.com", "--base", "/docs/"))

    def test_broken_content(self):
        self.write("index.html", '<title>Home</title><h1>Home</h1>'
                   '<a href="help/#missing">Help</a><a href="/absent/">Oops</a>'
                   '<p id="x"></p><p id="x"></p>')
        self.write("help/index.html", '<title>Help</title><h1>Help</h1>')
        self.write("orphan.html", '<title>Home</title>')
        result = self.check_site(code=1)
        for issue in ("duplicate id", "missing fragment", "missing local destination",
                      "unreachable", "0 H1", "same title"):
            self.assertIn(issue, result)

    def test_svg_title_is_not_document_title(self):
        self.write("index.html", '<h1>Home</h1><svg><title>Icon</title></svg>')
        self.assertIn("missing title", self.check_site(code=1))


if __name__ == "__main__":
    unittest.main()
