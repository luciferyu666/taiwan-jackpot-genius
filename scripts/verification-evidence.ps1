param(
  [string]$OutputPath
)

$ErrorActionPreference = "Stop"

$repoRoot = Resolve-Path -LiteralPath (Join-Path $PSScriptRoot "..")
Set-Location -LiteralPath $repoRoot

function Get-FileHashValue {
  param(
    [Parameter(Mandatory = $true)]
    [string]$Path
  )

  if (-not (Test-Path -LiteralPath $Path)) {
    return "Not available"
  }

  return (Get-FileHash -Algorithm SHA256 -LiteralPath $Path).Hash.ToLowerInvariant()
}

function Get-CommandOutput {
  param(
    [Parameter(Mandatory = $true)]
    [scriptblock]$Command
  )

  try {
    $output = & $Command 2>$null
    if ($LASTEXITCODE -ne 0) {
      return "Not available"
    }
    return (($output | Out-String).Trim())
  } catch {
    return "Not available"
  }
}

$generatedAt = (Get-Date).ToString("yyyy-MM-dd HH:mm:ss zzz")
$commitHash = Get-CommandOutput { git rev-parse HEAD }
$branchName = Get-CommandOutput { git branch --show-current }
$remoteUrl = Get-CommandOutput { git remote get-url origin }
$statusLines = @(git status --short)
$worktreeStatus = if ($statusLines.Count -eq 0) { "clean" } else { "dirty" }

$pythonVersion = Get-CommandOutput { .\.venv\Scripts\python --version }
if ($pythonVersion -eq "Not available") {
  $pythonVersion = Get-CommandOutput { python --version }
}

$nodeVersion = Get-CommandOutput { node --version }
$npmVersion = Get-CommandOutput { npm --version }

$ciRunUrl = "Not available"
if ($env:GITHUB_SERVER_URL -and $env:GITHUB_REPOSITORY -and $env:GITHUB_RUN_ID) {
  $ciRunUrl = "$($env:GITHUB_SERVER_URL)/$($env:GITHUB_REPOSITORY)/actions/runs/$($env:GITHUB_RUN_ID)"
}

$packageLockHash = Get-FileHashValue "package-lock.json"
$pythonManifestHash = Get-FileHashValue "apps/api/pyproject.toml"

$content = @"
# Verification Evidence

Generated at: $generatedAt

## Traceability

| Field | Value |
| --- | --- |
| Commit hash | $commitHash |
| Branch | $branchName |
| Worktree status | $worktreeStatus |
| Remote URL | $remoteUrl |
| CI run URL | $ciRunUrl |

## Environment

| Field | Value |
| --- | --- |
| Python version | $pythonVersion |
| Node version | $nodeVersion |
| npm version | $npmVersion |

## Dependency Hashes

| File | SHA-256 |
| --- | --- |
| package-lock.json | $packageLockHash |
| apps/api/pyproject.toml | $pythonManifestHash |

## Commands

    .\scripts\codex-check.ps1 -SkipInstall

## Results

| Check | Result |
| --- | --- |
| Lint | Fill from command output |
| Type check | Fill from command output |
| Unit tests | Fill from command output |
| Coverage summary | Fill from pytest-cov output |
| Migration check | Fill from command output |
| Security scan | Fill from command output |
| Dependency vulnerability scan | Fill from command output |

## Residual Risk

- CI run URL is Not available for local-only verification.
- Replace this section with actual advisories, skipped checks, unavailable subsystems, or approved exceptions before release.
"@

if ($OutputPath) {
  $parent = Split-Path -Parent $OutputPath
  if ($parent) {
    New-Item -ItemType Directory -Force -Path $parent | Out-Null
  }
  Set-Content -LiteralPath $OutputPath -Value $content -Encoding UTF8
} else {
  $content
}
