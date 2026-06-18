# Task Memory: Phase 2 Goal-003 Read-only Dashboard

狀態：Active
最後更新：2026-06-19

## Scope

This memory covers Goal-003 Slice 1 through Slice 9: the public read-only
dashboard app shell, API consumption plan, homepage data integration, game
detail route, draw-history display controls, trend copy refinement, UI state
coverage, lightweight trend visualization, dedicated draw-history explorer,
dedicated trend/statistics explorer, SEO / metadata / sitemap / accessibility
readiness, browser verification, and explicit Playwright route smoke regression
for the existing `apps/web` Next.js frontend.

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
| `goal-003-smoke-001` | Keep frontend route regression as an explicit Playwright smoke command before promoting it into `codex-check` or CI. | `apps/web/playwright.config.ts`, `apps/web/e2e/read-only-dashboard.spec.ts`, `docs/frontend/frontend-smoke-test-harness-assessment.md` |
| `goal-003-smoke-002` | Route smoke tests should assert product/compliance boundaries directly: non-guarantee disclaimer, 18+, responsible-gaming copy, forbidden wording absence, safe unknown route, and stack-trace absence. | `apps/web/e2e/read-only-dashboard.spec.ts`, `docs/verification/goal-003-frontend-read-only-dashboard.md` |
| `goal-003-smoke-003` | For App Router streamed pages, wait for final route headings and use `locator("main").last()` rather than strict `locator("main")`, because route loading can briefly coexist with final content. | `apps/web/e2e/read-only-dashboard.spec.ts` |
| `goal-003-controls-001` | For game detail draw-history controls, validate URL query state with a small whitelist and safe defaults. `drawLimit` may call the public draws endpoint as `limit`; `historyView` must remain frontend presentation state only. | `apps/web/src/lib/game-detail-data.ts`, `apps/web/app/games/[code]/page.tsx` |
| `goal-003-controls-002` | Keep display controls as Server Component links when possible. This preserves read-only behavior, shareable URLs, and avoids adding client-side fetch state for simple route display changes. | `apps/web/app/games/[code]/page.tsx` |
| `goal-003-trend-001` | Trend copy should say historical frequency / historical low frequency / missing-period observation, and should show the data window such as `最近 60 期`; do not present stats as future direction. | `apps/web/app/games/[code]/page.tsx`, `docs/frontend/read-only-dashboard-api-consumption-plan.md` |
| `goal-003-trend-002` | Lightweight trend visualization can stay dependency-free by using server-compatible HTML/CSS components: summary cards, accessible data-window labels, ranked number badges, frequency rows with hit count/rate labels, and missing-period observation lists. | `apps/web/src/components/game-detail`, `apps/web/app/games/[code]/page.tsx`, `apps/web/app/globals.css` |
| `goal-003-trend-003` | For aggregate stats on the game detail page, keep the adapter response shape stable; existing `GameTrendViewModel` already carries the window label, rank groups, frequency rows, and missing-period rows needed for lightweight visualization. | `apps/web/src/lib/game-detail-data.ts`, `apps/web/src/components/game-detail` |
| `goal-003-history-001` | The dedicated `/history` explorer should keep URL state server-rendered and allowlisted. Use `game=lotto649|super-lotto638|daily-cash`, `limit=10|20|50`, `view=compact|detailed`, and sanitized `q` only as a loaded-row filter. | `apps/web/src/lib/draw-history-data.ts`, `apps/web/app/history/page.tsx` |
| `goal-003-history-002` | Do not turn `q` into a backend search until a later API contract slice exists. Slice 7 sends only `limit` to `GET /api/games/{code}/draws?limit=...`; `game` selects the route code after allowlist fallback, and `view` / `q` remain frontend presentation/filter state. | `docs/frontend/read-only-dashboard-api-consumption-plan.md`, `apps/web/src/lib/draw-history-data.ts` |
| `goal-003-history-003` | History explorer regression needs navigation coverage from both homepage and game detail routes, plus invalid `/history` query and mobile no-overflow coverage. | `apps/web/e2e/read-only-dashboard.spec.ts` |
| `goal-003-trends-004` | The dedicated `/trends` explorer should keep URL state server-rendered and allowlisted. Use `game=lotto649|super-lotto638|daily-cash`, `limit=30|60|100`, `top=6|8|10`, and `view=summary|detailed`; invalid values must fall back before the API call. | `apps/web/src/lib/trend-explorer-data.ts`, `apps/web/app/trends/page.tsx` |
| `goal-003-trends-005` | Slice 8 sends only `limit` and `top` to `GET /api/games/{code}/stats?limit=...&top=...`; `game` selects the route code after allowlist fallback and `view` remains frontend presentation state only. | `docs/frontend/read-only-dashboard-api-consumption-plan.md`, `apps/web/src/lib/trend-explorer-data.ts` |
| `goal-003-trends-006` | Trend explorer regression needs navigation coverage from homepage, game detail, and history routes, plus invalid `/trends` query and mobile no-overflow coverage. | `apps/web/e2e/read-only-dashboard.spec.ts` |
| `goal-003-seo-a11y-001` | Slice 9 metadata should stay safe and product-boundary aware: historical data, statistics, rational participation, and non-guarantee positioning only. Do not use prediction, guarantee, ticket-sale, agency, investment-return, or official-affiliation language in metadata. | `apps/web/app/layout.tsx`, `apps/web/app/page.tsx`, `apps/web/app/games/[code]/page.tsx`, `apps/web/app/history/page.tsx`, `apps/web/app/trends/page.tsx` |
| `goal-003-seo-a11y-002` | Sitemap should include only public read-only routes: `/`, `/games/lotto649`, `/games/super-lotto638`, `/games/daily-cash`, `/history`, and `/trends`. Keep member/admin/API/result/check/future owner-scoped routes out until separately approved. | `apps/web/app/sitemap.ts`, `apps/web/e2e/read-only-dashboard.spec.ts` |
| `goal-003-seo-a11y-003` | Robots should allow the public read-only route families and conservatively disallow dashboard, API, admin, member, and recommendation paths until production crawler policy is reviewed. | `apps/web/app/robots.ts`, `apps/web/e2e/read-only-dashboard.spec.ts` |
| `goal-003-seo-a11y-004` | Treat accessibility assertions in Slice 9 as smoke checks only: title/meta, heading, visible `main`, accessible primary navigation, compliance copy, and no horizontal overflow. Do not claim full WCAG audit from these tests. | `apps/web/e2e/read-only-dashboard.spec.ts`, `docs/verification/goal-003-frontend-read-only-dashboard.md` |

