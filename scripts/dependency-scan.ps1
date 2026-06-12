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
  Invoke-Step "Install Node workspace dependencies" {
    npm install
  }

  Invoke-Step "Install API dev dependencies" {
    & $python -m pip install -e "apps/api[dev]"
  }
}

Invoke-Step "Node dependency vulnerability scan" {
  npm audit --audit-level=high
}

Invoke-Step "Python dependency vulnerability scan" {
  & $python -m pip_audit apps/api --desc off --ignore-vuln PYSEC-2026-161
}
