# Claude starter kit

Repository rules, scripts and GitHub automation for projects that are developed mostly by
Claude Code with one human owner who reviews and merges. Extracted from BookForge and made
stack-neutral: every project-specific value lives in `scripts/project.toml` or is marked
with `<...>` / `OWNER`.

## Assistenten

- `menueplan-erstellen` – plant dein Essen für eine Woche als Tabelle und merkt sich deine Vorlieben. Siehe [Anleitung](docs/anleitung/menueplan-und-einkauf.md).
- `einkaufsliste` – macht aus deinem Essensplan eine Einkaufsliste nach Supermarkt-Abteilungen und zieht ab, was du schon da hast. Siehe [Anleitung](docs/anleitung/menueplan-und-einkauf.md).

## What it gives you

| Concern | Files | What it does |
|---|---|---|
| Rules for Claude | `CLAUDE.md` | No direct pushes to `main`, no PR without approval, never merge; PR structure (3-sentence summary, Risks, Follow-ups, Docs); PR size limits in logic lines; split rules; 15 KB file limit; "where code lives" map. |
| Token savings | `.claude/settings.json` | Denies reading lock files; a session-start hook warns when the branch is behind `origin/main`. |
| Large work in slices | `.claude/skills/multi-pr/` | Slice table with size estimates, approved once; `[n/m]` titles; draft PRs for parallel slices; an orchestrator session that starts one session per slice and waits for each merge (`scripts/wait-merge.*`). |
| Open work as issues | `.claude/skills/follow-ups/`, `.github/ISSUE_TEMPLATE/` | Owner checks `TD-nnn` (label `owner-check`) for what only you can verify; `bug`/`tech-debt` issues for known problems; nothing hides in a Risks bullet. |
| Cheap conflict resolution | `.claude/skills/resolve-conflicts/` | Only conflicted hunks are read; append-only lists keep both sides; generated files are regenerated. |
| Skill checklist | `.claude/skills/new-skill/` | Steps for adding or changing an assistant skill: template, tests, README, user guide, check, PR label, owner check. |
| Local CI | `scripts/check.{py,sh,ps1}` | Runs only the checks for the areas the branch changes, prints PR size in logic lines with its band and "Docs to check" hints, shows output only on failure. |
| File size limit | `scripts/check_size.py` | Fails when a source file exceeds 15 KB (allowlist for legacy files). |
| CI | `.github/workflows/ci.yml` | Example: path-filtered jobs, cancel superseded runs, read-only token, caches, parallel tests, offline end-to-end tests with report upload on failure. |
| Versioning and releases | `release-label.yml`, `release.yml`, `scripts/release.py`, `docs/releasing.md`, `CHANGELOG.md` | Every PR needs one `release:*` label; after each merge a "Release vX.Y.Z" PR is kept up to date (version files, lock files, changelog); merging it tags and publishes a GitHub Release. |
| Dependencies | `.github/dependabot.yml` | Weekly updates, minor/patch grouped, auto-labelled `release:none`. |
| Repo protection | `CODEOWNERS`, `close-external-prs.yml`, `CONTRIBUTING.md` | Owner review on everything; PRs from others are closed automatically (delete if you accept contributions). |
| Security policy | `SECURITY.md`, `ISSUE_TEMPLATE/config.yml` | Private vulnerability reporting, scope, supported versions. |
| Labels | `scripts/setup-labels.{sh,ps1}` | Creates `release:*`, `owner-check`, `bug`, `tech-debt`, `enhancement`. |

## Adopting it

1. Copy everything into the new repository (including the hidden `.claude/` and `.github/` folders); merge `.gitignore.example` into `.gitignore`.
2. Replace `OWNER` in `.github/CODEOWNERS` and `.github/workflows/close-external-prs.yml`, and `OWNER/REPO` in `.github/ISSUE_TEMPLATE/config.yml`.
3. Edit `scripts/project.toml`: check areas and their commands, logic-line paths, size roots, doc hints, version files, `post_bump` lock-file commands.
4. Rewrite `.github/workflows/ci.yml` for your stack; keep its areas in sync with `project.toml`. If `post_bump` needs tools, add their setup steps to `release.yml`.
5. Uncomment and adjust the ecosystems in `.github/dependabot.yml` (only GitHub Actions is active in the template).
6. Fill in the `<...>` parts of `CLAUDE.md`, `SECURITY.md`, `CONTRIBUTING.md` and the `new-skill` skill.
7. Run `scripts/setup-labels.sh` (or `.ps1`) once.
8. GitHub settings:
   - **Settings > Actions > General > Workflow permissions:** allow GitHub Actions to create and approve pull requests (needed for the release PR).
   - **Settings > Rules > Rulesets** (or branch protection) on `main`: require a PR, require the `CI` jobs and `Release label` checks, block force pushes and deletion. Require code owner review if you have collaborators.
   - **Settings > Code security:** enable private vulnerability reporting, Dependabot alerts and security updates, secret scanning and push protection.
9. Once per clone: `git config rerere.enabled true`.

All workflow jobs are skipped in the template repository itself (`is_template`), so they start running in a repository created from it.

Requirements: Python 3.11+ for the scripts (stdlib only; GitHub's `ubuntu-latest` has it), `gh` for releases, labels and `wait-merge`. The wrappers `check.sh`/`check.ps1` use `uv` to provide Python; swap in `python3` if you do not use uv.

`multi-pr` section 5 (orchestrator loop) relies on the Claude desktop app starting sessions (`start_session`); in the CLI, run each slice in its own session by hand.

## Patterns worth copying (not files)

These made parallel Claude sessions almost conflict-free in BookForge:

- **Self-registration:** routers, pages and tabs register themselves (folder scan, `import.meta.glob`), so a new feature never edits a central file.
- **Timestamped migrations** tracked by name instead of running numbers.
- **One API-client file per feature** instead of one shared object; **one text/i18n file per feature**, merged at load time.
- **Generated files are not committed** (e.g. API types from OpenAPI); the build regenerates them.
- **Docs as tests:** a test fails when a setting is missing from the README, a relative link is broken, or a guide in `docs/` is not linked.
- **i18n check:** all languages have the same keys, and every backend error code has a UI text.
- **Fake for external/paid services** (e.g. an LLM) used by unit and end-to-end tests; a separate live suite only the owner runs.
- **Sub-folder `CLAUDE.md` files** for backend and frontend conventions, each pointing at one clean template file per pattern.
