# Frontend App Shell Assessment

Status: Goal-003 Slice 5 assessment; homepage, game detail, draw-history controls, trend copy refinement, and smoke E2E implemented
Date: 2026-06-18

## Summary

`apps/web` already exists and is ready for a bounded Goal-003 read-only app
shell slice. The correct action is to extend the existing Next.js App Router
workspace minimally, not create a new frontend framework or re-scaffold the app.

## Workspace Findings

| Area | Current state | Slice 1 decision |
| --- | --- | --- |
| Frontend location | `apps/web` | Use existing workspace. |
| Framework | Next.js `16.2.9` with React `19.2.7` | Keep Next.js. |
| Router | App Router under `apps/web/app` | Continue with App Router. |
| Language | TypeScript | Keep strict TypeScript. |
| Styling | Tailwind CSS 4 plus project CSS in `app/globals.css` | Extend existing tokens/styles only when needed. |
| Shared package | `@taiwan-jackpot-genius/shared` via npm workspace/file dependency | Use shared response types for read-only API contracts. |
| API base URL | `NEXT_PUBLIC_API_BASE_URL`, default `http://127.0.0.1:18080` | Keep existing env behavior. |
| API client | `apps/web/src/lib/api-client.ts` has generic GET/POST helpers | Add read-only helpers separately if needed; do not remove existing member helpers in this slice. |
| Root scripts | `npm run lint:frontend`, `npm run typecheck`, `npm run typecheck:shared` | Use existing scripts. |
| Web scripts | `dev`, `build`, `start`, `lint`, `typecheck`, `test:e2e` | Use existing scripts plus explicit Playwright smoke command. |
| Existing page | `/` already loads Games/Stats API data and fallback game config | Refine public shell for read-only dashboard positioning. |
| Existing member route | `/dashboard/recommendations` exists from prior MVP member slice | Do not modify or expand; remove public shell promotion if needed. |

## Existing Frontend Structure

```text
apps/web/
  app/
    components/site-header.tsx
    dashboard/recommendations/
    member/recommendations/ redirect target configured in next.config.ts
    error.tsx
    globals.css
    layout.tsx
    loading.tsx
    not-found.tsx
    page.tsx
  src/lib/
    api-client.ts
    env.ts
```

## Current App Router Behavior

- `app/layout.tsx` defines global metadata and `zh-Hant-TW` document language.
- `app/page.tsx` is a server component with `dynamic = "force-dynamic"`.
- The homepage currently consumes:
  - `GET /api/games`
  - `GET /api/games/{code}/stats?limit=30&top=6`
- If the API is unavailable, the homepage falls back to
  `packages/shared/config/lottery-games.json` and avoids stale statistics.

## Design System Fit

The current visual language is a trustworthy data product:

- restrained green/blue/amber palette,
- number-ball visual elements,
- card-like panels with small radius,
- visible non-guarantee and responsible-gaming copy,
- API unavailable state.

Slice 1 should improve the shell around read-only dashboard use:

- keep supported games visible,
- make read-only state explicit,
- remove public-shell emphasis on member/admin/mutating routes,
- add explicit placeholders for latest draws, statistics, hot/cold numbers, and
  gap/missing count without fake data.

## API Client Assessment

The existing `api-client.ts` includes both GET and POST helpers because the
repo already has an earlier member recommendation page. Goal-003 Slice 1 must
not remove those helpers, because that would be an unrelated regression.

For the public read-only dashboard, a narrow read-only client wrapper can be
added to expose only:

- `getGames`
- `getGameStats`
- future `getGameDraws`

The wrapper must not expose:

- auth tokens,
- owner-scoped recommendation endpoints,
- result-checking endpoints,
- member APIs,
- admin APIs,
- mutation endpoints.

## Test Infrastructure

Goal-003 Slice 4 adds a minimal Playwright smoke / E2E harness for public
read-only route regression. Goal-003 Slice 5 extends that harness for
game-detail draw-history controls, invalid-query fallback, mobile control
usability, and historical-only trend labels.

Available verification:

- `npm run typecheck:shared`
- `npm run lint -w @taiwan-jackpot-genius/web`
- `npm run typecheck -w @taiwan-jackpot-genius/web`
- `npm run build -w @taiwan-jackpot-genius/web`
- `npm run test:e2e -w @taiwan-jackpot-genius/web`
- `.\scripts\codex-check.ps1 -SkipInstall`
- browser or DOM verification using the existing local frontend runtime.

The E2E command starts a production Next.js server from Playwright and uses the
local Chrome channel. It is explicit-only for this slice and is not part of
`codex-check` yet.

## Risks And Constraints

- Existing `/dashboard/recommendations` is member-oriented and remains outside
  Goal-003 Slice 1.
