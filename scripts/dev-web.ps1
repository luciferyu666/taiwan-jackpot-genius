param(
  [switch]$SkipInstall
)

$ErrorActionPreference = "Stop"

. "$PSScriptRoot\lib\dev-env.ps1"

$repoRoot = Get-RepoRoot
Set-Location -LiteralPath $repoRoot
Import-DevEnv -Path ".env"

$webDir = Join-Path $repoRoot "apps\web"
$packageJson = Join-Path $webDir "package.json"

if (-not (Test-Path -LiteralPath $packageJson)) {
  Write-Error "apps/web is not scaffolded yet. Create the Next.js app before running this script."
  exit 1
}

Set-Location -LiteralPath $webDir

if (-not $SkipInstall -and -not (Test-Path -LiteralPath "node_modules")) {
  npm install
  if ($LASTEXITCODE -ne 0) {
    throw "Frontend dependency install failed with exit code $LASTEXITCODE."
  }
}

$webHost = if ($env:WEB_HOST) { $env:WEB_HOST } else { "127.0.0.1" }
$webPort = if ($env:WEB_PORT) { $env:WEB_PORT } else { "13000" }
$env:HOSTNAME = $webHost
$env:PORT = $webPort

npm run dev
if ($LASTEXITCODE -ne 0) {
  throw "Frontend dev server failed with exit code $LASTEXITCODE."
}
