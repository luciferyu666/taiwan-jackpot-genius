# Playwright Manual CI Run Evidence

Status: Blocked - Not run
Date prepared: 2026-06-20
Related Goal: Goal-004 Quality Gate Expansion
Related Slice: Slice 8 - First Manual GitHub Actions Run Evidence

## Summary

The first real GitHub Actions manual run has not been executed.

Local inspection found that the repository has no configured Git remote, so
Codex cannot safely identify the GitHub repository target for `gh workflow run`.
GitHub CLI is available and authenticated, but no workflow run was triggered
from this local workspace.

This document is an evidence placeholder and run-capture template. It must not
be interpreted as a passed CI run.

## Workflow Under Review

| Field | Value |
| --- | --- |
| Workflow name | `Playwright E2E Manual Dry Run` |
| Workflow file | `.github/workflows/playwright-e2e-manual.yml` |
| Trigger type | Manual `workflow_dispatch` |
| Stage | Stage 1 manual advisory |
| PR blocking status | Not blocking |
| Push trigger status | Absent |
| Branch protection impact | None |
| Production access | None |
| Secrets required | None |
| Artifact policy | Failure-only upload from `apps/web/test-results/` and `apps/web/playwright-report/` |
| Artifact retention | 14 days |

## Run Evidence

| Field | Value |
| --- | --- |
| GitHub Actions run URL | Not available - workflow not run |
| Run date/time | Not available - workflow not run |
| Branch | Pending human run |
| Commit SHA | Pending human run |
| Actor | Pending human run |
| Job result | Not run |
| Job duration | Not available |
| Node/npm setup status | Not run in GitHub Actions |
| Browser provisioning status | Not run in GitHub Actions |
| Browser provisioning command | `npm exec -w @taiwan-jackpot-genius/web -- playwright install --with-deps chrome` |
| Playwright command | `npm run test:e2e -w @taiwan-jackpot-genius/web` |
| Playwright result | Not run in GitHub Actions |
| Playwright test count | Not available |
| Artifact upload status | Not validated in GitHub Actions |
| Artifact privacy review | Not performed because no CI artifacts exist |
| Final verdict | Blocked pending first manual GitHub Actions run |

## Local Validation Evidence

These local checks validate the repository state after preparing Slice 8
evidence documents. They do not replace GitHub Actions run evidence.

| Command | Result |
| --- | --- |
| `git diff --check` | Pass. New files were included through intent-to-add before the check. |
| `npm run test:e2e -w @taiwan-jackpot-genius/web` | First attempt timed out at the Codex tool timeout before returning a result; rerun with a longer timeout passed with 22 Playwright tests in 3.0m. |
| `.\scripts\codex-check.ps1 -SkipInstall` | Pass. Lint, frontend lint, mypy, TypeScript typecheck, 120 Python tests, Alembic dry-run, Bandit, Python dependency scan, and npm audit completed. |
| `.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E` | Pass. 22 Playwright tests passed, then backend tests, migration dry-run, security scan, and dependency scans completed. |

Known residual risk:

- npm audit still reports the existing moderate `postcss` advisory through
  `next`; the available forced fix follows a breaking Next.js path and remains
  a pre-production dependency review item.

## Local Blocker

Local command evidence:

- Current branch: `main`
- Current local baseline commit before this Slice 8 docs update: `6996e61`
- `git remote -v`: no remote configured
- `git branch -vv`: `main` has no upstream branch

Because no remote is configured, Codex did not run or guess a GitHub repository
target. This preserves the no-fabrication rule for CI evidence.

## Required Human Action

1. Open the correct GitHub repository.
2. Go to `Actions`.
3. Select `Playwright E2E Manual Dry Run`.
4. Run the workflow manually on the intended branch.
5. Copy the run URL and result into this document.
6. Record browser provisioning status, Playwright test count, artifact status,
   and artifact privacy review.

## Completion Criteria For Updating This Evidence

This evidence can move from `Blocked - Not run` to a concrete run status only
after all of the following are recorded:

- real GitHub Actions run URL
- exact branch and commit SHA
- run result
- browser provisioning result
- Playwright command result and test count
- artifact upload behavior
- artifact privacy review
- final rubric decision

Until then, Goal-004 Slice 8 remains prepared but incomplete.
