"""Runs the CI checks locally, but only for the areas this branch changes
(compared with origin/main, including uncommitted and untracked files).

Before the checks it prints the PR size in logic lines with its band and the documents
that may need an update. Areas, steps, size rules and doc hints: scripts/project.toml.

Usage: scripts/check.sh [--all]   (Windows: scripts/check.ps1 [--all])
Needs Python 3.11+ (tomllib) and nothing beyond the standard library.
"""

import contextlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = tomllib.loads((ROOT / "scripts" / "project.toml").read_text("utf-8"))
USAGE = "Usage: scripts/check.sh [--all]  (Windows: scripts/check.ps1 [--all])"
COLOR = sys.stdout.isatty() and "NO_COLOR" not in os.environ


def paint(text: str, code: str) -> str:
    return f"\033[{code}m{text}\033[0m" if COLOR else text


def git(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace"
    )


def lines(*args: str) -> list[str]:
    return [line for line in git(*args).stdout.splitlines() if line]


def matches(patterns: list[str], path: str) -> bool:
    return any(re.search(p, path) for p in patterns)


class Runner:
    def __init__(self) -> None:
        self.area = ""
        self.passed: list[str] = []
        self.failed: list[str] = []

    def start(self, area: str) -> None:
        self.area = area
        print(area, flush=True)

    def step(self, name: str, folder: str, *cmd: str) -> None:
        """Runs a command quietly in a sub folder; prints its output only on failure."""
        print(f"  {name:<28}", end="", flush=True)
        exe = shutil.which(cmd[0]) or cmd[0]  # finds npm.cmd and uv.exe on Windows
        with tempfile.TemporaryFile() as log:
            try:
                code = subprocess.run(
                    [exe, *cmd[1:]], cwd=ROOT / folder, stdout=log, stderr=subprocess.STDOUT
                ).returncode
            except OSError as exc:
                log.write(f"{exc}\n".encode())
                code = 1
            log.seek(0)
            output = log.read().decode("utf-8", errors="replace")
        if code == 0:
            print("ok")
            self.passed.append(f"{self.area}/{name}")
            return
        print(paint("FAILED", "31"))
        for line in output.splitlines()[-40:]:
            print(f"      {line}")
        self.failed.append(f"{self.area}/{name}")


def size_report() -> None:
    """Prints the PR size in logic lines and its band. Informational only, never fails."""
    size = CONFIG.get("size", {})
    base = git("merge-base", "origin/main", "HEAD")
    if base.returncode != 0:
        return
    rows: list[tuple[int, str]] = []
    for line in lines("diff", "--numstat", base.stdout.strip()):
        added, deleted, path = line.split("\t", 2)
        if added != "-":
            rows.append((int(added) + int(deleted), path))
    for path in lines("ls-files", "--others", "--exclude-standard"):
        with contextlib.suppress(OSError):
            rows.append(((ROOT / path).read_bytes().count(b"\n"), path))
    logic = tests = other = 0
    for n, path in rows:
        if matches(size.get("tests", []), path):
            tests += n
        elif matches(size.get("other", []), path):
            other += n
        elif matches(size.get("logic", []), path):
            logic += n
        else:
            other += n
    one_pr, guide = size.get("one_pr", 600), size.get("review_guide", 900)
    if logic > guide:
        band = f"over {guide}, propose a split or say why not (mechanical PRs have no limit)"
    elif logic > one_pr:
        band = f"{one_pr}-{guide}, add a Review guide to the PR description"
    else:
        band = f"up to {one_pr}, one PR"
    print(f"PR size: {logic} logic lines (+{tests} tests, +{other} other). Band: {band}")


def docs_hints(changed: list[str]) -> None:
    """Names documents that may need an update for this branch's changes. Informational only."""
    hints = [
        f"{h['doc']} ({h['why']})"
        for h in CONFIG.get("docs_hints", [])
        if h["doc"] not in changed and any(re.match(h["pattern"], p) for p in changed)
    ]
    added = lines("diff", "--name-only", "--diff-filter=A", "origin/main...HEAD")
    added += lines("ls-files", "--others", "--exclude-standard")
    if "README.md" not in changed:
        hints += [f"README.md (new guide {p}: link it)" for p in added if re.match(r"^docs/", p)]
    if hints:
        print(paint("Docs to check:", "33"), "; ".join(dict.fromkeys(hints)))


def changed_areas(areas: list[dict]) -> set[str] | None:
    """Names of the areas the branch touches; None if nothing changed against origin/main."""
    if git("fetch", "-q", "origin", "main").returncode != 0:
        print("warning: git fetch failed, comparing with the last known origin/main")
    changed = lines("diff", "--name-only", "origin/main...HEAD")
    changed += lines("diff", "--name-only", "HEAD")
    changed += lines("ls-files", "--others", "--exclude-standard")
    if not changed:
        return None
    size_report()
    docs_hints(changed)
    if any(matches(CONFIG["check"].get("shared", []), p) for p in changed):
        return {a["name"] for a in areas}
    hit = {a["name"] for a in areas if any(matches(a["paths"], p) for p in changed)}
    # An area also runs when an area it `needs` changed.
    return hit | {a["name"] for a in areas if hit & set(a.get("needs", []))}


def main(argv: list[str]) -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    run_all = False
    for arg in argv:
        if arg in ("--all", "-All", "-all"):
            run_all = True
        elif arg in ("-h", "--help"):
            print(USAGE)
            return 0
        else:
            print(f"Unknown argument: {arg}", file=sys.stderr)
            return 2

    areas = CONFIG["check"]["areas"]
    selected = {a["name"] for a in areas}
    if not run_all:
        found = changed_areas(areas)
        if found is None:
            print("No changes against origin/main. Use --all to run every check.")
            return 0
        selected = found
    if not selected:
        print("No changes in any checked area: nothing to check.")
        return 0

    r = Runner()
    for area in areas:
        if area["name"] not in selected:
            continue
        r.start(area["name"])
        install = area.get("install_if_missing")
        if install and not (ROOT / install[0]).exists():
            r.step(" ".join(install[2:]), install[1], *install[2:])
        for name, folder, *cmd in area["steps"]:
            r.step(name, folder, *cmd)

    print()
    if not r.failed:
        print(paint(f"All {len(r.passed)} checks passed.", "32"))
        return 0
    total = len(r.passed) + len(r.failed)
    print(paint(f"{len(r.failed)} of {total} checks failed: {', '.join(r.failed)}", "31"))
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
