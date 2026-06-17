param(
    [Parameter(Mandatory = $true)]
    [string]$GameCode,

    [string]$Strategy = "balanced",

    [int]$MinTrainingDraws = 1,

    [int]$BaselineSeed = 20260617,

    [string]$DrawHistoryJson,

    [string]$OfficialCsvPath,

    [string]$SourceId = "taiwanlottery-result-download"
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
    "tjg_api.cli.run_backtest",
    "--game-code",
    $GameCode,
    "--strategy",
    $Strategy,
    "--min-training-draws",
    "$MinTrainingDraws",
    "--baseline-seed",
    "$BaselineSeed",
    "--source-id",
    $SourceId
)

if ($DrawHistoryJson) {
    $arguments += @("--draw-history-json", $DrawHistoryJson)
}

if ($OfficialCsvPath) {
    $arguments += @("--official-csv-path", $OfficialCsvPath)
}

& $python @arguments
exit $LASTEXITCODE
