---
name: resolve-conflicts
description: Cheap, token-saving procedure for resolving git merge or rebase conflicts (append-only lists, migration timestamps). Use whenever a rebase, merge or pull stops with conflicts, or a PR shows merge conflicts.
---

# Resolving merge conflicts

Keep conflict resolution cheap: never read whole files to resolve a conflict.

- List the conflicted files with `git diff --name-only --diff-filter=U` and look only at the conflicted hunks (`git diff <file>`).
- Generated files and lock files are never read or merged by hand: take either side, then regenerate them (`<generate command>`, `<package manager> install`).
- Append-only lists (roadmap and module-map rows, changelog-like lists, new i18n sections) keep both sides. In numbered lists, keep the incoming side's numbers and renumber this branch's entries after them.
- Migrations: timestamped files (`YYYYMMDDHHMM_<name>.py`) never clash. Only if both sides added a file with the same timestamp, change this branch's timestamp. Never rename a file that is already on `main`.
- After resolving: run `scripts/check.ps1` (Windows) or `scripts/check.sh` before pushing.
- Recommended once per clone: `git config rerere.enabled true`, so Git replays a conflict resolution it has already seen.