- Dedicated `/history`, `/analytics`, and similar read-only exploration routes
  are not implemented in this slice. `/games/{code}` is implemented as the
  first read-only game detail route.
- The public dashboard must not call `POST /api/recommendations/{id}/check` or
  `GET /api/recommendations/{id}/result`.
- Browser verification on this Windows host may need DOM/layout checks in
  addition to screenshots.

## Decision

Proceed with a minimal app-shell update in `apps/web`:

1. Keep Next.js App Router.
2. Keep existing API-backed homepage pattern.
3. Add documentation-backed read-only API plan.
4. Add or refine a read-only API helper if it reduces endpoint misuse.
5. Keep member, notification, ML, admin, import, automation, backend, and
   production deployment work out of scope.

## Slice 1 Result

Implemented in Goal-003 Slice 1:

- Public home page now presents itself as a read-only dashboard shell.
- Public shell navigation points only to read-only dashboard anchors.
- Member, admin, recommendation, and mutation flows are not promoted from the
  public shell.
- `apps/web/src/lib/read-only-api.ts` provides the narrow read-only API helper
  boundary.
- Desktop and mobile browser verification evidence is recorded in
  `docs/verification/goal-003-frontend-read-only-dashboard.md`.

Still deferred:

- Dedicated draw-history query page.
- Dedicated trend/statistics page.
- Frontend unit tests.
- Frontend E2E tests.

## Slice 2 Result

Implemented in Goal-003 Slice 2:

- `apps/web/src/lib/dashboard-data.ts` maps public API responses to UI-facing
  dashboard view models.
- The public homepage now consumes:
  - `GET /api/games`
  - `GET /api/games/{code}/stats?limit=30&top=6`
  - `GET /api/games/{code}/draws?limit=1`
- Route loading copy is aligned with the read-only dashboard.
- Homepage sections render overview stats, latest draw summaries, per-game
  cards, hot/cold numbers, frequency bars, missing periods, and state panels.
- State coverage includes ready, partial, empty, error, and fallback states.
- Desktop and mobile browser verification evidence is recorded in
  `docs/verification/goal-003-frontend-read-only-dashboard.md`.

Still deferred:

- Dedicated draw-history query page.
- Dedicated trend/statistics page.
- Frontend unit tests.
- Frontend E2E tests.
- Charting dependency evaluation, if needed.

## Slice 3 Result

Implemented in Goal-003 Slice 3:

- Public read-only game detail route at `/games/[code]`.
- Supported routes:
  - `/games/lotto649`
  - `/games/super-lotto638`
  - `/games/daily-cash`
- Safe not-found behavior for unknown game codes.
- Game rule summary, latest draw summary, recent draw history table, and
  aggregate hot/cold/frequency/missing-period trend summary.
- Desktop and mobile browser verification evidence is recorded in
  `docs/verification/goal-003-frontend-read-only-dashboard.md`.

Still deferred:

- Dedicated draw-history query page.
- Dedicated trend/statistics page.
- Frontend unit tests.
- Charting dependency evaluation, if needed.

## Slice 4 Result

Implemented in Goal-003 Slice 4:

- Frontend smoke test harness assessment:
  `docs/frontend/frontend-smoke-test-harness-assessment.md`.
- Minimal Playwright configuration:
  `apps/web/playwright.config.ts`.
- Read-only route smoke coverage:
  `apps/web/e2e/read-only-dashboard.spec.ts`.
- Explicit scripts:
  - `npm run test:e2e -w @taiwan-jackpot-genius/web`
  - `npm run test:e2e:web`
- Smoke coverage for homepage, three game detail routes, unknown game route,
  desktop/mobile overflow, disclaimer, 18+ reminder, responsible-gaming copy,
  forbidden wording, top-level heading, `main` landmark, accessible game-detail
  links, visible state text, and stack-trace absence.

Still deferred:

- Frontend unit tests.
- CI/browser provisioning for E2E.
- Adding E2E to `codex-check`.
- Dedicated draw-history query/search page.
- Dedicated trend/statistics exploration page.
- Production accessibility review.

## Slice 5 Result

Implemented in Goal-003 Slice 5:

- Game detail draw-history count controls for 10 / 20 / 50 rows.
- Detailed and compact draw-history display modes.
- Safe invalid-query fallback for `drawLimit` and `historyView`.
- Historical-only trend labels and `最近 60 期` data-window copy.
- Playwright route smoke coverage extended to 10 tests.

Still deferred:

- Dedicated draw-history query/search page.
- Dedicated trend/statistics exploration page.
- Frontend unit tests.
- CI/browser provisioning for E2E.
- Adding E2E to `codex-check`.
- Charting dependency evaluation, if needed.
