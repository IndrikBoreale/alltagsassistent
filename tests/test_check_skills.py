import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_skills  # noqa: E402

FIXTURES = Path(__file__).parent / "fixtures"


def skill_md(name="good-skill", description="Beschreibung.", body="## Grundregeln\n\n- Regel\n"):
    return f"---\nname: {name}\ndescription: {description}\n---\n\n# Titel\n\n{body}"


class SkillTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)

    def make_skill(self, folder="good-skill", text=None, tests=True, base=None):
        d = (base or self.tmp) / folder
        d.mkdir(parents=True)
        (d / "SKILL.md").write_text(text if text is not None else skill_md(folder), encoding="utf-8")
        if tests:
            (d / "tests.md").write_text("# Tests\n", encoding="utf-8")
        return d

    def test_valid_skill_passes(self):
        self.assertEqual(check_skills.check_skill(FIXTURES / "good-skill"), [])

    def test_crlf_frontmatter_parses(self):
        fm = check_skills.parse_frontmatter("---\r\nname: a\r\ndescription: b\r\n---\r\n")
        self.assertEqual(fm["name"], "a")

    def test_missing_frontmatter_raises(self):
        with self.assertRaises(ValueError):
            check_skills.parse_frontmatter("# no frontmatter\n")

    def test_crlf_skill_passes(self):
        d = self.make_skill()
        text = skill_md("good-skill").replace("\n", "\r\n")
        (d / "SKILL.md").write_bytes(text.encode("utf-8"))
        self.assertEqual(check_skills.check_skill(d), [])

    def test_name_must_match_folder(self):
        d = self.make_skill("folder-name", skill_md("other-name"))
        errors = check_skills.check_skill(d)
        self.assertTrue(any("name" in e and "folder-name" in e for e in errors), errors)

    def test_name_rejects_umlaut(self):
        d = self.make_skill("menüplan", skill_md("menüplan"))
        errors = check_skills.check_skill(d)
        self.assertTrue(any("name" in e for e in errors), errors)

    def test_description_too_long(self):
        d = self.make_skill(text=skill_md(description="x" * 1025))
        errors = check_skills.check_skill(d)
        self.assertTrue(any("description" in e for e in errors), errors)

    def test_description_missing(self):
        d = self.make_skill(text="---\nname: good-skill\n---\n\n## Grundregeln\n")
        errors = check_skills.check_skill(d)
        self.assertTrue(any("description" in e for e in errors), errors)

    def test_block_scalar_description_rejected(self):
        for marker in (">", "|", ">-", "|+"):
            d = self.tmp / f"t{abs(hash(marker))}" / "good-skill"
            d.parent.mkdir()
            d = self.make_skill(text=skill_md(description=marker), base=d.parent)
            errors = check_skills.check_skill(d)
            self.assertTrue(
                any("single-line" in e and "description" in e for e in errors), (marker, errors)
            )

    def test_missing_grundregeln(self):
        d = self.make_skill(text=skill_md(body="Kein Block.\n"))
        errors = check_skills.check_skill(d)
        self.assertTrue(any("## Grundregeln" in e for e in errors), errors)

    def test_english_heading_required_for_english_set(self):
        d = self.make_skill()
        errors = check_skills.check_skill(d, heading="Ground rules")
        self.assertTrue(any("## Ground rules" in e for e in errors), errors)

    def test_english_heading_passes(self):
        d = self.make_skill(text=skill_md(body="## Ground rules\n\n- Rule\n"))
        self.assertEqual(check_skills.check_skill(d, heading="Ground rules"), [])

    def test_missing_tests_md(self):
        d = self.make_skill(tests=False)
        errors = check_skills.check_skill(d)
        self.assertTrue(any("tests.md" in e for e in errors), errors)

    def test_skill_md_too_large(self):
        d = self.make_skill(text=skill_md(body="## Grundregeln\n\n" + "a\n" * 8000))
        errors = check_skills.check_skill(d)
        self.assertTrue(any("15000" in e for e in errors), errors)

    def test_missing_skill_md(self):
        d = self.tmp / "empty-skill"
        d.mkdir()
        errors = check_skills.check_skill(d)
        self.assertTrue(any("SKILL.md" in e for e in errors), errors)


class RepoTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        (self.root / "docs" / "anleitung").mkdir(parents=True)

    def build(self, readme="# R\n\n- good-skill\n", anleitung="good-skill\n", with_skill=True):
        (self.root / "README.md").write_text(readme, encoding="utf-8")
        (self.root / "docs" / "anleitung" / "start.md").write_text(anleitung, encoding="utf-8")
        if with_skill:
            shutil.copytree(FIXTURES / "good-skill", self.root / "skills" / "good-skill")

    def test_repo_ok(self):
        self.build()
        self.assertEqual(check_skills.check_repo(self.root), [])

    def test_no_skills_folder_passes(self):
        self.build(readme="# R\n", with_skill=False)
        self.assertEqual(check_skills.check_repo(self.root), [])

    def test_empty_skills_folder_passes(self):
        self.build(readme="# R\n", with_skill=False)
        (self.root / "skills").mkdir()
        self.assertEqual(check_skills.check_repo(self.root), [])

    def test_skill_not_in_readme(self):
        self.build(readme="# R\n")
        errors = check_skills.check_repo(self.root)
        self.assertTrue(any("good-skill" in e and "README" in e for e in errors), errors)

    def test_name_prefix_is_not_a_match(self):
        self.build(readme="# R\n\n- good-skill-extra\n")
        errors = check_skills.check_repo(self.root)
        self.assertTrue(any("good-skill" in e and "README" in e for e in errors), errors)

    def test_hidden_skill_dirs_ignored(self):
        self.build()
        (self.root / "skills" / ".DS_Store").mkdir()
        self.assertEqual(check_skills.check_repo(self.root), [])

    def test_skill_not_in_anleitung(self):
        self.build(anleitung="nichts\n")
        errors = check_skills.check_repo(self.root)
        self.assertTrue(any("good-skill" in e and "anleitung" in e for e in errors), errors)

    def test_broken_relative_link(self):
        self.build(readme="# R\n\n- good-skill\n\n[x](docs/fehlt.md)\n")
        errors = check_skills.check_repo(self.root)
        self.assertTrue(any("docs/fehlt.md" in e for e in errors), errors)

    def test_valid_and_external_links_ignored(self):
        self.build(
            readme="# R\n\n- good-skill\n\n[a](docs/anleitung/start.md#x) [b](https://x.de/y) "
            "[c](#top) [d](mailto:a@b.de)\n"
        )
        self.assertEqual(check_skills.check_repo(self.root), [])

    def test_broken_link_in_anleitung_resolves_relative_to_file(self):
        self.build(anleitung="good-skill\n\n[ok](start.md) [bad](weg.md)\n")
        errors = check_skills.check_repo(self.root)
        self.assertEqual(len([e for e in errors if "weg.md" in e]), 1, errors)
        self.assertFalse(any(e.endswith("link start.md") for e in errors), errors)

    def test_broken_link_without_skills(self):
        self.build(readme="[x](docs/fehlt.md)\n", with_skill=False)
        errors = check_skills.check_repo(self.root)
        self.assertTrue(any("docs/fehlt.md" in e for e in errors), errors)


class EnglishSetTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        (self.root / "docs" / "anleitung").mkdir(parents=True)
        (self.root / "en" / "docs" / "guide").mkdir(parents=True)
        (self.root / "docs" / "anleitung" / "start.md").write_text("x\n", encoding="utf-8")

    def build(self, heading="Ground rules", readme="# R\n\n- meal-plan\n", guide="meal-plan\n"):
        (self.root / "README.md").write_text(readme, encoding="utf-8")
        (self.root / "en" / "docs" / "guide" / "start.md").write_text(guide, encoding="utf-8")
        d = self.root / "en" / "skills" / "meal-plan"
        d.mkdir(parents=True)
        body = f"## {heading}\n\n- Rule\n"
        (d / "SKILL.md").write_text(skill_md("meal-plan", "Plans meals.", body), encoding="utf-8")
        (d / "tests.md").write_text("# Tests\n", encoding="utf-8")

    def test_english_skill_ok(self):
        self.build()
        self.assertEqual(check_skills.check_repo(self.root), [])

    def test_english_skill_with_german_heading_fails(self):
        self.build(heading="Grundregeln")
        errors = check_skills.check_repo(self.root)
        self.assertTrue(any("meal-plan" in e and "## Ground rules" in e for e in errors), errors)

    def test_english_skill_not_in_guide(self):
        self.build(guide="nothing\n")
        (self.root / "docs" / "anleitung" / "start.md").write_text("meal-plan\n", encoding="utf-8")
        errors = check_skills.check_repo(self.root)
        self.assertTrue(any("meal-plan" in e and "en/docs/guide" in e for e in errors), errors)

    def test_english_skill_not_in_readme(self):
        self.build(readme="# R\n")
        errors = check_skills.check_repo(self.root)
        self.assertTrue(any("meal-plan" in e and "README" in e for e in errors), errors)

    def test_broken_link_in_english_guide(self):
        self.build(guide="meal-plan\n\n[bad](gone.md)\n")
        errors = check_skills.check_repo(self.root)
        self.assertTrue(any("en/docs/guide/start.md" in e and "gone.md" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
