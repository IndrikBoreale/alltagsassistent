# Runs the CI checks locally, but only for the areas this branch changes
# (compared with origin/main, including uncommitted and untracked files).
# Usage: scripts/check.ps1 [--all]
# The logic lives in scripts/check.py; uv provides the Python interpreter
# (replace `uv run --no-project --quiet python` with `python` if you do not use uv).
uv run --no-project --quiet --python 3.12 python (Join-Path $PSScriptRoot 'check.py') @args
exit $LASTEXITCODE
