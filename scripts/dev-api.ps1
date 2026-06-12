param(
  [switch]$SkipInstall,
  [switch]$NoReload
)

$ErrorActionPreference = "Stop"

. "$PSScriptRoot\lib\dev-env.ps1"

$repoRoot = Get-RepoRoot
Set-Location -LiteralPath $repoRoot
Import-DevEnv -Path ".env"

$venvPython = Join-Path $repoRoot ".venv\Scripts\python.exe"
if (-not (Test-Path -LiteralPath $venvPython)) {
  $pythonVersion = (Get-Content -LiteralPath ".python-version").Trim()
  $pythonMajorMinor = ($pythonVersion -split "\.")[0..1] -join "."
  if (Get-Command py -ErrorAction SilentlyContinue) {
    py "-$pythonMajorMinor" -m venv .venv
  } else {
    python -m venv .venv
  }
}

$python = $venvPython

if (-not $SkipInstall) {
  & $python -m pip install -e "apps/api[dev]"
  if ($LASTEXITCODE -ne 0) {
    throw "API dependency install failed with exit code $LASTEXITCODE."
  }
}

$apiHost = if ($env:API_HOST) { $env:API_HOST } else { "127.0.0.1" }
$apiPort = if ($env:API_PORT) { $env:API_PORT } else { "18080" }

$uvicornArgs = @(
  "-m", "uvicorn",
  "tjg_api.main:app",
  "--app-dir", "apps/api/src",
  "--host", $apiHost,
  "--port", $apiPort
)

if (-not $NoReload) {
  $uvicornArgs += "--reload"
}

if (Test-Path -LiteralPath ".env") {
  $uvicornArgs += @("--env-file", ".env")
}

& $python @uvicornArgs
