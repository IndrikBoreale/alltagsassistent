import shutil
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import package_skills  # noqa: E402

FIXTURES = Path(__file__).parent / "fixtures"


class PackageTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)
        self.root = self.tmp / "repo"
        self.out = self.tmp / "dist"
        skills = self.root / "skills"
        shutil.copytree(FIXTURES / "good-skill", skills / "good-skill")
        second = skills / "second-skill"
        second.mkdir(parents=True)
        (second / "SKILL.md").write_text("---\nname: second-skill\n---\n", encoding="utf-8")
        (second / "tests.md").write_text("# Tests\n", encoding="utf-8")

    def test_one_zip_per_skill_plus_bundle(self):
        paths = package_skills.build_zips(self.root, self.out, "0.1.0")
        self.assertEqual(
            [p.name for p in paths],
            [
                "alltagsassistent-good-skill-0.1.0.zip",
                "alltagsassistent-second-skill-0.1.0.zip",
                "alltagsassistent-0.1.0.zip",
            ],
        )
        for p in paths:
            self.assertTrue(p.is_file())

    def test_zip_root_is_skill_folder(self):
        paths = package_skills.build_zips(self.root, self.out, "0.1.0")
        with zipfile.ZipFile(paths[0]) as z:
            self.assertEqual(z.namelist(), ["good-skill/SKILL.md"])

    def test_forward_slashes_only(self):
        sub = self.root / "skills" / "good-skill" / "assets"
        sub.mkdir()
        (sub / "a.txt").write_text("x", encoding="utf-8")
        for p in package_skills.build_zips(self.root, self.out, "0.1.0"):
            with zipfile.ZipFile(p) as z:
                for name in z.namelist():
                    self.assertNotIn("\\", name)

    def test_no_skills_returns_empty(self):
        empty = self.tmp / "empty"
        (empty / "skills").mkdir(parents=True)
        out = self.tmp / "out2"
        self.assertEqual(package_skills.build_zips(empty, out, "0.1.0"), [])
        self.assertFalse(out.exists())

    def add_english_skill(self, root):
        d = root / "en" / "skills" / "meal-plan"
        d.mkdir(parents=True)
        (d / "SKILL.md").write_text("---\nname: meal-plan\n---\n", encoding="utf-8")
        (d / "tests.md").write_text("# Tests\n", encoding="utf-8")

    def test_english_set_gets_own_prefix_and_bundle(self):
        self.add_english_skill(self.root)
        names = [p.name for p in package_skills.build_zips(self.root, self.out, "0.1.0")]
        self.assertEqual(
            names,
            [
                "alltagsassistent-good-skill-0.1.0.zip",
                "alltagsassistent-second-skill-0.1.0.zip",
                "alltagsassistent-0.1.0.zip",
                "everyday-assistant-meal-plan-0.1.0.zip",
                "everyday-assistant-0.1.0.zip",
            ],
        )
        with zipfile.ZipFile(self.out / "everyday-assistant-0.1.0.zip") as z:
            self.assertEqual(z.namelist(), ["meal-plan/SKILL.md"])

    def test_english_only_repo(self):
        root = self.tmp / "en-only"
        self.add_english_skill(root)
        names = [p.name for p in package_skills.build_zips(root, self.out, "0.1.0")]
        self.assertEqual(
            names, ["everyday-assistant-meal-plan-0.1.0.zip", "everyday-assistant-0.1.0.zip"]
        )


if __name__ == "__main__":
    unittest.main()
