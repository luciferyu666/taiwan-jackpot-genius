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

throw "Migration directory exists but migration dry-run is not configured yet: $($existing -join ', ')"
