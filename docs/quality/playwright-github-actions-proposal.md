# Playwright GitHub Actions Proposal

Status: Stage 1 manual workflow implemented
Date: 2026-06-20
Related Goal: Goal-004 Quality Gate Expansion

## Purpose

Define a concrete future GitHub Actions shape for Taiwan Jackpot Genius
Playwright E2E.

Goal-004 Slice 7 implements the Stage 1 manual dry-run workflow at
`.github/workflows/playwright-e2e-manual.yml`. It does not add pull-request,
push, deployment, schedule, or production triggers, and it does not make
Playwright a required pull-request gate.

## Recommended Starting Mode

Recommended next status:

- Stage: `Stage 1 - manual workflow_dispatch advisory`
- Blocking: no
- Required by branch protection: no
- Artifact upload: failure-only, 14-day retention
- Production access: none
- Secrets required: none

Current status is `Stage 1 - manual workflow_dispatch advisory`.

## First Manual Run Evidence Status

Goal-004 Slice 8 prepared the first-run evidence process, but the first real
GitHub Actions manual run is not complete.

Current evidence:

- run URL: not available
- workflow result: not run
- CI browser provisioning validation: not run
- CI artifact validation: not run
- blocker: local repository has no configured Git remote, so Codex cannot
  safely infer a GitHub repository target for `gh workflow run`

Use `docs/quality/playwright-manual-github-actions-run-checklist.md` for the
human-run procedure and record the result in
`docs/quality/playwright-manual-ci-run-evidence.md`.

## Trigger Options

| Trigger | Recommendation | Notes |
| --- | --- | --- |
| `workflow_dispatch` | First implementation target | Lowest-risk dry run. Human starts the job when browser provisioning and artifact rules are ready. |
| `pull_request` | Later advisory target | Use only after repeated manual passes. Keep non-blocking until flake and runtime policy are accepted. |
| `push` to `main` | Deferred | Enable only after advisory PR runs are stable. |

## Implemented Workflow Outline

Implemented path:

- `.github/workflows/playwright-e2e-manual.yml`

```yaml
name: Playwright E2E Manual Dry Run

on:
  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: playwright-e2e-${{ github.ref }}
  cancel-in-progress: true

jobs:
  playwright-e2e:
    name: Playwright E2E Manual Dry Run
    runs-on: ubuntu-latest
    timeout-minutes: 25

    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version-file: .node-version
          cache: npm

      - name: Install Node dependencies
        run: npm ci

      - name: Install Google Chrome for Playwright
        run: npm exec -w @taiwan-jackpot-genius/web -- playwright install --with-deps chrome

      - name: Run Playwright E2E
        env:
          CI: true
          E2E_PORT: 13001
          NEXT_PUBLIC_API_BASE_URL: http://127.0.0.1:18080
        run: npm run test:e2e -w @taiwan-jackpot-genius/web

      - name: Upload Playwright artifacts
        if: ${{ failure() && !cancelled() }}
        uses: actions/upload-artifact@v4
        with:
          name: playwright-artifacts
          path: |
            apps/web/test-results/
            apps/web/playwright-report/
          retention-days: 14
          if-no-files-found: ignore
```

## Setup Notes

Use the repository conventions:

- Node version comes from `.node-version`.
- Package install uses `npm ci`.
- E2E command is `npm run test:e2e -w @taiwan-jackpot-genius/web`.
- Current Playwright config builds and starts the Next.js app through
  `webServer` unless `E2E_BASE_URL` is set.
- Current Playwright config uses `channel: "chrome"`, so the manual workflow
  provisions Google Chrome through the workspace Playwright dependency.

## Worker Policy

CI should preserve current stability settings:

- `workers=1`
- `fullyParallel: false`
- no required-gate promotion until repeated-pass evidence exists

Do not add broad retries as a substitute for fixing flaky tests. If retries are
approved later, record retry count and flake classification in verification
evidence.

## Artifact Policy

Stage 1 artifact policy:

- Upload only on failure.
- Include `apps/web/test-results/` for traces and screenshots.
- Include `apps/web/playwright-report/` only if an HTML reporter is enabled in a
  future reviewed config change.
- Do not upload video unless separately approved.
- Retention: 14 days for failure artifacts.
- Release-candidate evidence retention: 30 days only after approval.

Do not upload:

- `.env`
- secrets or tokens
- cookies
- local storage
- session storage
- storage state
- member PII
- raw official lottery source dumps
- production payloads or production database dumps

## Timeout Policy

Recommended starting limits:

- Job timeout: 25 minutes for manual advisory dry run.
- Existing Playwright test timeout: keep current config unless evidence shows a
  CI-specific issue.
- Do not raise timeouts to hide slow failures without triage.

## Failure Triage Notes

When the proposed job fails:

1. Confirm whether local `.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E`
   reproduces it.
2. Classify the failure as app regression, browser provisioning, API dependency,
   test fragility, timeout, or artifact privacy issue.
3. Attach sanitized logs and artifact names to verification evidence.
4. Do not skip or quarantine tests without a recorded reason and owner approval.

## Remaining Deferred Work

The manual workflow is implemented, but these remain deferred:

- first real GitHub Actions manual run evidence
- repeated-pass evidence
- runtime budget acceptance
- flake policy
- pull-request trigger
- push trigger
- branch-protection required gate
- authenticated/member E2E
