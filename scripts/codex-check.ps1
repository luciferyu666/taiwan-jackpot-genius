param(
  [switch]$SkipInstall,
  [switch]$IncludeE2E
)

$ErrorActionPreference = "Stop"

$repoRoot = Resolve-Path -LiteralPath (Join-Path $PSScriptRoot "..")
Set-Location -LiteralPath $repoRoot

$venvPython = Join-Path $repoRoot ".venv\Scripts\python.exe"
if (-not (Test-Path -LiteralPath $venvPython) -and (Test-Path -LiteralPath ".python-version")) {
  $pythonVersion = (Get-Content -LiteralPath ".python-version").Trim()
  $pythonMajorMinor = ($pythonVersion -split "\.")[0..1] -join "."
  if (Get-Command py -ErrorAction SilentlyContinue) {
    py "-$pythonMajorMinor" -m venv .venv
  }
}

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

Invoke-Step "Frontend lint" {
  npm run lint:frontend
}

Invoke-Step "Type check" {
  & $python -m mypy --config-file apps/api/pyproject.toml apps/api/src
}

if (Test-Path -LiteralPath "package.json") {
  Invoke-Step "TypeScript type check" {
    npm run typecheck
  }
}

if ($IncludeE2E) {
  if (-not (Test-Path -LiteralPath "apps/web/package.json")) {
    throw "Frontend E2E requested, but apps/web/package.json was not found."
  }

  Invoke-Step "Frontend E2E smoke" {
    npm run test:e2e -w @taiwan-jackpot-genius/web
  }
}

Invoke-Step "Unit test with coverage" {
  & $python -m pytest apps/api --cov=tjg_api --cov-branch --cov-report=term-missing:skip-covered --cov-report=xml:coverage.xml
}

Invoke-Step "Migration check" {
  .\scripts\migration-dry-run.ps1
}

Invoke-Step "Security scan" {
  & $python -m bandit -q -r apps/api/src
}

Invoke-Step "Dependency vulnerability scan" {
  .\scripts\dependency-scan.ps1 -SkipInstall
}

Write-Host ""
Write-Host "Codex checks completed."
