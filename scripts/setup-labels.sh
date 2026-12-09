#!/usr/bin/env bash
# Creates (or updates) the labels the workflows and skills rely on. Run once per repository.
# Usage: scripts/setup-labels.sh [owner/repo]   (default: the repository of the current folder)
set -euo pipefail
REPO_ARG=()
[ $# -ge 1 ] && REPO_ARG=(--repo "$1")

label() { gh label create "$1" --color "$2" --description "$3" --force "${REPO_ARG[@]}"; }

label "release:major" "b60205" "Breaking: users must act or lose something (docs/releasing.md)"
label "release:minor" "0e8a16" "New feature or setting, works without user action"
label "release:patch" "1d76db" "Bug fix or small correction"
label "release:none"  "cccccc" "Nothing users notice: docs, CI, tests, refactors"
label "owner-check"   "fbca04" "TD-nnn: something only the owner can verify or decide"
label "bug"           "d73a4a" "Known wrong behaviour"
label "tech-debt"     "5319e7" "Known limitation or debt to fix later"
label "enhancement"   "a2eeef" "Idea or feature request"
