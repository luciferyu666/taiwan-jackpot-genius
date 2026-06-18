# Task Memory: Phase 2 Goal-003 Read-only Dashboard

狀態：Active
最後更新：2026-06-18

## Scope

This memory covers Goal-003 Slice 1 through Slice 3: the public read-only
dashboard app shell, API consumption plan, homepage data integration, game
detail route, UI state coverage, and browser verification for the existing
`apps/web` Next.js frontend.

## What Worked

| id | memory | evidence |
| --- | --- | --- |
| `goal-003-shell-001` | Keep Slice 1 as an app-shell and API-boundary slice. Use the existing homepage and public Games/Stats APIs rather than creating member, admin, recommendation, or result-checking UI. | `apps/web/app/page.tsx`, `docs/frontend/read-only-dashboard-api-consumption-plan.md` |
| `goal-003-shell-002` | Use a dedicated read-only API helper wrapper so the public dashboard has a narrow import surface for `GET /api/games`, `GET /api/games/{code}/stats`, and future `GET /api/games/{code}/draws`. | `apps/web/src/lib/read-only-api.ts` |
| `goal-003-shell-003` | Product UI should say `資料服務`, `資料範圍`, and `讀取型儀表板`; endpoint names and owner-boundary terms belong in docs, not the public dashboard. | `apps/web/app/page.tsx`, `docs/verification/goal-003-frontend-read-only-dashboard.md` |
| `goal-003-shell-004` | For final browser evidence, `next start` on a separate free port can verify the production build without touching an already-running Next dev server. | `docs/verification/goal-003-frontend-read-only-dashboard.md` |
| `goal-003-data-001` | Keep API response mapping in `apps/web/src/lib/dashboard-data.ts`; page components should render view models and state panels rather than catch API errors directly. | `apps/web/src/lib/dashboard-data.ts`, `apps/web/app/page.tsx` |
| `goal-003-data-002` | Latest draw summaries can safely use `GET /api/games/{code}/draws?limit=1`; if numbers are unavailable, show only confirmed period/date from stats or an explicit state message. | `apps/web/src/lib/dashboard-data.ts`, `docs/frontend/read-only-dashboard-api-consumption-plan.md` |
| `goal-003-data-003` | State vocabulary for public homepage sections is `ready`, `partial`, `empty`, `error`, and `fallback`; do not display fake numbers to fill any state. | `apps/web/src/lib/dashboard-data.ts`, `docs/verification/goal-003-frontend-read-only-dashboard.md` |
| `goal-003-detail-001` | Keep game detail route data mapping in `apps/web/src/lib/game-detail-data.ts`; route components should render view models and not call public APIs directly. | `apps/web/src/lib/game-detail-data.ts`, `apps/web/app/games/[code]/page.tsx` |
| `goal-003-detail-002` | Known route codes can fall back to shared game config for rule summary only; never synthesize draw rows, number ranks, frequency bars, or trend data. | `apps/web/src/lib/game-detail-data.ts`, `docs/frontend/read-only-dashboard-api-consumption-plan.md` |
| `goal-003-detail-003` | Verify `/`, `/games/lotto649`, `/games/super-lotto638`, `/games/daily-cash`, and an unknown route on both desktop/mobile where applicable before claiming the route slice complete. | `docs/verification/goal-003-frontend-read-only-dashboard.md` |

## Known Pitfalls

| id | pitfall | mitigation |
| --- | --- | --- |
| `goal-003-pitfall-001` | A pre-existing `next dev` server at `127.0.0.1:13000` can serve stale CSS while blocking a second dev server for the same project. | Do not use stale dev evidence. Verify the production build with `next start` on a free port, or intentionally restart the dev server only when the user approves. |
| `goal-003-pitfall-002` | `chrome --screenshot --window-size=390,...` can crop a page without guaranteeing a true 390px layout viewport. | Use Chrome DevTools Protocol `Emulation.setDeviceMetricsOverride` and record `documentElement.scrollWidth` / `body.scrollWidth` against `window.innerWidth`. |
| `goal-003-pitfall-003` | Four small nav buttons in one mobile row are fragile even when `scrollWidth` remains acceptable. | At `max-width: 520px`, render public nav as a two-column grid and keep link text short. |
| `goal-003-pitfall-004` | The local Windows Chrome environment may render screenshots dark/high-contrast even when repo CSS is light-oriented. | Treat screenshots as visual evidence, but rely on DOM metrics, text content, and source CSS checks for final layout evidence. |
| `goal-003-pitfall-005` | Stopping the parent `cmd.exe` process for `next start` may leave the Next child process listening on the chosen port. | After browser verification, check the port with `Get-NetTCPConnection` and stop the child `OwningProcess` if needed. |
| `goal-003-pitfall-006` | Chrome CDP verification can pass but still exit nonzero if Windows locks the temporary Chrome profile during cleanup. | Treat page assertions separately from cleanup, then rerun or catch cleanup warnings so verification command exits accurately. |

## Task Exit State

- Goal-003 full goal is not complete; Slice 1, Slice 2, and Slice 3 are complete.
- `/` is a public read-only dashboard app shell.
- `/games/lotto649`, `/games/super-lotto638`, and `/games/daily-cash` are public read-only game detail routes.
- `/games/not-a-game` renders safe global not-found.
- Public shell no longer promotes member, admin, recommendation, or mutation paths.
- Homepage consumes existing public Games/Stats/latest Draws APIs and preserves fallback behavior when the data service is unavailable.
- Read-only client helper exists without bearer-token, owner-scoped, admin, scheduler, or mutation endpoints.
- Dashboard data adapter exists and shields UI components from raw API/network exceptions.
- Game detail data adapter exists and shields route components from raw API/network exceptions.
- Route loading plus ready/partial/empty/error/fallback states exist for homepage dashboard sections.
- Route loading plus ready/partial/empty/error/fallback states exist for game detail sections.
- Desktop and mobile CDP verification passed with no horizontal overflow.
- Frontend unit and E2E tests remain unimplemented.

## Next Useful Task Memories

- `phase-2-frontend-history-page.md` after a draw-history query/search page is implemented.
- `phase-2-frontend-analytics-page.md` after a trend analytics page is implemented.
- `phase-2-frontend-quality-gates.md` after frontend tests or E2E checks are introduced.
