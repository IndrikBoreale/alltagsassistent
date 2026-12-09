#!/usr/bin/env python3
"""Validate skills under skills/ and the docs that list them. Stdlib only.

Usage: python scripts/check_skills.py [root]
Exits 1 and prints one error per line if anything is wrong.
"""

import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_DESCRIPTION = 1024
MAX_SKILL_BYTES = 15000
BLOCK_SCALAR_RE = re.compile(r"^[>|][+-]?$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
SKIP_SCHEMES = ("http://", "https://", "mailto:", "#")
# Skill sets: (skills folder, required ground-rules heading, user-guide folder).
SKILL_SETS = (
    ("skills", "Grundregeln", "docs/anleitung"),
    ("en/skills", "Ground rules", "en/docs/guide"),
)


def parse_frontmatter(text: str) -> dict[str, str]:
    """Parse the leading `---` block into a flat key/value dict (LF or CRLF)."""
    lines = text.replace("\r\n", "\n").lstrip("\ufeff").split("\n")
    if not lines or lines[0].strip() != "---":
        raise ValueError("missing frontmatter")
    result: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return result
        if ":" in line and not line.startswith((" ", "\t")):
            key, _, value = line.partition(":")
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            result[key.strip()] = value
    raise ValueError("unterminated frontmatter")


def check_skill(skill_dir: Path, heading: str = "Grundregeln") -> list[str]:
    folder = skill_dir.name
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"{folder}: SKILL.md is missing"]
    raw = skill_md.read_bytes()
    text = raw.decode("utf-8", errors="replace")
    if len(text.replace("\r\n", "\n").encode("utf-8")) > MAX_SKILL_BYTES:
        errors.append(f"{folder}: SKILL.md is larger than {MAX_SKILL_BYTES} bytes")
    try:
        fm = parse_frontmatter(text)
    except ValueError as exc:
        errors.append(f"{folder}: SKILL.md frontmatter: {exc}")
        fm = None
    if fm is not None:
        for key in ("name", "description"):
            if BLOCK_SCALAR_RE.match(fm.get(key, "")):
                errors.append(f"{folder}: {key}: only single-line values supported")
        name = fm.get("name", "")
        if not NAME_RE.match(name):
            errors.append(
                f"{folder}: name {name!r} must be lowercase ASCII, digits and hyphens only"
            )
        elif name != folder:
            errors.append(f"{folder}: name {name!r} must match the folder name {folder!r}")
        description = fm.get("description", "")
        if not description:
            errors.append(f"{folder}: description is missing")
        elif len(description) > MAX_DESCRIPTION:
            errors.append(
                f"{folder}: description has {len(description)} characters, max {MAX_DESCRIPTION}"
            )
    if not re.search(rf"^## {re.escape(heading)}\s*$", text, re.MULTILINE):
        errors.append(f"{folder}: SKILL.md is missing the heading '## {heading}'")
    if not (skill_dir / "tests.md").is_file():
        errors.append(f"{folder}: tests.md is missing")
    return errors


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def _doc_files(root: Path) -> list[Path]:
    files = []
    readme = root / "README.md"
    if readme.is_file():
        files.append(readme)
    for _, _, guide in SKILL_SETS:
        files.extend(_guide_files(root / guide))
    return files


def _guide_files(guide: Path) -> list[Path]:
    return sorted(guide.rglob("*.md")) if guide.is_dir() else []


def _skill_dirs(skills_dir: Path) -> list[Path]:
    if not skills_dir.is_dir():
        return []
    return sorted(p for p in skills_dir.iterdir() if p.is_dir() and not p.name.startswith("."))


def check_links(root: Path) -> list[str]:
    errors = []
    for doc in _doc_files(root):
        rel_doc = doc.relative_to(root).as_posix()
        for target in LINK_RE.findall(_read(doc)):
            if target.startswith(SKIP_SCHEMES):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            if not (doc.parent / path_part).exists():
                errors.append(f"{rel_doc}: broken relative link {target}")
    return errors


def check_repo(root: Path) -> list[str]:
    errors: list[str] = []
    readme = root / "README.md"
    readme_text = _read(readme) if readme.is_file() else ""
    for skills_folder, heading, guide in SKILL_SETS:
        guide_text = "\n".join(_read(p) for p in _guide_files(root / guide))
        for skill in _skill_dirs(root / skills_folder):
            errors.extend(check_skill(skill, heading))
            name_re = re.compile(rf"(?<![a-z0-9-]){re.escape(skill.name)}(?![a-z0-9-])")
            if not name_re.search(readme_text):
                errors.append(f"{skill.name}: not listed in README.md")
            if not name_re.search(guide_text):
                errors.append(f"{skill.name}: not mentioned in {guide}/")
    errors.extend(check_links(root))
    return errors


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[1]
    errors = check_repo(root)
    for error in errors:
        print(error)
    if errors:
        return 1
    print("check_skills: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
