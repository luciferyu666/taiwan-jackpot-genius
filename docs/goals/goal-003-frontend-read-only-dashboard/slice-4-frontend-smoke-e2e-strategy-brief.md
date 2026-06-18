# Goal-003 Slice 4 Strategy Brief: Frontend Smoke / E2E Route Regression

Status: Planned for implementation
Date: 2026-06-18
Timezone: Asia/Taipei

## Mission

Create a lightweight, repeatable frontend smoke / E2E test harness for the
Goal-003 public read-only dashboard and game detail routes.

This is a frontend regression/testing slice. It converts the current manual
Browser CDP expectations into repo-local tests for the public read-only
homepage, game detail routes, unknown-route safety, desktop/mobile overflow,
basic accessibility structure, and responsible-gaming copy. It does not add
new product UI features.

## Non-goals

- Do not add member login UI, member dashboard, recommendation saving UI, or
  recommendation result UI.
- Do not consume owner-scoped APIs:
  - `POST /api/recommendations/{id}/check`
  - `GET /api/recommendations/{id}/result`
- Do not add notifications, ML Ranker UI, admin UI, batch checking UI, remote
  official download UI, scheduled import UI, draw-history search UI, or richer
  trend/statistics pages.
- Do not modify backend behavior, add backend routes, add migrations, write
  production DB data, enable Codex automation, execute external product tools,
  add production deployment configuration, or start production deployment.
- Do not introduce copy that implies prediction certainty, guaranteed outcomes,
  system cracking, profit certainty, or compensating-loss effects.

## Allowed Files

- `docs/goals/goal-003-frontend-read-only-dashboard/slice-4-frontend-smoke-e2e-strategy-brief.md`
- `docs/frontend/frontend-smoke-test-harness-assessment.md`
- `apps/web/package.json`
- `apps/web/playwright.config.ts`, if Playwright is selected.
- `apps/web/e2e/**/*.spec.ts`, if Playwright is selected.
- `.gitignore`, only for Playwright local output exclusions.
- `package.json`, only for a root-level convenience E2E script.
- `package-lock.json`, only if a test dependency is intentionally added.
- `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- `docs/frontend/frontend-app-shell-assessment.md`
- `docs/verification/goal-003-frontend-read-only-dashboard.md`
- `docs/goals/goal-003-frontend-read-only-dashboard.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `docs/roadmap/tjg-engineering-development-blueprint.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-2-goal-003-read-only-dashboard.md`

## Forbidden Files

- `apps/api/**`
- `apps/api/alembic/**`
- backend route, service, persistence, auth, recommendation, result-checking,
  import, notification, scheduler, or ML runtime files
- production deployment configuration
- external tool, skill, connector, automation, or loop-runner configuration
- member dashboard, result UI, notification UI, admin UI, or ML Ranker UI files

## Test Harness Policy

- Use the existing frontend workspace under `apps/web`.
- Add at most one frontend E2E/smoke framework.
- Prefer minimal Playwright only if the current repo has no configured
  frontend E2E framework and Playwright can run locally without product network
  dependencies.
- Keep E2E as an explicit command for this slice. Do not make
  `.\scripts\codex-check.ps1` depend on E2E until browser provisioning and CI
  implications are documented and stable.
- Tests may run against the production Next.js server started from the web
  workspace after `next build`.
- Tests must not require the backend to be running. They may accept deterministic
  read-only fallback states already implemented by the dashboard and game detail
  adapters.
- Do not call external services, production URLs, owner-scoped APIs, or mutation
  endpoints.

## Browser Coverage Policy

Smoke coverage must include:

- homepage route `/`;
- game detail routes `/games/lotto649`, `/games/super-lotto638`, and
  `/games/daily-cash`;
- unknown route `/games/not-a-game`;
- desktop viewport no-horizontal-overflow checks;
- mobile viewport no-horizontal-overflow checks;
- visible core responsible-gaming and non-guarantee copy on mobile.

Manual Browser CDP may remain useful for visual inspection, but Slice 4 should
make the core route regression assertions repeatable through the repo test
command.

## Accessibility / Responsible-gaming Assertion Policy

Smoke tests should assert:

- a top-level heading exists;
- a `main` landmark exists;
- read-only game detail links have accessible names;
- homepage product title / positioning is visible;
- non-guarantee disclaimer is visible;
- 18+ reminder is visible;
- responsible-gaming / budget reminder is visible;
- unknown route does not expose stack traces or raw framework errors;
- forbidden wording is absent, except `不保證中獎` or equivalent explicit
  non-guarantee phrasing.

This slice does not claim full WCAG certification.

## Validation Commands

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

If the E2E script name differs, record the actual command in verification
evidence.

## Stop Conditions

- Stop if adding a test harness requires multiple new frameworks or a large test
  stack.
- Stop if the selected harness requires production network access, external
  services, or owner-scoped/member APIs.
- Stop if browser availability blocks reliable local execution; document the
  blocker rather than adding an unstable gate.
- Stop if tests require backend route changes, API shape changes, migrations,
  fake data, or new product UI.
- Stop if copy would imply prediction certainty or improved winning outcomes.
- Stop if full `codex-check` cannot run; record why and do not claim full
  verification.

## Human Approval Gates

- Adding more than one test framework.
- Downloading browser binaries or adding CI browser provisioning.
- Making E2E mandatory in `codex-check`.
- Changing public API response shapes.
- Starting member UI, result UI, admin UI, recommendation-saving UI, or
  notification UI.
- Enabling automation, external tools, deployment, or production writes.
- Editing legal, privacy, or responsible-gaming policy beyond preserving
  existing approved concepts.

## Rollback Notes

- Revert the E2E harness files, web test script, and any test dependency changes
  to return to the Slice 3 manually verified frontend state.
- Documentation and verification changes should remain reviewable separately
  from package/test runner changes.
- No backend or migration rollback is expected because this slice must not touch
  backend runtime behavior.

## Verification Evidence Plan

Record in `docs/verification/goal-003-frontend-read-only-dashboard.md`:

- selected test harness and rationale;
- smoke test files and route coverage;
- desktop/mobile overflow assertion coverage;
- disclaimer, 18+, responsible-gaming, and forbidden-wording assertions;
- accessibility smoke assertions;
- explicit E2E command result;
- whether E2E remains outside `codex-check`;
- frontend lint, typecheck, build, shared typecheck, and full codex-check
  results;
- Rubric Judge verdict using `docs/agent/rubrics/frontend-ui-rubric.md`;
- residual risks;
- confirmation that member UI, result UI, notifications, ML Ranker, backend
  route changes, migrations, automation, production deployment, and external
  product tools remained out of scope.
