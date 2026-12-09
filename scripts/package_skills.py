"""Build release ZIPs: one per skill plus one bundle per skill set (German, English).

Usage: python scripts/package_skills.py <out> <version>   (version without leading "v")

Archive entries are "<skill>/<path>" with forward slashes, so SKILL.md sits one folder
below the archive root, which is the layout the Claude app expects. tests.md is excluded.
"""
import sys
import zipfile
from pathlib import Path

EXCLUDED = {"tests.md"}
# Skill sets: (skills folder, ZIP name prefix). Each set gets its own ZIPs and bundle.
SKILL_SETS = (
    ("skills", "alltagsassistent"),
    ("en/skills", "everyday-assistant"),
)


def _skill_dirs(base: Path) -> list[Path]:
    if not base.is_dir():
        return []
    return sorted(
        (d for d in base.iterdir() if d.is_dir() and not d.name.startswith(".")),
        key=lambda d: d.name,
    )


def _write_zip(target: Path, skills: list[Path]) -> None:
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for skill in skills:
            for f in sorted(skill.rglob("*")):
                if not f.is_file():
                    continue
                rel = f.relative_to(skill)
                if rel.as_posix() in EXCLUDED:
                    continue
                z.write(f, f"{skill.name}/{rel.as_posix()}")


def build_zips(root: Path, out: Path, version: str) -> list[Path]:
    written = []
    for folder, prefix in SKILL_SETS:
        skills = _skill_dirs(root / folder)
        if not skills:
            continue
        out.mkdir(parents=True, exist_ok=True)
        for skill in skills:
            target = out / f"{prefix}-{skill.name}-{version}.zip"
            _write_zip(target, [skill])
            written.append(target)
        bundle = out / f"{prefix}-{version}.zip"
        _write_zip(bundle, skills)
        written.append(bundle)
    return written


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: package_skills.py <out> <version>", file=sys.stderr)
        return 2
    root = Path(__file__).resolve().parents[1]
    paths = build_zips(root, Path(argv[0]), argv[1])
    if not paths:
        print("No skills found, nothing packaged.")
        return 0
    for p in paths:
        print(p)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
