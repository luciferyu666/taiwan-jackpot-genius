# Playwright GitHub Actions Proposal

Status: Proposal only; not implemented
Date: 2026-06-20
Related Goal: Goal-004 Quality Gate Expansion

## Purpose

Define a concrete future GitHub Actions shape for Taiwan Jackpot Genius
Playwright E2E. This document is review material only. It does not add or
modify `.github/workflows/*`, does not enable CI E2E, and does not make
Playwright a required pull-request gate.

## Recommended Starting Mode

Recommended next status:

- Stage: `Stage 1 - manual workflow_dispatch advisory`
- Blocking: no
- Required by branch protection: no
- Artifact upload: failure-only after separate approval
- Production access: none
- Secrets required: none

Current status remains `Stage 0 - local explicit command only`.

## Trigger Options

| Trigger | Recommendation | Notes |
| --- | --- | --- |
| `workflow_dispatch` | First implementation target | Lowest-risk dry run. Human starts the job when browser provisioning and artifact rules are ready. |
| `pull_request` | Later advisory target | Use only after repeated manual passes. Keep non-blocking until flake and runtime policy are accepted. |
| `push` to `main` | Deferred | Enable only after advisory PR runs are stable. |

## Proposed Workflow Outline

This sample is intentionally not committed as a workflow.

```yaml
name: Playwright E2E Advisory

on:
  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: playwright-e2e-${{ github.ref }}
  cancel-in-progress: true

jobs:
  playwright-e2e:
    name: Playwright E2E Advisory
    runs-on: ubuntu-latest
    timeout-minutes: 15
    # Keep advisory/non-blocking only after platform behavior is reviewed.
    # Another option is to leave this blocking but not mark it required.
    continue-on-error: true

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

      - name: Install Playwright browsers
        run: npx playwright install --with-deps chromium

      - name: Run Playwright E2E
        env:
          CI: true
          E2E_PORT: 13001
          NEXT_PUBLIC_API_BASE_URL: http://127.0.0.1:18080
        run: npm run test:e2e -w @taiwan-jackpot-genius/web

      - name: Upload Playwright artifacts
        if: failure()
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

Open decision:

- The current config uses `channel: "chrome"`. A future implementation must
  either provision Chrome or change the config to bundled Chromium in a separate
  reviewed slice.

## Worker Policy

CI should preserve current stability settings:

- `workers=1`
- `fullyParallel: false`
- no required-gate promotion until repeated-pass evidence exists

Do not add broad retries as a substitute for fixing flaky tests. If retries are
approved later, record retry count and flake classification in verification
evidence.

## Artifact Policy

Initial CI artifact policy:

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

- Job timeout: 15 minutes for manual advisory dry run.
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

## Why This Remains Proposal Only

The workflow is not implemented yet because the project still needs:

- browser provisioning decision
- artifact upload approval
- artifact privacy review
- repeated-pass evidence
- runtime budget acceptance
- flake policy
- owner approval for CI workflow changes

The recommended next implementation step is a separate Stage 1 CI dry-run slice.
