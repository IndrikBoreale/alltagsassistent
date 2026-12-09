# Versioning and releases

The project uses semantic versioning (`MAJOR.MINOR.PATCH`). The version is the same in every
file listed under `[release] version_files` in `scripts/project.toml`; CI checks that with
`python3 scripts/release.py check`.

## Release labels
Every PR declares how it changes the version with exactly one label. The `Release label`
check fails without one. Set it when creating the PR (`gh pr create --label ...`); a label
added within two minutes of opening still passes, and a re-run reads the current labels.

| Label | When | Examples |
|---|---|---|
| `release:major` | The user has to act or loses something: old data or files no longer load, a migration cannot be undone, setup changes, a feature is removed. | New file format without import of the old one; new required setting |
| `release:minor` | New feature or setting that works without the user doing anything. | A new page, a new export option |
| `release:patch` | Bug fix or small correction of existing behaviour. | Wrong count, broken button, text fix |
| `release:none` | Nothing the user notices: docs, CI, tests, refactors, mechanical PRs. Not listed in the changelog. | Splitting a file, README update |

When in doubt between two labels, take the higher one. A PR never edits the version files or
`CHANGELOG.md` itself; parallel PRs would conflict, and the merge order decides the number.

Dependabot PRs open with `release:none`. Before merging, switch to `release:patch` if the
update fixes a security alert or changes something users notice.

## The release PR
`.github/workflows/release.yml` runs after every merge into `main`. It calls
`scripts/release.py prepare`, which reads the labels of all PRs merged since the last `v*`
tag, takes the highest one and bumps the version (major: `2.0.0`, minor: `1.3.0`, patch:
`1.2.1`). It writes the version files, runs the `post_bump` commands (lock files), adds a
`CHANGELOG.md` section, and keeps one open PR **"Release vX.Y.Z"** on branch `release/next`
up to date. If only `release:none` PRs were merged, there is no release PR.

To release, the owner merges the release PR. The workflow then tags `vX.Y.Z` on `main` and
publishes a GitHub Release with the changelog section as notes. Like every PR, only the owner
merges it; it is never merged automatically.

Before it creates the Release, the workflow runs `scripts/package_skills.py` and passes the
skill ZIPs to `gh release create`. A failing packager therefore stops the run before any tag or
Release exists, and a re-run retries the whole release. The ZIPs are `alltagsassistent-<skill>-<version>.zip` per skill plus `alltagsassistent-<version>.zip`
with all skills. Each ZIP has `<skill>/SKILL.md` at its root (the layout the Claude app needs for
upload); `tests.md` is left out. Build them locally with `python scripts/package_skills.py dist <version>`.

The first release is `first_release` from `scripts/project.toml`; PRs merged before labels
existed are listed under "Other changes" and count as a patch.

Preview the next release locally: `python3 scripts/release.py prepare --dry-run`.
