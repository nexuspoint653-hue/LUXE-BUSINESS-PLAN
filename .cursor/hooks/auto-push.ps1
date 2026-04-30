# Pushes repo to GitHub after an agent run (Cursor "stop" hook) so Netlify can deploy.
# Requires: git remote "origin", branch "main", and credentials that allow `git push`.
$ErrorActionPreference = "Continue"
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
Set-Location $repoRoot
if (-not (Test-Path (Join-Path $repoRoot ".git"))) { exit 0 }

$dirty = git status --porcelain 2>$null
if (-not $dirty) { exit 0 }

git add -A 2>$null
$staged = git diff --cached --name-only 2>$null
if (-not $staged) { exit 0 }

$msg = "chore: auto-publish $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
git commit -m $msg 2>&1 | Out-Null
if ($LASTEXITCODE -ne 0) { exit 0 }

git push origin main 2>&1 | Out-Null
exit 0
