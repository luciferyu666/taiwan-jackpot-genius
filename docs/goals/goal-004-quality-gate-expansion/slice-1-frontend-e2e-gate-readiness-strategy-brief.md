# Goal-004 Slice 1: Frontend E2E Gate Readiness Strategy Brief

Status: Complete
Last updated: 2026-06-19
Primary WBS: WBS-14.03, WBS-14.04, WBS-14.07, WBS-16.02
Verification: `docs/verification/goal-004-quality-gate-expansion.md`

## Mission

Assess the current quality gate after Goal-003 Slice 9 and prepare a safe
frontend E2E gate path without changing the default local gate or GitHub
Actions behavior prematurely.

This slice turns the existing Playwright route smoke suite into an explicit,
opt-in local blocking gate through `.\scripts\codex-check.ps1 -IncludeE2E`.

## Non-goals

- Do not add Playwright to the default `codex-check` path.
- Do not add Playwright to GitHub Actions CI yet.
- Do not install browsers automatically from the quality script.
- Do not add or upgrade frontend dependencies.
- Do not change product UI, backend routes, database migrations, auth, member
  flows, recommendation logic, ML behavior, official import automation, or
  deployment configuration.
- Do not hide, downgrade, or silently ignore existing quality-gate failures.

## Affected Modules

- `scripts/codex-check.ps1`
- `docs/quality/current-quality-gates-assessment.md`
- `docs/quality/playwright-gate-readiness-plan.md`
- `docs/verification/goal-004-quality-gate-expansion.md`
- `docs/goals/goal-004-quality-gate-expansion/`
- Project tracking docs and memory if verification passes.

## Source of Truth

- `AGENTS.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-2-goal-003-read-only-dashboard.md`
- `.agents/memory/tasks/phase-2-frontend-seo-a11y-readiness.md`
- `docs/goals/goal-004-quality-gate-expansion.md`
- `docs/verification/README.md`
- `scripts/codex-check.ps1`
- `.github/workflows/ci.yml`
- `apps/web/playwright.config.ts`
- `apps/web/e2e/read-only-dashboard.spec.ts`

## Current Context

Goal-003 Slice 9 left a working frontend Playwright route smoke suite with 22
tests. The suite covers public read-only routes, metadata, sitemap, robots,
basic accessibility smoke checks, compliance copy, forbidden wording absence,
unknown route safety, invalid query safety, and mobile no-horizontal-overflow
checks.

The suite is still explicit-only. The default quality gate and CI currently run
lint, type checks, backend tests with coverage, migration dry-run, Bandit, and
dependency scans, but do not run Playwright.

## Gate Decision

Adopt a three-tier quality gate model for this slice.

| Tier | Gate | Decision |
| --- | --- | --- |
| Required default | Existing `codex-check` steps | Keep blocking and unchanged by default. |
| Required when requested | Frontend Playwright E2E | Add `-IncludeE2E` opt-in flag that fails the command if E2E fails or the frontend package is missing. |
| Future promotion candidate | CI Playwright E2E | Do not enable in CI until browser provisioning, artifact capture, runtime budget, and flake policy are documented and tested. |

## Implementation Plan

1. Document the current quality gates and their blocking/advisory status.
2. Document Playwright readiness, promotion criteria, and residual risks.
3. Add `-IncludeE2E` to `scripts/codex-check.ps1` with no default behavior
   change.
4. Record verification evidence for the new opt-in gate.
5. Update project state, WBS, roadmap, and memory only after the checks pass.

## Playwright Promotion Criteria

Before Playwright becomes a default local or CI gate, the project needs:

- Browser provisioning policy for CI.
- Deterministic command and package workspace target.
- Failure artifacts such as HTML report, screenshots, traces, or test results.
- Runtime budget accepted for the default gate.
- Flake triage policy with rerun and investigation rules.
- At least several consecutive local and CI passes on the same suite.
- Clear residual-risk handling for browser version drift.

Official Playwright CI guidance expects CI setup to install browser binaries and
system dependencies or use a prepared Docker image. This repo's current CI does
not yet include that setup, so CI promotion is intentionally deferred.

## Validation Plan

Run:

```powershell
git diff --check
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E
```

## Stop Conditions

Stop and revise if:

- The E2E gate requires a new dependency or browser install.
- The default `codex-check` path changes unintentionally.
- CI cannot reproduce the gate without new browser provisioning.
- The E2E suite becomes flaky under the same local environment.
- Any command requires secrets, production access, external writes, or member
  data.

## Human Approval Gates

Human approval is required before:

- Promoting E2E to default `codex-check`.
- Adding E2E to CI.
- Installing or pinning new browser automation dependencies.
- Changing CI permissions, secrets, or artifact retention policy.
- Changing vulnerability block thresholds.

## Strategy Self-Review

Planned review after verification:

- Confirm default gate behavior stayed unchanged.
- Confirm `-IncludeE2E` is blocking when invoked.
- Confirm documentation distinguishes current state from future promotion.
- Confirm no product, backend, DB, automation, external tool, or deployment
  behavior changed.
