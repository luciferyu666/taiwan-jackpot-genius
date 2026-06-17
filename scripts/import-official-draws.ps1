param(
    [Parameter(Mandatory = $true)]
    [string]$Path,

    [string]$SourceId = "taiwanlottery-result-download",

    [switch]$Persist,

    [string]$DatabaseUrl
)

$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent $PSScriptRoot
$apiSrc = Join-Path $repoRoot "apps\api\src"
$python = Join-Path $repoRoot ".venv\Scripts\python.exe"
$env:PYTHONIOENCODING = "utf-8"

if (-not (Test-Path $python)) {
    $python = "python"
}

if ($env:PYTHONPATH) {
    $env:PYTHONPATH = "$apiSrc;$env:PYTHONPATH"
} else {
    $env:PYTHONPATH = $apiSrc
}

$arguments = @(
    "-m",
    "tjg_api.cli.import_official_draws",
    "--path",
    $Path,
    "--source-id",
    $SourceId
)

if ($Persist) {
    $arguments += "--persist"
}

if ($DatabaseUrl) {
    $arguments += @("--database-url", $DatabaseUrl)
}

& $python @arguments
exit $LASTEXITCODE