## Known Pitfalls

| id | pitfall | mitigation |
| --- | --- | --- |
| `goal-003-pitfall-001` | A pre-existing `next dev` server at `127.0.0.1:13000` can serve stale CSS while blocking a second dev server for the same project. | Do not use stale dev evidence. Verify the production build with `next start` on a free port, or intentionally restart the dev server only when the user approves. |
| `goal-003-pitfall-002` | `chrome --screenshot --window-size=390,...` can crop a page without guaranteeing a true 390px layout viewport. | Use Chrome DevTools Protocol `Emulation.setDeviceMetricsOverride` and record `documentElement.scrollWidth` / `body.scrollWidth` against `window.innerWidth`. |
| `goal-003-pitfall-003` | Four small nav buttons in one mobile row are fragile even when `scrollWidth` remains acceptable. | At `max-width: 520px`, render public nav as a two-column grid and keep link text short. |
| `goal-003-pitfall-004` | The local Windows Chrome environment may render screenshots dark/high-contrast even when repo CSS is light-oriented. | Treat screenshots as visual evidence, but rely on DOM metrics, text content, and source CSS checks for final layout evidence. |
| `goal-003-pitfall-005` | Stopping the parent `cmd.exe` process for `next start` may leave the Next child process listening on the chosen port. | After browser verification, check the port with `Get-NetTCPConnection` and stop the child `OwningProcess` if needed. |
| `goal-003-pitfall-006` | Chrome CDP verification can pass but still exit nonzero if Windows locks the temporary Chrome profile during cleanup. | Treat page assertions separately from cleanup, then rerun or catch cleanup warnings so verification command exits accurately. |
| `goal-003-pitfall-007` | Playwright `reuseExistingServer` can accidentally hit an old Next.js bundle on the same port and make smoke tests validate stale UI. | Keep `reuseExistingServer` opt-in through `E2E_REUSE_SERVER=1`; default local E2E should start its own production `next start` server. |
| `goal-003-pitfall-008` | Older Playwright versions can introduce high-severity npm advisories even as a dev dependency. | Pin a patched version, run `npm audit`, and use `npm dedupe` if Next optional peer resolution leaves a stale vulnerable Playwright copy. |
| `goal-003-pitfall-009` | Invalid `drawLimit` / `historyView` URL params can produce unsupported backend queries or confusing UI if they are not normalized before loading data. | Parse query values through whitelist helpers before calling `loadGameDetailData`; default to `20` and `detailed`. |
| `goal-003-pitfall-010` | Mobile Playwright clicks on route-control links can flake when a selector is broad and the page has re-rendered after navigation. | Prefer the exact href-bearing link locator, call `scrollIntoViewIfNeeded()`, then click; avoid asserting exact live trend numbers. |
| `goal-003-pitfall-011` | On `/history`, clicking display-mode links immediately after a prior query navigation can race with server-route re-rendering. | Wait for the visible `目前檢視：...` summary to reflect the previous query change before clicking the next control. |
| `goal-003-pitfall-012` | Adding `/trends` navigation introduced multiple links with similar text, so broad Playwright link selectors can become ambiguous. | Use exact accessible names or href selectors such as `a[href^="/trends?game="]` for route-link assertions. |
| `goal-003-pitfall-013` | On `/trends`, clicking detailed view immediately after a prior `top` or `limit` query navigation can race with App Router re-rendering. | Wait for the visible `目前檢視：... / Top ... / 摘要模式` summary before clicking the detailed-mode link. |
| `goal-003-pitfall-014` | Importing runtime values from the shared package index inside Next.js page metadata can fail during `next build` if the shared package points at generated `.js` files that are not emitted in-place. | For route metadata, prefer a small local display-name map or a stable frontend-side constant until the shared package runtime build boundary is finalized. |
| `goal-003-pitfall-015` | Root `metadata.title.template` may not produce the exact browser title expected by Playwright when page metadata defines a title object/string differently. | Assert the actual browser title and make page metadata titles explicit when route-level SEO smoke checks require exact values. |
| `goal-003-pitfall-016` | ARIA role queries can differ from DOM expectations; `header[aria-label="..."]` is not always found as a named `banner` role in Playwright. | Use stable scoped locators for the header and then assert nested navigation links by role/name inside the primary nav. |

