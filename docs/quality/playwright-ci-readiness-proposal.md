# Playwright CI Readiness Proposal

Status: Proposal only
Date: 2026-06-20
Related Goal: Goal-004 Quality Gate Expansion

## Purpose

Define a conservative future GitHub Actions structure for Playwright E2E without
implementing it in this slice.

CI E2E remains deferred until human approval gates are satisfied.

## Recommended Future Job Shape

Recommended job name:

```yaml
e2e:
  name: Frontend Playwright E2E
```

Recommended trigger policy:

- start with `workflow_dispatch` or pull-request label/manual dispatch
- later promote to pull requests after repeated-pass evidence
- do not make it required until browser provisioning and artifact capture are
  stable

Recommended high-level steps:

1. Checkout.
2. Setup Node from `.node-version`.
3. `npm ci`.
4. Install/provision browser:
   - either install Chrome for current `channel: "chrome"`, or
   - use Playwright bundled Chromium after a reviewed config change.
5. Setup Python and install API dev dependencies only if the E2E job starts the
   local API.
6. Start API test service or point `NEXT_PUBLIC_API_BASE_URL` to an approved
   local test endpoint.
7. Run:

```powershell
npm run test:e2e -w @taiwan-jackpot-genius/web
```

8. Upload failure artifacts only:
   - Playwright report if enabled
   - trace on failure
   - screenshot on failure
9. Set retention days, recommended 14 days for failure artifacts.

## Recommended Playwright Settings For CI

Keep:

- `workers: 1`
- `fullyParallel: false`
- `trace: "retain-on-failure"`
- `screenshot: "only-on-failure"`

Defer:

- video
- authenticated member E2E
- production environment E2E
- external service E2E

## Artifact Upload Policy

Upload only after approval:

- failure traces
- failure screenshots
- sanitized HTML report if enabled

Do not upload:

- browser cookies
- session storage
- local storage with tokens
- `.env`
- production tokens
- member PII
- raw official lottery source dumps

## Failure Triage Steps

1. Confirm whether the failure is reproducible with local
   `.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E`.
2. Inspect CI logs.
3. Inspect failure artifact locally or in GitHub if upload is approved.
4. Classify root cause:
   - app regression
   - backend/API availability
   - browser provisioning
   - test fragility
   - network/runtime timeout
   - artifact privacy issue
5. Create a small follow-up task with exact failing test names and artifact
   references.
6. Do not disable or skip tests without recording the reason in verification
   evidence.

## Enablement Criteria

Do not enable CI E2E until these are satisfied:

- browser provisioning strategy is chosen and tested
- artifact upload and retention are approved
- artifact privacy review is complete
- CI runtime budget is accepted
- repeated local E2E passes are recorded
- at least one CI dry run passes without requiring production secrets
- failure triage owner and process are documented

## Deferred Decision

Decision: keep CI E2E deferred in Slice 5.

Reason:

This slice establishes policy and readiness criteria only. Adding or modifying
GitHub Actions is a separate implementation slice that should be reviewed after
browser provisioning, artifacts, runtime budget, and privacy policy are accepted.

## Slice 6 Follow-up

Goal-004 Slice 6 added the more concrete review artifact:

- `docs/quality/playwright-github-actions-proposal.md`
- `docs/quality/playwright-nonblocking-ci-dry-run-plan.md`

Goal-004 Slice 7 implements Stage 1 at
`.github/workflows/playwright-e2e-manual.yml`. PR, push, deployment, schedule,
branch-protection, and default-gate promotion remain deferred.
