param(
  [switch]$SkipInstall
)

$ErrorActionPreference = "Stop"

$repoRoot = Resolve-Path -LiteralPath (Join-Path $PSScriptRoot "..")
Set-Location -LiteralPath $repoRoot

$venvPython = Join-Path $repoRoot ".venv\Scripts\python.exe"
if (Test-Path -LiteralPath $venvPython) {
  $python = $venvPython
} else {
  $python = "python"
}

function Invoke-Step {
  param(
    [Parameter(Mandatory = $true)]
    [string]$Name,
    [Parameter(Mandatory = $true)]
    [scriptblock]$Command
  )

  Write-Host ""
  Write-Host "==> $Name"
  $global:LASTEXITCODE = 0
  & $Command
  if ($LASTEXITCODE -ne 0) {
    throw "$Name failed with exit code $LASTEXITCODE."
  }
}

if (-not $SkipInstall) {
  if (Test-Path -LiteralPath "package.json") {
    Invoke-Step "Install Node workspace dependencies" {
      npm install
    }
  }

  Invoke-Step "Install API dev dependencies" {
    & $python -m pip install -e "apps/api[dev]"
  }
}

Invoke-Step "Lint" {
  & $python -m ruff check --config apps/api/pyproject.toml apps/api/src apps/api/tests
}

Invoke-Step "Type check" {
  & $python -m mypy --config-file apps/api/pyproject.toml apps/api/src
}

if (Test-Path -LiteralPath "package.json") {
  Invoke-Step "TypeScript type check" {
    npm run typecheck
  }
}

Invoke-Step "Unit test" {
  & $python -m pytest apps/api
}

Invoke-Step "Migration check" {
  $migrationPaths = @(
    "apps/api/migrations",
    "apps/api/alembic",
    "infra/db/migrations"
  )
  $existing = $migrationPaths | Where-Object { Test-Path -LiteralPath $_ }
  if ($existing.Count -eq 0) {
    Write-Host "No migration directory exists yet; migration check passed for current stage."
  } else {
    throw "Migration directory exists but migration drift check is not configured yet: $($existing -join ', ')"
  }
}

Invoke-Step "Security scan" {
  & $python -m bandit -q -r apps/api/src
}

Write-Host ""
Write-Host "Codex checks completed."
