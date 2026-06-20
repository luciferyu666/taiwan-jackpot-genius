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
| GitHub Actions CI | Manual advisory only | Slice 7 adds `.github/workflows/playwright-e2e-manual.yml` with manual `workflow_dispatch`, Chrome provisioning, and failure-only artifacts. PR/push/default CI remain deferred. |

## CI Readiness Requirements

Before adding Playwright to default CI or PR/push triggers, complete these
items:

1. Run the manual Stage 1 workflow in GitHub Actions and record the run URL.
2. Confirm Chrome provisioning works for the current `channel: "chrome"`
   config.
3. Validate failure-only artifact upload and 14-day retention in real CI.
4. Define a runtime budget and decide whether E2E runs on every PR or only on
   frontend-related path changes.
5. Record at least several consecutive local and manual CI passes after
   provisioning.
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

1. Record first manual GitHub Actions run evidence for Slice 7.
2. Validate artifact upload behavior in real CI.
3. Decide whether Stage 2 PR advisory is justified.
4. Evaluate frontend unit/component tests.
5. Decide whether E2E becomes default local, PR CI, or release gate only.

## Current Decision

Adopt Playwright as a local opt-in blocking gate and a manual-only GitHub
Actions advisory dry-run. Keep default `codex-check`, PR CI, push CI, and branch
protection unchanged until browser provisioning, artifact capture, and flake
evidence are proven through manual runs.
