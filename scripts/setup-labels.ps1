# Creates (or updates) the labels the workflows and skills rely on. Run once per repository.
# Usage: scripts/setup-labels.ps1 [-Repo owner/repo]   (default: the repository of the current folder)
param([string]$Repo)
$repoArg = if ($Repo) { @('--repo', $Repo) } else { @() }
$labels = @(
    @('release:major', 'b60205', 'Breaking: users must act or lose something (docs/releasing.md)'),
    @('release:minor', '0e8a16', 'New feature or setting, works without user action'),
    @('release:patch', '1d76db', 'Bug fix or small correction'),
    @('release:none',  'cccccc', 'Nothing users notice: docs, CI, tests, refactors'),
    @('owner-check',   'fbca04', 'TD-nnn: something only the owner can verify or decide'),
    @('bug',           'd73a4a', 'Known wrong behaviour'),
    @('tech-debt',     '5319e7', 'Known limitation or debt to fix later'),
    @('enhancement',   'a2eeef', 'Idea or feature request')
)
foreach ($l in $labels) {
    gh label create $l[0] --color $l[1] --description $l[2] --force @repoArg
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}
