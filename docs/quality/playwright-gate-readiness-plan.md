# Playwright Gate Readiness Plan

Status: Active
Last updated: 2026-06-19
Related goal: `docs/goals/goal-004-quality-gate-expansion.md`

## Current Playwright Scope

The current frontend Playwright suite is a route smoke and read-only regression
gate for:

- Homepage read-only dashboard.
- Supported game detail routes.
- Dedicated `/history` draw-history explorer.
- Dedicated `/trends` statistics explorer.
- Unknown game route safety.
- Query fallback behavior.
- Public metadata checks.
- Sitemap and robots route scope.
- Accessibility smoke checks for title, headings, visible `main`, primary
  navigation, and no horizontal overflow.
- Product compliance copy and forbidden wording absence.

Current command:

```powershell
npm run test:e2e -w @taiwan-jackpot-genius/web
```

Goal-004 Slice 1 adds:

```powershell
.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E
```

The default command remains:

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

## Gate Policy

| Stage | Decision | Reason |
| --- | --- | --- |
| Local explicit command | Keep | Already useful for frontend slices and browser-level regression. |
| Local `codex-check -IncludeE2E` | Add now | Gives Codex a single opt-in blocking command without slowing every default check. |
| Default local `codex-check` | Defer | The suite depends on browser availability and adds runtime. Default gate should remain fast and stable until E2E has more stability evidence. |
| GitHub Actions CI | Defer | Current CI does not install Playwright browsers or collect E2E artifacts. |

## CI Readiness Requirements

Before adding Playwright to `.github/workflows/ci.yml`, complete these items:

1. Add an explicit browser provisioning step, such as a pinned Chromium install
   command or a reviewed Playwright Docker image.
2. Decide whether the project uses Playwright's bundled Chromium or local
   Chrome channel in CI.
3. Upload Playwright reports, screenshots, traces, or test-results artifacts on
   failure.
4. Define a runtime budget and decide whether E2E runs on every PR or only on
   frontend-related path changes.
5. Record at least several consecutive local and CI passes after provisioning.
6. Document a flake triage rule before enabling a blocking CI gate.

Official references:

- [Playwright Continuous Integration](https://playwright.dev/docs/ci)
- [Playwright Setting up CI](https://playwright.dev/docs/ci-intro)
- [Playwright Best Practices](https://playwright.dev/docs/best-practices)
- [Playwright Docker](https://playwright.dev/docs/docker)

## Local Readiness Requirements

The opt-in local gate is ready when:

- `apps/web/package.json` exists.
- The workspace command `npm run test:e2e -w @taiwan-jackpot-genius/web`
  exists.
- Browser dependencies are already available on the local machine.
- The command fails the script on E2E failure.
- The command does not auto-install browsers or mutate dependencies.

## Flake Policy

If E2E fails:

1. Treat the first failure as blocking for the current opt-in command.
2. Re-run only after recording the failure class.
3. If the second run passes without a code change, record the test as suspect
   and do not promote the suite to default gate until the cause is fixed.
4. Do not skip or loosen assertions without documenting the product risk.

## Promotion Path

Recommended future slices:

1. Goal-004 Slice 3: CI Playwright provisioning dry run.
2. Goal-004 Slice 4: Playwright artifact retention and failure report policy.
3. Goal-004 Slice 5: frontend unit/component test evaluation.
4. Goal-004 Slice 6: decide whether E2E becomes default local, CI, or release
   gate only.

## Current Decision

Adopt Playwright as a local opt-in blocking gate only. Keep CI and default
`codex-check` unchanged until browser provisioning, artifact capture, and flake
evidence are in place.
