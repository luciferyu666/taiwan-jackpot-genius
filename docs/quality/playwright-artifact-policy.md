# Playwright Artifact Policy

Status: Proposed policy
Date: 2026-06-20
Related Goal: Goal-004 Quality Gate Expansion

## Purpose

Define how Taiwan Jackpot Genius handles Playwright traces, screenshots, HTML
reports, logs, and generated output before Playwright E2E is enabled in CI.

This policy does not change Playwright configuration and does not enable CI E2E.

## Current Local Artifact Locations

Current Playwright config is `apps/web/playwright.config.ts`.

Expected generated local artifacts:

- `apps/web/test-results/`
- `apps/web/playwright-report/`
- `apps/web/blob-report/`

Current `.gitignore` already ignores these directories:

```text
apps/web/blob-report/
apps/web/playwright-report/
apps/web/test-results/
```

No `.gitignore` change is required for the current configuration.

## Trace Policy

Current local config:

```ts
trace: "retain-on-failure"
```

Policy:

- Generate and keep traces only on failure.
- Do not commit traces.
- Do not upload traces in CI until CI E2E and artifact upload are explicitly
  approved.
- Review failed traces for secrets, cookies, session storage, member data, and
  production tokens before sharing outside the local development context.

## Screenshot Policy

Current local config:

```ts
screenshot: "only-on-failure"
```

Policy:

- Generate screenshots only on failure.
- Do not commit screenshots.
- Do not upload screenshots in CI until CI E2E and artifact upload are
  explicitly approved.
- Do not upload screenshots that contain member data, private account pages,
  tokens, or production context.

## Video Policy

Current local config does not enable video.

Policy:

- Keep Playwright video disabled by default.
- Treat video as deferred because it captures more user-flow context than a
  screenshot.
- Require explicit human approval before enabling video locally or in CI.

## HTML Report Policy

Current reporter:

```ts
reporter: [["list"]]
```

Policy:

- Local command output uses the list reporter.
- HTML report upload is deferred until a future CI E2E implementation slice.
- If HTML reports are enabled later, upload only after privacy review and use a
  short retention period.

## CI Upload Policy

CI artifact upload is implemented only for the manual Stage 1 workflow at
`.github/workflows/playwright-e2e-manual.yml`.

Goal-004 Slice 8 status: artifact behavior has not been validated in a real
GitHub Actions run. The workflow is configured for failure-only upload with
14-day retention, but no run URL or artifact list exists yet.

For Stage 1:

- upload failure artifacts only by default
- include `apps/web/test-results/` and `apps/web/playwright-report/` when they
  exist
- use 14-day retention for failure artifacts
- avoid uploading video unless separately approved
- avoid uploading artifacts from authenticated member pages until PII review
  exists

PR, push, deployment, schedule, passing-run, video, authenticated/member, and
production artifact upload remain deferred.

## First CI Artifact Validation Status

Current status: `Not run`.

Reason:

- the local repository has no configured Git remote
- Codex cannot safely infer the target GitHub repository
- no GitHub Actions run was triggered from this workspace

Required before promotion:

- real GitHub Actions run URL
- artifact upload status
- artifact retention confirmation
- privacy review confirming no secrets, storage state, cookies, member data,
  raw official lottery dumps, or production payloads were uploaded

## Failure Triage Workflow

When Playwright fails locally:

1. Capture the exact command and result.
2. Inspect the failing test name and assertion.
3. Inspect the retained trace and screenshot locally.
4. Confirm no secrets, cookies, session storage, member data, production tokens,
   or raw official data appear in the artifact before sharing.
5. Classify the failure:
   - product regression
   - test fragility
   - environment/browser provisioning issue
   - backend/API availability issue
   - artifact/privacy issue
6. Fix the smallest relevant scope.
7. Rerun targeted Playwright test(s).
8. Rerun the full E2E suite when browser behavior changed.
9. Record verification evidence and residual risk.

## Git Hygiene

Generated Playwright artifacts must remain untracked. If new output directories
are introduced, update `.gitignore` with generated-artifact paths only. Do not
ignore source tests, config, docs, or verification evidence.
