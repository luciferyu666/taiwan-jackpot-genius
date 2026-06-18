# Frontend Smoke Test Harness Assessment

Status: Goal-003 Slice 9 coverage update
Date: 2026-06-19
Timezone: Asia/Taipei

## Summary

`apps/web` has no configured frontend unit, smoke, or E2E test runner yet.
Goal-003 Slice 4 added one lightweight browser-level smoke harness for
read-only route regression. Goal-003 Slice 5 extends the same Playwright setup
with draw-history control, invalid-query fallback, mobile-control usability,
and trend-label coverage. Goal-003 Slice 6 extends trend visualization
coverage, Slice 7 extends the suite to the dedicated `/history` explorer route,
Slice 8 extends it to the dedicated `/trends` trend/statistics explorer route,
and Slice 9 extends it to public route metadata, sitemap, robots, and basic
accessibility readiness checks.

The harness remains an explicit command in this slice. It is not added to
`.\scripts\codex-check.ps1` until browser provisioning and CI behavior are
stable and documented.

## Existing Test Framework Scan

| Framework | Current repository state | Decision |
| --- | --- | --- |
| Playwright | Not installed as a workspace dependency. `package-lock.json` mentions `@playwright/test` only as an optional Next.js peer reference. `npm ls @playwright/test --all` reports empty. | Add minimal web-only devDependency and route smoke tests. |
| Cypress | No configured dependency, script, or test directory found. | Do not add. |
| Vitest | No configured dependency, script, or test directory found. | Do not add in this slice. |
| Jest | No configured dependency, script, or test directory found. | Do not add. |
| Testing Library | No configured dependency, script, or test directory found. | Defer until component/unit tests are explicitly planned. |

Scan command:

```powershell
rg -n "playwright|cypress|vitest|jest|testing-library|test:e2e|e2e" package.json package-lock.json apps/web docs/frontend docs/verification docs/goals .agents/memory/tasks
npm ls @playwright/test --all
```

## Current Package Scripts

Root workspace scripts:

```json
{
  "lint:frontend": "node scripts/frontend-lint.mjs",
  "typecheck": "npm run typecheck --workspaces --if-present",
  "typecheck:shared": "npm run typecheck -w @taiwan-jackpot-genius/shared"
}
```

Web workspace scripts before Slice 4:

```json
{
  "dev": "node scripts/dev.mjs",
  "build": "next build",
  "start": "next start --hostname 127.0.0.1 --port 13000",
  "lint": "eslint .",
  "typecheck": "tsc -p tsconfig.json --noEmit"
}
```

Slice 4 may add:

```json
{
  "test:e2e": "playwright test"
}
```

Root may add:

```json
{
  "test:e2e:web": "npm run test:e2e -w @taiwan-jackpot-genius/web"
}
```

## Server Runtime Decision

Use `next build` followed by `next start` from Playwright `webServer` instead
of `next dev`.

Rationale:

- Slice 1 through Slice 3 final browser evidence used a production build with
  `next start` on a free port because an existing `next dev` server at
  `127.0.0.1:13000` can serve stale bundles.
- The smoke tests should validate the build output that users would receive,
  not a hot-reload development state.
- The current read-only routes already tolerate API failure through deterministic
  fallback / empty / error states, so the E2E command should not require the
  backend API to be running.

Proposed local test server:

```text
http://127.0.0.1:13001
```

The test config should set:

```text
NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:18080
```

If the API is available, the tests verify API-backed states. If the API is not
available, they verify safe read-only fallback states. The same tests must not
call production URLs or owner-scoped APIs.

## Browser Runtime Decision

Use Playwright with the local Chrome channel when available.

Rationale:

- This Windows host already supports local Chrome / CDP verification.
- Avoid downloading browser binaries in this slice.
- Keep CI/browser provisioning out of scope until Goal-004 or a dedicated
  quality-gate hardening task.

Residual risk:

- `npm run test:e2e -w @taiwan-jackpot-genius/web` depends on a Chrome channel
  being available locally. CI adoption should either provision browsers
  intentionally or switch to a documented Playwright browser install step.

## Browser CDP Position

Browser CDP verification remains useful for ad hoc screenshots or visual
inspection, but Slice 4 replaces the required manual route-regression assertions
with Playwright smoke tests:

- homepage route assertions;
- game detail route assertions;
- unknown route safety assertions;
- desktop/mobile overflow checks;
- disclaimer, 18+, and responsible-gaming visibility;
- forbidden wording absence;
- basic heading, main landmark, and accessible link checks.

Manual CDP should only be rerun when visual layout evidence is needed beyond
the smoke test output.

## Slice 5 Coverage Extension

Slice 5 keeps the same Playwright harness and adds route smoke assertions for:

- draw-history controls on `/games/lotto649`, `/games/super-lotto638`, and
  `/games/daily-cash`;
- `drawLimit` link changes for `10`, `20`, and `50` row display options;
- `historyView` link changes for `detailed` and `compact` display modes;
- invalid `drawLimit` / `historyView` query params falling back to `20` and
  `detailed`;
- mobile usability for the draw-history controls with no horizontal overflow;
- historical-only trend labels: `歷史頻率統計`, `遺漏期數觀察`,
  `歷史高頻號`, `歷史低頻號`, and `最近 60 期`;
- required non-guarantee copy and forbidden wording absence.

The explicit command remains:

```powershell
npm run test:e2e -w @taiwan-jackpot-genius/web
```

Current Slice 5 local result:

```text
10 passed
```

## Slice 7 Coverage Extension

Slice 7 keeps the same Playwright harness and adds route smoke assertions for:

