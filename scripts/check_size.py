"""Fails if a source file grows over the size limit, so a one-line change never costs
a full read of a huge file. Files on the allowlist only warn; split them in their own
mechanical PR and remove them from the list. Settings: [size] in scripts/project.toml.

Usage: python scripts/check_size.py   (add it to your lint step or to scripts/project.toml)
"""

import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SIZE = tomllib.loads((ROOT / "scripts" / "project.toml").read_text("utf-8"))["size"]


def walk(folder: Path, skip_dirs: set[str], extensions: tuple[str, ...]):
    for entry in sorted(folder.iterdir()):
        if entry.is_dir():
            if entry.name not in skip_dirs:
                yield from walk(entry, skip_dirs, extensions)
        elif entry.name.endswith(extensions):
            yield entry


def main() -> int:
    limit = SIZE.get("max_bytes", 15000)
    skip_dirs = set(SIZE.get("skip_dirs", []))
    skip_files = set(SIZE.get("skip_files", []))
    allow = set(SIZE.get("allowlist", []))
    extensions = tuple(SIZE.get("extensions", [".py"]))
    errors, warnings = [], []
    for root in SIZE.get("roots", []):
        folder = ROOT / root
        if not folder.is_dir():
            continue
        for path in walk(folder, skip_dirs, extensions):
            rel = path.relative_to(ROOT).as_posix()
            if rel in skip_files:
                continue
            # Count without \r so Windows checkouts measure the same as CI.
            size = len(path.read_bytes().replace(b"\r\n", b"\n"))
            if size > limit:
                (warnings if rel in allow else errors).append(f"{rel}: {size} bytes")
    for line in warnings:
        print(f"warning (allowlisted): {line}")
    for path in allow:
        if not (ROOT / path).exists() or not any(w.startswith(f"{path}:") for w in warnings):
            print(f"note: {path} is under the limit or gone, remove it from the allowlist")
    if errors:
        print(f"Files over {limit} bytes (split them first, in their own mechanical PR):")
        for line in errors:
            print(f"  {line}")
        return 1
    print(f"All source files under {limit} bytes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
