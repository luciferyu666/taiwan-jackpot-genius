# Task Memory: Phase 2 Homepage Games Stats

狀態：Active
最後更新：2026-06-18

## Scope

This memory covers the first API-backed homepage visualization slice for WBS-06.01 / WBS-06.03.

## What Worked

| id | memory | evidence |
| --- | --- | --- |
| `homepage-stats-001` | The homepage can stay a server component and load a fresh snapshot with `cache: "no-store"` from `GET /api/games` and `GET /api/games/{code}/stats?limit=30&top=6`. This keeps the first slice simple without adding query-cache dependencies. | `apps/web/app/page.tsx` |
| `homepage-stats-002` | Use shared TypeScript response types for API data, but import `packages/shared/config/lottery-games.json` directly for fallback game metadata. Importing the runtime `LOTTERY_GAMES` value from the shared package can trip Next/Turbopack package resolution in the current workspace. | `apps/web/app/page.tsx`, `packages/shared/src/index.ts` |
| `homepage-stats-003` | Browser verification can use system Chrome through Chrome DevTools Protocol without adding Playwright as a project dependency. Capture desktop/mobile DOM assertions, scroll width, console messages, and screenshots under `logs/`. | `docs/verification/2026-06-17-homepage-games-stats.md` |
| `homepage-stats-004` | Product-facing homepage copy should describe historical-data state and non-guarantee boundaries, not WBS numbers or endpoint mechanics. Keep endpoint details in docs and verification evidence. | `apps/web/app/page.tsx`, `docs/10-wbs.md` |
| `homepage-stats-005` | Goal-003 Slice 1 confirms the public homepage should remain read-only and avoid promoting member, admin, recommendation, result-checking, or mutation flows from the app shell. | `apps/web/app/page.tsx`, `docs/verification/goal-003-frontend-read-only-dashboard.md` |
| `homepage-stats-006` | Goal-003 Slice 2 confirms homepage data mapping should live in `apps/web/src/lib/dashboard-data.ts`, with UI rendering ready/partial/empty/error/fallback view models instead of raw API shapes. | `apps/web/src/lib/dashboard-data.ts`, `apps/web/app/page.tsx` |

## Known Pitfalls

| id | pitfall | mitigation |
| --- | --- | --- |
| `homepage-stats-pitfall-001` | `npm run build -w @taiwan-jackpot-genius/web` failed when the homepage imported the shared package runtime `LOTTERY_GAMES` constant because the emitted shared package expected `./lottery-games.js`. | Use typed API response imports from shared, but import the JSON config directly for fallback metadata until shared package build/export behavior is revisited. |
| `homepage-stats-pitfall-002` | Playwright is not currently installed as a repo dependency, and the default Playwright browser cache may be missing on this Windows host. | Use system Chrome CDP for local layout verification, or add a deliberate WBS-14 task before introducing frontend E2E dependencies. |
| `homepage-stats-pitfall-003` | Homepage links to dedicated game, history, analytics, and recommendation pages may still hit future or not-found routes. | Treat dedicated game detail, draw-history, trend-analysis, and recommendation UI routes as separate WBS-06 follow-up slices. |
| `homepage-stats-pitfall-004` | `next dev` may serve stale bundles if an old dev server is already running and blocks a fresh server for the same app. | For final local evidence, verify the latest production build with `next start` on a free port, or explicitly restart the existing dev server with approval. |

## Task Exit State

- `/` renders an API-backed snapshot for 大樂透、威力彩、今彩 539.
- Homepage shows API status, game rules, latest draw state, hot numbers, cold numbers, frequency bars, and secondary pool hot numbers when present.
- API unavailable state falls back to shared game config and does not render stale statistics.
- Goal-003 Slice 1 repositions `/` as the public read-only dashboard app shell and adds a read-only API helper boundary.
- Goal-003 Slice 2 adds homepage public data integration for Games, Stats, and latest Draws with explicit UI states.
- Desktop and mobile Chrome CDP checks passed with no horizontal overflow or console warnings.
- Frontend unit tests and E2E tests are still not implemented.

## Next Useful Task Memories

- `phase-2-frontend-game-page.md` after a dedicated game detail page is implemented.
- `phase-2-frontend-history-page.md` after a draw-history query page is implemented.
- `phase-2-frontend-analytics-page.md` after a trend analytics page is implemented.
