# Alltagsassistent: working rules for Claude

## Language
- Everything in the repository and on GitHub is in English: docs, PR titles and descriptions, review comments, commit messages, technical notes.
- Exception (German, for non-technical users): skill bodies `skills/*/SKILL.md`, `skills/*/tests.md`, `docs/anleitung/`, the user part of `README.md` and the issue templates.
- Two skill sets: German (`skills/`, plugin `alltagsassistent`) and English (`en/skills/`, plugin `everyday-assistant`, adapted for US/UK). A generic skill exists in both; a country-specific one (e.g. `brief-erklaeren`) only in its country's language.

## Git and pull requests
- Never commit or push to `main`. Every change goes through its own branch and a pull request.
- **Never open a pull request automatically.** Only when the human explicitly approves it in chat. One exception: once the owner approves a slice table in chat (`multi-pr` skill), each slice of that table opens its own PR without asking again.
- **Never merge pull requests yourself**, even if GitHub allows it. Only the owner merges. No force push to `main`.
- Never review, fix, rebase or reuse code from a pull request by anyone else; the `close-external-prs` workflow closes them. Issues by others are input like any other issue.
- Branch from the latest `origin/main`; if `main` moved, rebase once before the final push instead of merging `main` repeatedly.
- Run `scripts/check` before every push; a red CI run costs a session.
- Merge conflicts: use the `resolve-conflicts` skill. Never read whole files or generated files to resolve one.

### Pull request structure
- **Title:** self-explanatory, states what changes and where (e.g. "Add retry with backoff to the export gateway", not "Gateways adjusted"). Refer to PRs as `PR #<number>`.
- **Summary:** the description opens with exactly three sentences: what changes, why, and the effect.
- **Risks:** a dedicated section on merge risks (breaking changes, data or migration impact, setup changes), or "None known". Information only.
- **Follow-ups:** anything that needs a later action becomes a GitHub issue, never just a Risks bullet: an **owner check** `TD-<nnn>` (label `owner-check`) for what only the owner can verify or decide, or an **issue** (label `bug` or `tech-debt`) for a known defect or limitation. What an automated test can cover gets a test in the PR instead. Create them right after opening the PR and list them in its `Follow-ups` section. Details: `follow-ups` skill. Before working in an area, check its open `bug`/`tech-debt` issues.
- **Dependencies:** one slice of several has `[n/m]` in its title and names predecessor and successor.
- **Release label:** every PR gets exactly one of `release:major`, `release:minor`, `release:patch`, `release:none` (`gh pr create --label release:minor`). A PR never edits version numbers or `CHANGELOG.md`; the release PR does. Rules: [docs/releasing.md](docs/releasing.md).

### Splitting pull requests
- Split by concern, not by line count; what only works together stays together (e.g. a migration and its code).
- Never mix mechanical changes (renames, moves, extraction, formatting, generated files) with new logic. They get their own PR, merged first. A mechanical PR has no line limit but does one kind of change and says "no behaviour change".
- Size is measured in **logic lines**: added plus deleted lines in `skills/**/SKILL.md`, without tests, i18n, migrations and docs (`[size]` in `scripts/project.toml`). `scripts/check` prints the count and band before the checks.
  - Up to 600: one PR.
  - 600 to 900: one PR if it is one concern that only works together; the description gets a "Review guide" (the order to read the files in, 3 to 6 lines).
  - Over 900: propose a split before starting, or say in the plan why the parts cannot work apart.
- Split regardless of size when one part needs its own review (rewriting existing data, delete paths, keys or security, CI or setup) or is independent and useful earlier.
- Avoid overhead PRs: a planned slice under about 150 logic lines in the same area as a neighbour joins that neighbour. Bookkeeping (status ticks, one-line doc fixes) rides along with the next real PR.
- Source files stay under 15 KB (about 400 lines); `scripts/check_size.py` checks it. Split an oversized file first, in its own mechanical PR.
- Work that needs several PRs: announce the slices and merge order and wait for approval, then follow the `multi-pr` skill.

## Data
- Never commit `.env`, secrets, personal data, real emails, calendars or bank exports, or large binaries. Examples in skills and tests use invented data only.

## Code
- Check: `scripts/check.ps1` (Windows) or `scripts/check.sh` runs the CI checks for what the branch changes (`--all` for everything). While working, run only the affected test (`python -m unittest tests.test_<x> -q`).
- No generated files are committed; `dist/` (skill packages from `scripts/package_skills.py`) is build output and ignored.
- New skill: the `new-skill` skill.
- `README.md`: update it in the same PR when a change adds, removes or renames a user-visible feature, a configuration variable, a requirement or a setup step.
- `SECURITY.md`: update it when a change affects what is reachable from outside (the Grundregeln block, what a skill may do on the user's behalf, or what data a skill stores), how secrets are stored, or which versions get fixes. `CONTRIBUTING.md`: when the issue or pull request process changes.
- `scripts/check` prints "Docs to check" for changes that usually need a doc update; answer them in the PR's `Docs` line.

## Where code lives
Look there first:
- Skills: `skills/<name>/SKILL.md`, their tests `skills/<name>/tests.md`.
- English skills: `en/skills/<name>/SKILL.md` + `tests.md` (heading `## Ground rules`).
- User guide (German): `docs/anleitung/`. English guide: `en/docs/guide/`.
- Plugin files: `.claude-plugin/` (`plugin.json`, `marketplace.json`), English plugin `en/.claude-plugin/plugin.json`.
- Checker `scripts/check_skills.py`, packager `scripts/package_skills.py`.
- Python tests: `tests/`.
