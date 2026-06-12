param(
  [switch]$RemoveVolumes
)

$ErrorActionPreference = "Stop"

$repoRoot = Resolve-Path -LiteralPath (Join-Path $PSScriptRoot "..")
Set-Location -LiteralPath $repoRoot

$composeArgs = @("compose", "-f", "compose.yaml", "down")
if ($RemoveVolumes) {
  $composeArgs += "--volumes"
}

& docker @composeArgs
if ($LASTEXITCODE -ne 0) {
  throw "Docker Compose failed with exit code $LASTEXITCODE."
}