## Task Exit State

- Goal-003 full goal is not complete; Slice 1, Slice 2, Slice 3, Slice 4, Slice 5, Slice 6, Slice 7, Slice 8, and Slice 9 are complete.
- `/` is a public read-only dashboard app shell.
- `/games/lotto649`, `/games/super-lotto638`, and `/games/daily-cash` are public read-only game detail routes.
- `/history` is a public read-only draw-history explorer route.
- `/trends` is a public read-only trend/statistics explorer route.
- Public route metadata exists for `/`, the three known game routes,
  `/history`, and `/trends`.
- `/sitemap.xml` lists only public read-only routes.
- `/robots.txt` allows public read-only routes and disallows non-public paths.
- `/games/not-a-game` renders safe global not-found.
- Public shell no longer promotes member, admin, recommendation, or mutation paths.
- Homepage consumes existing public Games/Stats/latest Draws APIs and preserves fallback behavior when the data service is unavailable.
- Read-only client helper exists without bearer-token, owner-scoped, admin, scheduler, or mutation endpoints.
- Dashboard data adapter exists and shields UI components from raw API/network exceptions.
- Game detail data adapter exists and shields route components from raw API/network exceptions.
- Game detail route validates `drawLimit=10|20|50` and `historyView=detailed|compact` query state with safe defaults.
- Game detail route uses `drawLimit` only as the public draws endpoint `limit`; `historyView` changes frontend presentation only.
- Game detail route supports detailed table and compact list display modes for currently loaded draw rows.
- History explorer validates `game=lotto649|super-lotto638|daily-cash`, `limit=10|20|50`, and `view=detailed|compact` with safe defaults.
- History explorer supports sanitized `q` filtering over currently loaded rows only.
- History explorer calls only the public draw-history endpoint with `limit` and does not send unsupported backend search params.
- Trend explorer validates `game=lotto649|super-lotto638|daily-cash`, `limit=30|60|100`, `top=6|8|10`, and `view=summary|detailed` with safe defaults.
- Trend explorer calls only the public stats endpoint with `limit` and `top`; `view` changes frontend presentation only.
- Game detail trend section uses historical-only labels and shows the `最近 60 期` stats window.
- Game detail trend section now uses reusable lightweight visualization
  components for summary cards, historical number badges, frequency ranking,
  and missing-period observations.
- Slice 6 did not add a charting dependency, chart-data API, backend route,
  shared API schema change, or dedicated trend page.
- Slice 7 did not add backend routes, shared API schema changes, migrations,
  charting dependencies, member/result/admin UI, automation, external tools,
  production deployment, or production DB writes.
- Slice 8 did not add backend routes, shared API schema changes, migrations,
  charting dependencies, member/result/admin UI, automation, external tools,
  production deployment, or production DB writes.
- Slice 9 did not add backend routes, shared API schema changes, migrations,
  member/result/admin UI, analytics/telemetry, automation, external tools,
  production deployment, or production DB writes.
- Route loading plus ready/partial/empty/error/fallback states exist for homepage dashboard sections.
- Route loading plus ready/partial/empty/error/fallback states exist for game detail sections.
- Desktop and mobile CDP verification passed with no horizontal overflow.
- Explicit Playwright route smoke/E2E coverage exists for `/`, the three known
  game detail routes, `/history`, `/trends`, draw-history controls, invalid
  query fallback, loaded-row history filtering, mobile control usability,
  lightweight trend visualization labels, trend explorer controls, metadata,
  sitemap, robots, accessibility smoke basics, and unknown game route.
- Frontend unit/component tests remain unimplemented.
- E2E remains explicit-only and is not part of CI or `codex-check` yet.
- Production canonical URL policy and full WCAG audit remain unimplemented.

## Next Useful Task Memories

- `phase-2-frontend-history-page.md` for Slice 7 route-specific decisions and future draw-number/date lookup hardening.
- `phase-2-frontend-trends-page.md` for Slice 8 route-specific decisions and future date-range/chart-data hardening.
- `phase-2-frontend-seo-a11y-readiness.md` for Slice 9 route-specific metadata, sitemap/robots, and accessibility-smoke decisions.
- `phase-2-frontend-quality-gates.md` after E2E is promoted into CI /
  `codex-check` or frontend unit/component tests are introduced.
