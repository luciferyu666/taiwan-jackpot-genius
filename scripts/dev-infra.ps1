param(
  [switch]$CreateEnv
)

$ErrorActionPreference = "Stop"

$repoRoot = Resolve-Path -LiteralPath (Join-Path $PSScriptRoot "..")
Set-Location -LiteralPath $repoRoot

if ($CreateEnv -and -not (Test-Path -LiteralPath ".env")) {
  Copy-Item -LiteralPath ".env.example" -Destination ".env"
  Write-Host "Created .env from .env.example"
}

$composeArgs = @("compose")
if (Test-Path -LiteralPath ".env") {
  $composeArgs += @("--env-file", ".env")
}
$composeArgs += @("-f", "compose.yaml", "up", "-d", "postgres", "redis")

& docker @composeArgs
if ($LASTEXITCODE -ne 0) {
  throw "Docker Compose failed with exit code $LASTEXITCODE."
}

& docker compose -f compose.yaml ps
