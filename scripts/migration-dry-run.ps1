$ErrorActionPreference = "Stop"

$repoRoot = Resolve-Path -LiteralPath (Join-Path $PSScriptRoot "..")
Set-Location -LiteralPath $repoRoot

$migrationPaths = @(
  "apps/api/migrations",
  "apps/api/alembic",
  "infra/db/migrations"
)

$existing = $migrationPaths | Where-Object { Test-Path -LiteralPath $_ }

if ($existing.Count -eq 0) {
  Write-Host "No migration directory exists yet; migration dry-run passed for current stage."
  exit 0
}

$alembicConfig = "apps/api/alembic.ini"
if (-not (Test-Path -LiteralPath $alembicConfig)) {
  throw "Migration directory exists but Alembic config is missing: $($existing -join ', ')"
}

$venvPython = Join-Path $repoRoot ".venv\Scripts\python.exe"
if (Test-Path -LiteralPath $venvPython) {
  $python = $venvPython
} else {
  $python = "python"
}

& $python -m alembic -c $alembicConfig upgrade head --sql | Out-Null
if ($LASTEXITCODE -ne 0) {
  throw "Alembic migration dry-run failed with exit code $LASTEXITCODE."
}

Write-Host "Alembic migration dry-run passed."
