# Playwright Current Config Assessment

Status: Current-state assessment
Date: 2026-06-20
Related Goal: Goal-004 Quality Gate Expansion
Config reviewed: `apps/web/playwright.config.ts`

## Summary

The current Playwright config is suitable for local opt-in E2E smoke testing.
It is not yet sufficient for CI E2E because CI browser provisioning, artifact
upload, retention, and failure triage policy are not implemented.

No config change is required in this slice.

## Current Configuration

| Area | Current setting | Assessment |
| --- | --- | --- |
| Test directory | `./e2e` | Clear and scoped to web route smoke tests. |
| Timeout | `60_000` test timeout, `10_000` expect timeout | Reasonable for local Next.js startup and route checks. |
| Parallelism | `fullyParallel: false`, `workers: 1` | Conservative and CI-friendly. |
| Reporter | `reporter: [["list"]]` | Good for local logs; CI artifact/reporting would need a future reporter decision. |
| Browser channel | `channel: "chrome"` | Works locally when Chrome is available; CI must install/provision Chrome or change strategy explicitly. |
| Base URL | `E2E_BASE_URL` or `http://127.0.0.1:${E2E_PORT ?? "13001"}` | Good for local override and future CI injection. |
| Web server | Builds then runs `next start` if `E2E_BASE_URL` is not set. | Reproducible local production-mode smoke path; CI runtime budget must account for build/start. |
| API base env | `NEXT_PUBLIC_API_BASE_URL` defaults to `http://127.0.0.1:18080` in webServer env. | Future CI E2E must provide or start a compatible API if tests depend on API-backed states. |
| Screenshot | `only-on-failure` | Conservative and acceptable. |
| Trace | `retain-on-failure` | Conservative and acceptable; upload remains deferred. |
| Video | not configured | Disabled by default; acceptable. |
| Output directory | Playwright defaults under the web workspace. | Current generated output directories are ignored by git. |

## Gitignore Assessment

Current `.gitignore` includes:

```text
apps/web/blob-report/
apps/web/playwright-report/
apps/web/test-results/
```

Result:

- Playwright generated artifact outputs are ignored.
- No `.gitignore` change is needed for this slice.

## CI Suitability

Ready for CI:

- deterministic workers=1
- explicit local production build/start path
- failure-only screenshot and trace policy
- environment variable support for base URL and port

Not ready for CI:

- Default CI workflow does not install Playwright browsers.
- Default CI workflow does not install or provision Chrome for `channel: "chrome"`.
- CI workflow does not define failure triage ownership.
- CI workflow does not define runtime budget or flake policy.
- E2E backend/API dependency strategy is not documented as an executable CI job.

Slice 7 adds `.github/workflows/playwright-e2e-manual.yml` as a manual-only
Stage 1 dry-run workflow that provisions Chrome and uploads failure artifacts
with 14-day retention. That workflow still needs a first real GitHub Actions
run before CI suitability can be upgraded beyond advisory.

## Required Decisions Before CI E2E

Before enabling Playwright in GitHub Actions, decide:

1. Browser provisioning:
   - install Chrome and keep `channel: "chrome"`, or
   - switch to Playwright bundled Chromium in a reviewed config change.
2. Whether CI E2E starts a backend API service or points at a controlled local
   test API.
3. Whether frontend production build output should be reused from a separate CI
   build step or kept inside Playwright `webServer.command`.
4. Artifact upload:
   - report type
   - failure-only trace/screenshots
   - retention days
   - privacy review gates
5. Runtime budget and trigger policy:
   - every pull request
   - main branch only
   - manual `workflow_dispatch`
   - release-candidate only
6. Flake policy:
   - rerun count, if any
   - quarantine rules
   - evidence required before disabling a test

## Assessment Decision

Decision: CI E2E remains deferred.

Reason:

The current config is good enough for local opt-in verification and
`.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E`. As of Slice 7, manual
`workflow_dispatch` CI E2E exists as advisory dry-run only; PR/push/default CI
E2E remains deferred.
