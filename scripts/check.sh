#!/usr/bin/env bash
# Runs the CI checks locally, but only for the areas this branch changes
# (compared with origin/main, including uncommitted and untracked files).
# Usage: scripts/check.sh [--all]
# The logic lives in scripts/check.py; uv provides the Python interpreter
# (replace `uv run --no-project --quiet python` with `python3` if you do not use uv).
exec uv run --no-project --quiet --python 3.12 python "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/check.py" "$@"