- `/history` rendering as a public read-only draw history explorer;
- default history state: `game=lotto649`, `limit=20`, `view=detailed`;
- game selector switching for 大樂透, 威力彩, and 今彩 539;
- limit selector support for `10`, `20`, and `50`;
- display mode switching between detailed and compact modes;
- invalid `game`, `limit`, and `view` query params falling back safely;
- optional `q` filtering that is visibly limited to currently loaded rows;
- empty/error/fallback states without fake rows;
- homepage navigation to `/history`;
- game detail navigation to `/history?game=<code>`;
- desktop and mobile no-horizontal-overflow coverage for `/history` and an
  invalid `/history` query;
- required disclaimer, 18+ reminder, responsible-gaming copy, forbidden wording
  absence, and stack-trace absence.

The explicit command remains:

```powershell
npm run test:e2e -w @taiwan-jackpot-genius/web
```

Current Slice 7 local result:

```text
15 passed
```

## Slice 8 Coverage Extension

Slice 8 keeps the same Playwright harness and adds route smoke assertions for:

- `/trends` rendering as a public read-only trend/statistics explorer;
- default trend state: `game=lotto649`, `limit=60`, `top=8`, `view=summary`;
- game selector switching for 大樂透, 威力彩, and 今彩 539;
- statistics window selector support for `30`, `60`, and `100`;
- top-count selector support for `Top 6`, `Top 8`, and `Top 10`;
- display mode switching between summary and detailed modes;
- invalid `game`, `limit`, `top`, and `view` query params falling back safely;
- frequency, gap, hot/cold, historical-only wording, disclaimer, 18+ reminder,
  responsible-gaming copy, forbidden wording absence, and stack-trace absence;
- homepage navigation to `/trends`;
- game detail navigation to `/trends?game=<code>`;
- history explorer navigation to `/trends?game=<code>`;
- desktop and mobile no-horizontal-overflow coverage for `/trends` and an
  invalid `/trends` query.

The explicit command remains:

```powershell
npm run test:e2e -w @taiwan-jackpot-genius/web
```

Current Slice 8 local result:

```text
19 passed
```

## Slice 9 Coverage Extension

Slice 9 keeps the same Playwright harness and adds route smoke assertions for:

- safe title and meta description on `/`, `/games/lotto649`,
  `/games/super-lotto638`, `/games/daily-cash`, `/history`, and `/trends`;
- at least one visible heading and a visible final `main` landmark on public
  read-only routes;
- accessible site navigation, brand link, and primary navigation links with
  stable names;
- required disclaimer, 18+ reminder, responsible-gaming copy, and forbidden
  wording absence across public routes;
- `/sitemap.xml` including only public read-only routes and excluding member,
  admin, API, result, check, and future owner-scoped paths;
- `/robots.txt` allowing public read-only routes while disallowing dashboard,
  API, admin, member, and recommendation paths;
- invalid history/trend query safety and unknown game route safety without
  stack traces or unsafe copy;
- desktop and mobile no-horizontal-overflow coverage for the public route set.

The explicit command remains:

```powershell
npm run test:e2e -w @taiwan-jackpot-genius/web
```

Current Slice 9 local result:

```text
22 passed
```

## Test Data / Mocking Strategy

Do not introduce production network dependencies, external services, or fake
draw data.

The first smoke suite should use the existing app behavior:

- known route codes render shared game configuration even if the API is
  unavailable;
- draw history and stats sections render `ready`, `partial`, `empty`, `error`,
  or `fallback` states rather than fake rows;
- unknown game codes render the safe global not-found page.

Playwright route mocking is not needed for this slice because server-side
Next.js fetches would not be consistently intercepted by browser route mocks,
and the app already has deterministic fallback behavior.

## CI And Quality Gate Decision

For Slice 4:

- Add `test:e2e` as an explicit web workspace command.
- Add `test:e2e:web` as an optional root convenience command.
- Do not add E2E to `codex-check`.
- Record E2E output in
  `docs/verification/goal-003-frontend-read-only-dashboard.md`.

For Slice 5:

- Keep E2E explicit-only.
- Do not add E2E to `codex-check` or GitHub Actions yet.
- Continue using the same production `next build && next start` Playwright
  `webServer` path.

For Slice 7:

- Keep E2E explicit-only.
- Do not add E2E to `codex-check` or GitHub Actions yet.
- Continue using the same production `next build && next start` Playwright
  `webServer` path.
- Treat `/history` as part of the public read-only route regression set.

For Slice 8:

- Keep E2E explicit-only.
- Do not add E2E to `codex-check` or GitHub Actions yet.
- Continue using the same production `next build && next start` Playwright
  `webServer` path.
- Treat `/trends` as part of the public read-only route regression set.

For Slice 9:

- Keep E2E explicit-only.
- Do not add E2E to `codex-check` or GitHub Actions yet.
- Continue using the same production `next build && next start` Playwright
  `webServer` path.
- Treat metadata, sitemap, robots, and basic accessibility smoke as public
  readiness checks, not as full SEO certification or full WCAG audit evidence.

Future Goal-004 / WBS-14 work should decide:

- whether E2E runs in GitHub Actions;
- whether browsers are installed through Playwright or an existing system
  browser;
- whether smoke tests should run against mocked backend responses or a seeded
  local API;
- whether component/unit tests should be added separately.

## Scope Confirmation

This assessment does not authorize:

- member UI,
- result UI,
- notifications,
- ML Ranker UI,
- admin UI,
- backend route changes,
- migrations,
- production deployment,
- external services,
- unattended automation,
- multiple test frameworks.
