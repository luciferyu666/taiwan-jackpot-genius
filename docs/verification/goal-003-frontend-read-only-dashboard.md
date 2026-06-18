# Goal-003 Frontend Read-only Dashboard Verification

Status: Slice 9 local verification passed
Date: 2026-06-19
Timezone: Asia/Taipei

## Scope

Goal-003 Slice 1 created the bounded public read-only dashboard app shell and
API consumption plan. Goal-003 Slice 2 wires that shell to public read-only API
data and adds explicit loading, error, empty, partial, and fallback states.
Goal-003 Slice 3 adds the first dedicated read-only game detail route with game
rules, latest draw, recent draw history, and basic trend/stat sections.
Goal-003 Slice 4 adds a minimal Playwright smoke / E2E harness that turns the
manual Browser CDP route-regression expectations into an explicit repo command.
Goal-003 Slice 5 refines game detail draw-history controls and historical-only
trend/stat wording while preserving the same public read-only API boundary.
Goal-003 Slice 6 upgrades the existing game detail trend section with
lightweight accessible HTML/CSS visualization components without adding a
charting dependency or changing backend API contracts. Goal-003 Slice 7 adds a
dedicated public read-only `/history` draw-history explorer with safe URL query
state and loaded-row filtering. Goal-003 Slice 8 adds a dedicated public
read-only `/trends` statistics explorer using only the existing public stats
endpoint with allowlisted query state. Goal-003 Slice 9 adds public route
metadata, sitemap, robots, and stronger accessibility / metadata route smoke
coverage without changing backend APIs or adding non-public UI.

Included:

- Strategy brief for Slice 1.
- Existing frontend workspace assessment.
- Read-only dashboard API consumption plan.
- Public home app shell repositioned as read-only dashboard.
- Read-only API client wrapper for public Games/Stats/Draws candidates.
- API client error payload hardening for FastAPI validation responses.
- Dashboard data adapter at `apps/web/src/lib/dashboard-data.ts`.
- Game detail data adapter at `apps/web/src/lib/game-detail-data.ts`.
- Homepage overview stats, latest draw summaries, per-game data cards, and
  state panels backed by public read-only API responses.
- Homepage game cards link to read-only game detail routes.
- `/games/[code]` route renders known games and safe not-found for unknown
  codes.
- Game detail route consumes public game rule, draws, and stats endpoints only.
- Route-level loading copy aligned to the read-only dashboard.
- Desktop and mobile browser verification.
- Frontend smoke test harness assessment.
- Minimal Playwright config and read-only route smoke tests.
- Explicit E2E command for homepage, game detail, unknown route, responsive,
  accessibility-smoke, disclaimer, 18+, responsible-gaming, forbidden-wording,
  and stack-trace assertions.
- Game detail draw-history controls for 10 / 20 / 50 row display limits and
  detailed / compact presentation modes.
- Safe invalid-query fallback for `drawLimit` and `historyView`.
- Historical-only trend labels for `歷史頻率統計`, `遺漏期數觀察`,
  `歷史高頻號`, `歷史低頻號`, and `最近 60 期`.
- Lightweight trend visualization components for historical summary cards,
  hot/cold number groups, frequency ranking, missing-period observations, and
  `最近 60 期` data-window labels.
- Dedicated `/history` draw-history explorer route.
- Draw-history explorer adapter at `apps/web/src/lib/draw-history-data.ts`.
- Draw-history explorer components under
  `apps/web/src/components/draw-history`.
- URL query allowlist for `game`, `limit`, `view`, and sanitized `q`.
- Client-side loaded-row filtering for draw number, date text, number text, and
  source text.
- Homepage link to `/history`.
- Game detail route links to `/history?game=<code>`.
- Playwright route smoke coverage for `/history`, invalid history query
  fallback, game/limit/view switches, loaded-row filtering, desktop/mobile
  no-horizontal-overflow, and required compliance copy.
- Dedicated `/trends` trend/statistics explorer route.
- Trend explorer adapter at `apps/web/src/lib/trend-explorer-data.ts`.
- Trend explorer components under `apps/web/src/components/trends`.
- URL query allowlist for `game`, `limit`, `top`, and `view`.
- Summary and detailed trend views backed by the existing public stats API.
- Homepage, game detail, and history route links to `/trends`.
- Playwright route smoke coverage for `/trends`, invalid trend query fallback,
  game/limit/top/view switches, desktop/mobile no-horizontal-overflow, and
  required compliance copy.
- Public route metadata for `/`, the three game detail routes, `/history`, and
  `/trends`.
- App Router sitemap at `/sitemap.xml` containing only public read-only routes.
- App Router robots output at `/robots.txt` allowing public read-only routes and
  disallowing dashboard, API, admin, member, and recommendation paths.
- Playwright metadata / accessibility readiness coverage for title,
  description, headings, main landmark, accessible primary navigation,
  compliance copy, forbidden wording absence, sitemap, robots, invalid query
  safety, unknown route safety, and desktop/mobile overflow.

Excluded:

- Member login/dashboard/result UI expansion.
- Recommendation save UI changes.
- Notifications.
- ML Ranker UI.
- Admin/import/scheduler UI.
- Backend result-checking behavior changes.
- Recommendation generator changes.
- Production deployment.
- Production DB writes.
- External product tools.
- Adding E2E to `codex-check` or CI.

## Implementation Commits

| Commit | Purpose |
| --- | --- |
| `178e852b6e786832e4aab5e710bc494e5f0da298` | Slice 1 strategy brief. |
| `e422f69d3f57f6b04d3817acc01d1bf9b8e99f13` | Frontend app-shell assessment and API consumption plan. |
| `c5c69b06d37904a667711f6973d6aa1d88651b96` | Read-only dashboard app shell and read-only API helper. |
| `c85645271007d079c31063790ba4f2d126cbaa57` | Product-copy polish and mobile wrapping verification fix. |
| `fc13c53ad9f6b2dc915b5c80ef688d8049a755c5` | Slice 2 data-integration strategy brief. |
| `ae58189ab194d0f08ac8c70d3e986b05a5b496b2` | Read-only dashboard data adapter and UI states. |
| `76b9b4cd38ebd618db8f303efbe5274937ee379d` | Slice 3 game detail / draw-history strategy brief. |
| `7a951db5946e8421a05f1693737ee09fc1bb6d64` | Read-only game detail route, data adapter, homepage links, and route loading. |
| `320dd49` | Slice 4 frontend smoke / E2E strategy brief. |
| `19bf941` | Frontend smoke test harness assessment. |
| `66b39a3` | Minimal Playwright harness and read-only route smoke coverage. |
| `9b05526` | Slice 5 draw-history controls and trend refinement strategy brief. |
| `4b2dfc6` | Game detail draw-history controls, validated query state, compact/detailed modes, and historical-only trend labels. |
| `c3a7e09` | Extended Playwright route smoke coverage for controls, invalid query fallback, trend labels, and mobile usability. |
| `4d77dc5` | Slice 6 lightweight trend visualization strategy brief. |
| `a6273b3` | Lightweight game detail trend stat components and route integration. |
| `eda8624` | Extended Playwright route smoke coverage for trend visualization labels and stable compact-mode navigation. |
| `91c17fa` | Slice 7 draw-history explorer strategy brief. |
| `4d20574` | Public read-only `/history` route, draw-history adapter, components, styles, and navigation links. |
| `780f348` | Extended Playwright route smoke coverage for the history explorer. |
| `f355081` | Frontend API consumption plan and smoke harness assessment update for Slice 7. |
| `14756cf` | Slice 8 trend/statistics explorer strategy brief. |
| `371c639` | Public read-only `/trends` route, trend adapter, components, styles, and navigation links. |
| `ef65b2d` | Extended Playwright route smoke coverage for the trend explorer. |
| `1434779` | Slice 9 SEO / metadata / sitemap / accessibility readiness strategy brief. |
| `b62cafe` | Public route metadata, sitemap, and robots readiness files. |
| `2f63cca` | Extended Playwright metadata, sitemap, robots, and accessibility smoke coverage. |

## Runtime And Dependency Snapshot

| Item | Value |
| --- | --- |
| Node.js | `v22.22.3` |
| npm | `10.9.8` |
| Python | `3.12.10` |
| `package-lock.json` SHA-256 | `FFBD7C1FBC5567DA80BA3CE40B7004F77911E688A65EE7C5620234E3A16B0759` |
| `apps/api/pyproject.toml` SHA-256 | `EED27950B1F5DE41FA3420EE7ADF3E6AABFD891EDA932944AF13686A99861238` |

## Checks Run

| Command | Result |
| --- | --- |
| `npm run typecheck:shared` | Passed |
| `npm run lint -w @taiwan-jackpot-genius/web` | Passed |
| `npm run typecheck -w @taiwan-jackpot-genius/web` | Passed |
| `npm run build -w @taiwan-jackpot-genius/web` | Passed; Next.js build produced `/`, `/dashboard/recommendations`, dynamic `/games/[code]`, dynamic `/history`, dynamic `/trends`, `/robots.txt`, and `/sitemap.xml`. |
| `npm run test:e2e -w @taiwan-jackpot-genius/web` | Passed; 22 Playwright tests covered homepage, three game detail routes, draw-history controls, count/mode changes, invalid query fallback, mobile control usability, trend visualization labels, `/history` defaults, game/limit/view switches, loaded-row filtering, invalid history query fallback, `/trends` defaults, trend game/limit/top/view switches, invalid trend query fallback, trend navigation links, public-route title/meta description, heading/main/nav accessibility smoke, sitemap route allow/exclude rules, robots allow/disallow rules, unknown game route, desktop/mobile overflow, compliance copy, forbidden wording, visible states, and stack-trace absence. |
| `git diff --check` | Passed. |
| `rg -n "必中|保證|精準預測|破解|穩賺|補償效應" apps/web -S` | Reviewed; matches are required non-guarantee copy (`不保證中獎`) and the E2E forbidden-wording assertion pattern. |
| Browser CDP desktop/mobile verification | Passed for Slice 3; details below. |
| `.\scripts\codex-check.ps1 -SkipInstall` | Passed; Ruff, frontend lint, mypy, workspace TypeScript type check, 120 Python tests, 89% total coverage, Alembic dry-run through `20260618_0004_recommendation_results`, Bandit, pip-audit, and node audit high-severity gate completed. Existing npm moderate PostCSS advisory remains a tracked residual risk. |

## Slice 2 Dashboard Data Status

| Section | API data | State coverage | Slice 2 status |
| --- | --- | --- | --- |
| Supported games | `GET /api/games` | route loading, ready, empty, fallback/error | Implemented |
| Overview stats | games + per-game stats/draws view models | ready, partial, empty, fallback | Implemented |
| Latest draw summaries | `GET /api/games/{code}/draws?limit=1`, stats latest period/date as partial fallback | ready, partial, empty, error | Implemented on homepage |
| Basic stats | `GET /api/games/{code}/stats?limit=30&top=6` | ready, empty, per-card error/fallback | Implemented |
| Hot/cold numbers | `GameStatsResponse.pools` | ready, empty, per-card error/fallback | Implemented |
| Frequency | `NumberFrequencyResponse.hitRate/hitCount` | ready, empty, per-card error/fallback | Implemented |
| Missing periods | `NumberFrequencyResponse.missingPeriods` | ready, empty, per-card error/fallback | Implemented |
| Dedicated game/detail/history/trend pages | Existing public endpoints are candidates | Partially implemented after Slice 2 | Later slices added public game-detail routes, `/history`, and `/trends`; date-range trend filtering and chart-data API remain planned. |

## Slice 2 UI State Coverage

- Route-level loading state:
  `apps/web/app/loading.tsx`.
- API/network failure fallback:
  `loadHomeDashboardData()` falls back to shared game config and hides stale
  statistics.
- Empty games response:
  homepage renders a supported-games empty state rather than fake cards.
- Per-game stats failure:
  each card renders a state panel and does not display stale rankings.
- Latest draw missing/error:
  latest draw cards show only confirmed period/date from stats, or an explicit
  state message without fake numbers.
- Empty hot/cold/frequency/missing arrays:
  inline state messages render instead of empty visual components.

## Slice 3 Game Detail Route Status

Route-code mapping:

| Route | Game | Shared/API code | Status |
| --- | --- | --- | --- |
| `/games/lotto649` | 大樂透 | `lotto649` | Implemented and browser verified |
| `/games/super-lotto638` | 威力彩 | `super-lotto638` | Implemented and browser verified |
| `/games/daily-cash` | 今彩 539 | `daily-cash` | Implemented and browser verified |
| `/games/not-a-game` | unsupported | not applicable | Safe global not-found rendered and browser verified |

Slice 3 public API consumption:

- `GET /api/games/{code}`
- `GET /api/games/{code}/draws?limit=20`
- `GET /api/games/{code}/stats?limit=60&top=8`

Slice 3 changed frontend files:

- `apps/web/src/lib/read-only-api.ts`
- `apps/web/src/lib/game-detail-data.ts`
- `apps/web/app/games/[code]/page.tsx`
- `apps/web/app/games/[code]/loading.tsx`
- `apps/web/app/page.tsx`
- `apps/web/app/globals.css`

## Slice 3 UI State Coverage

- Route-level loading state:
  `apps/web/app/games/[code]/loading.tsx`.
- Unknown game code:
  `notFound()` renders the global safe 404 page.
- Game rule API failure:
  known route codes fall back only to shared game configuration and show
  `fallback` state.
- Latest draw:
  uses recent draw rows when available; otherwise uses stats latest
  period/date as `partial`, or explicit `empty` / `error` state.
- Recent draw history:
  renders a table when rows exist; otherwise renders `empty` or `error` state.
- Trend/stat section:
  renders draw count, date range, hot/cold numbers, frequency bars, and
  missing periods from stats; otherwise renders explicit `empty`, `partial`, or
  `error` state.
- No section displays fake draw rows, fake number balls, fake chart data, or
  stale values when the source data is unavailable.

## Slice 4 Smoke / E2E Harness

Selected framework: Playwright.

Selection rationale:

- No frontend test framework was configured before this slice.
- Playwright provides browser-level route smoke coverage without adding a
  second frontend test stack.
- The harness can start the production Next.js server from the web workspace
  and can run against local fallback states without requiring the FastAPI API to
  be running.
- `@playwright/test` is pinned at `1.61.0`. An earlier `1.51.1` candidate was
  rejected during implementation because npm audit reported a high-severity
  Playwright advisory; `npm dedupe` removed the stale vulnerable optional peer.

Files:

- `docs/goals/goal-003-frontend-read-only-dashboard/slice-4-frontend-smoke-e2e-strategy-brief.md`
- `docs/frontend/frontend-smoke-test-harness-assessment.md`
- `apps/web/playwright.config.ts`
- `apps/web/e2e/read-only-dashboard.spec.ts`
- `apps/web/package.json`
- `package.json`
- `package-lock.json`
- `.gitignore`

Explicit commands:

```powershell
npm run test:e2e -w @taiwan-jackpot-genius/web
npm run test:e2e:web
```

Coverage:

| Area | Assertion status |
| --- | --- |
| Homepage | `/` renders product positioning, `Taiwan Jackpot Genius`, read-only dashboard copy, supported games, game-detail links, visible states, disclaimer, 18+, responsible-gaming copy, and no unsafe wording. |
| Game detail routes | `/games/lotto649`, `/games/super-lotto638`, and `/games/daily-cash` render game heading, game code, rule section, latest draw section, recent draw history section, stats/trend section, visible states, disclaimer, 18+, responsible-gaming copy, and no unsafe wording. |
| Unknown route | `/games/not-a-game` renders the safe not-found page and does not expose stack traces. |
| Responsive | Desktop `1440 x 1100` and mobile `390 x 1100` viewports have no horizontal overflow across `/`, the three game detail routes, and unknown game route. |
| Accessibility smoke | Top-level heading exists, final `main` landmark is visible, game-detail links have accessible names, and status/error/fallback text is visible on known routes. |
| Product boundary | Tests assert absence of `必中`, standalone `保證`, `精準預測`, `破解`, `穩賺`, and `補償效應`; explicit `不保證中獎` remains allowed and required. |

E2E integration status:

- E2E is explicit-only for Slice 4.
- E2E is not part of `.\scripts\codex-check.ps1`.
- E2E is not part of GitHub Actions yet.
- The local config uses the system Chrome channel and does not download browser
  binaries.
- Playwright output directories are ignored through `.gitignore`.

Residual harness risks:

- CI adoption needs an explicit browser provisioning decision.
- A future Goal-004 quality-gate slice should decide whether to make E2E part
  of CI or `codex-check`.
- Component/unit tests are still absent.

## Slice 5 Draw History Controls And Trend Refinement

Goal-003 Slice 5 keeps the public game detail routes read-only and adds
display controls without changing backend contracts.

Files:

- `docs/goals/goal-003-frontend-read-only-dashboard/slice-5-draw-history-trend-refinement-strategy-brief.md`
- `apps/web/src/lib/game-detail-data.ts`
- `apps/web/app/games/[code]/page.tsx`
- `apps/web/app/globals.css`
- `apps/web/e2e/read-only-dashboard.spec.ts`
- `docs/frontend/read-only-dashboard-api-consumption-plan.md`

Implemented behavior:

| Area | Status |
| --- | --- |
| Draw count control | Uses validated `drawLimit=10|20|50`; invalid values fall back to `20`. |
| Display mode control | Uses validated `historyView=detailed|compact`; invalid values fall back to `detailed`. |
| API consumption | Passes only the validated limit to `GET /api/games/{code}/draws?limit=...`; no new backend query requirement. |
| Detailed mode | Renders the existing draw-history table from loaded rows. |
| Compact mode | Renders a compact read-only list from the same loaded rows. |
| Trend copy | Uses historical-only wording: `歷史頻率統計`, `遺漏期數觀察`, `歷史高頻號`, `歷史低頻號`, and `最近 60 期`. |
| Empty/error states | Reuses explicit `ready`, `partial`, `empty`, `error`, and `fallback` state messaging; no fake rows, number balls, bars, or chart data. |
| Compliance | Preserves `推薦與統計僅供資料分析與娛樂參考，不保證中獎。`, 18+, responsible-gaming, no ticket sale, no ticket agency, and no official-affiliation copy. |

Deferred:

- draw-number lookup UI,
- date-range filtering UI,
- dedicated draw-history query/search page,
- dedicated trend/statistics exploration page,
- charting dependency evaluation,
- frontend unit/component tests,
- CI/browser provisioning for E2E,
- adding E2E to `codex-check`.

Slice 5 Playwright coverage:

| Area | Assertion status |
| --- | --- |
| Draw-history controls | Controls render on all three known game detail routes. |
| Count/mode changes | Clicking `10 期` and `精簡模式` updates query state and keeps the route safe. |
| Invalid query fallback | `/games/lotto649?drawLimit=abc&historyView=unknown` renders defaults: `最近 20 期 / 詳細模式`. |
| Mobile usability | `390 x 1100` viewport can use the controls without horizontal overflow. |
| Trend labels | Historical-only trend labels and `最近 60 期` are visible. |
| Product boundary | Required compliance copy is visible and unsafe wording is absent. |

## Slice 6 Lightweight Trend Visualization

Goal-003 Slice 6 keeps the existing public game detail routes read-only and
adds no-dependency trend visualization components for the current aggregate
stats section.

Files:

- `docs/goals/goal-003-frontend-read-only-dashboard/slice-6-trend-visualization-strategy-brief.md`
- `apps/web/src/components/game-detail/TrendSummaryCards.tsx`
- `apps/web/src/components/game-detail/StatWindowLabel.tsx`
- `apps/web/src/components/game-detail/HistoricalNumberBadge.tsx`
- `apps/web/src/components/game-detail/FrequencyRanking.tsx`
- `apps/web/src/components/game-detail/GapObservationList.tsx`
- `apps/web/app/games/[code]/page.tsx`
- `apps/web/app/globals.css`
- `apps/web/e2e/read-only-dashboard.spec.ts`
- `docs/frontend/read-only-dashboard-api-consumption-plan.md`

Implemented behavior:

| Area | Status |
| --- | --- |
| API boundary | Still consumes only `GET /api/games/{code}/stats?limit=60&top=8` for the trend section. |
| Dependency boundary | No charting package was added; `rg` found no existing Recharts, Chart.js, D3, VisX, Nivo, Victory, ECharts, or ApexCharts dependency. |
| Summary cards | `TrendSummaryCards` renders data window, draw count, latest draw, and date range from the existing view model. |
| Data-window label | `StatWindowLabel` exposes the accessible label `資料視窗：最近 60 期`. |
| Hot/cold groups | `HistoricalNumberBadgeList` renders historical high/low number groups with rank labels, not color alone. |
| Frequency ranking | `FrequencyRanking` renders rank, number, visual meter, hit count, and hit rate from existing frequency data. |
| Missing-period observations | `GapObservationList` renders rank, number, and missing-period count with explicit historical-window wording. |
| Empty/error states | Existing `ready`, `partial`, `empty`, `error`, and `fallback` view model states render state messages instead of fake visual data. |
| Compliance | Keeps historical-only wording, required non-guarantee copy, 18+ notice, responsible-gaming copy, no ticket sale/agency, and no Taiwan Lottery affiliation. |

Slice 6 Playwright coverage:

| Area | Assertion status |
| --- | --- |
| Known game detail routes | Each route renders the trend visualization section and accessible data-window label. |
| Historical frequency | `歷史頻率統計`, `出現次數`, and `出現率` are visible without asserting exact live numeric values. |
| Gap observations | `遺漏期數觀察` and historical-window wording are visible. |
| Data window | `最近 60 期`, `資料視窗`, and `資料視窗：最近 60 期` are visible. |
| Mobile layout | Existing mobile no-horizontal-overflow smoke coverage still passes. |
| Product boundary | Required compliance copy is visible and unsafe wording is absent. |

Deferred:

- dedicated trend/statistics exploration page,
- chart-data API contract,
- heavy charting dependency evaluation,
- frontend unit/component tests,
- CI/browser provisioning for E2E,
- adding E2E to `codex-check`.

## Slice 7 Draw History Explorer

Goal-003 Slice 7 adds the dedicated public read-only `/history` route for
recent draw-history exploration. It stays frontend-only and consumes only the
existing public draw-history endpoint with an allowlisted `limit` value.

Files:

- `docs/goals/goal-003-frontend-read-only-dashboard/slice-7-draw-history-explorer-strategy-brief.md`
- `apps/web/src/lib/draw-history-data.ts`
- `apps/web/app/history/page.tsx`
- `apps/web/src/components/draw-history/DrawHistoryControls.tsx`
- `apps/web/src/components/draw-history/DrawHistoryTable.tsx`
- `apps/web/src/components/draw-history/DrawHistoryCards.tsx`
- `apps/web/src/components/draw-history/DrawHistoryStatusPanel.tsx`
- `apps/web/src/components/draw-history/DrawHistoryNumberSet.tsx`
- `apps/web/app/page.tsx`
- `apps/web/app/games/[code]/page.tsx`
- `apps/web/app/globals.css`
- `apps/web/e2e/read-only-dashboard.spec.ts`
- `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- `docs/frontend/frontend-smoke-test-harness-assessment.md`

Implemented behavior:

| Area | Status |
| --- | --- |
| Route | `/history` renders a public read-only draw-history explorer. |
| API boundary | Uses only `GET /api/games/{code}/draws?limit=...`; no owner-scoped, member, admin, auth, scheduler, notification, result-checking, or mutation endpoints are consumed. |
| Game selector | Supports `lotto649`, `super-lotto638`, and `daily-cash`; invalid `game` falls back to `lotto649` before the API call. |
| Limit selector | Supports `10`, `20`, and `50`; invalid `limit` falls back to `20`. |
| Display mode | Supports `detailed` and `compact`; invalid `view` falls back to `detailed`. |
| Keyword filter | Sanitized `q` filters only currently loaded rows by draw number, date text, number text, and source label. |
| Empty/error/fallback states | State panels render when data is unavailable, empty, filtered out, or query values are invalid; no fake rows are introduced. |
| Navigation | Homepage links to `/history`; game detail routes link to `/history?game=<code>`. |
| Compliance | Shows `推薦與統計僅供資料分析與娛樂參考，不保證中獎。`, 18+, responsible-gaming, no ticket sale/agency, no official affiliation, and historical-only wording. |

Slice 7 Playwright coverage:

| Area | Assertion status |
| --- | --- |
| History route | `/history` renders heading, controls, result summary, safe state, compliance copy, and stack-trace absence. |
| Defaults | Default state renders as 大樂透 / 最近 20 期 / 詳細模式. |
| Query controls | Game selector, 10/20/50 limit selector, and compact/detailed display mode switch through URL state. |
| Invalid query fallback | Unsupported `game`, invalid `limit`, and invalid `view` fall back safely and expose no stack trace. |
| Loaded-row filter | `q` filter is visible as currently-loaded-row filtering and does not call unsupported backend params. |
| Responsive | Desktop and mobile route checks include `/history` and invalid `/history` query with no horizontal overflow. |
| Navigation | Homepage link to `/history` and game detail links to `/history?game=<code>` are asserted. |
| Product boundary | Required compliance copy is visible and unsafe wording is absent. |

Deferred:

- draw-number backend lookup,
- date-range filtering,
- pagination,
- full historical search across unloaded rows,
- dedicated trend/statistics exploration page,
- chart-data API contract,
- frontend unit/component tests,
- CI/browser provisioning for E2E,
- adding E2E to `codex-check`.

## Slice 8 Trend / Statistics Explorer

Goal-003 Slice 8 adds the dedicated public read-only `/trends` route for
historical statistics exploration. It stays frontend-only and consumes only the
existing public stats endpoint with allowlisted `limit` and `top` values.

Files:

- `docs/goals/goal-003-frontend-read-only-dashboard/slice-8-trend-statistics-explorer-strategy-brief.md`
- `apps/web/src/lib/trend-explorer-data.ts`
- `apps/web/app/trends/page.tsx`
- `apps/web/src/components/trends/TrendExplorerControls.tsx`
- `apps/web/src/components/trends/TrendExplorerSections.tsx`
- `apps/web/src/components/trends/TrendExplorerStatusPanel.tsx`
- `apps/web/app/page.tsx`
- `apps/web/app/games/[code]/page.tsx`
- `apps/web/app/history/page.tsx`
- `apps/web/app/globals.css`
- `apps/web/e2e/read-only-dashboard.spec.ts`
- `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- `docs/frontend/frontend-smoke-test-harness-assessment.md`

Implemented behavior:

| Area | Status |
| --- | --- |
| Route | `/trends` renders a public read-only trend/statistics explorer. |
| API boundary | Uses only `GET /api/games/{code}/stats?limit=...&top=...`; no owner-scoped, member, admin, auth, scheduler, notification, result-checking, or mutation endpoints are consumed. |
| Game selector | Supports `lotto649`, `super-lotto638`, and `daily-cash`; invalid `game` falls back to `lotto649` before the API call. |
| Limit selector | Supports `30`, `60`, and `100`; invalid `limit` falls back to `60`. |
| Top selector | Supports `6`, `8`, and `10`; invalid `top` falls back to `8`. |
| Display mode | Supports `summary` and `detailed`; invalid `view` falls back to `summary`. |
| Summary view | Reuses existing lightweight trend components for data window, hot/cold number groups, frequency ranking, and missing-period observations. |
| Detailed view | Adds a read-only frequency detail table from the same loaded stats response; it does not request additional backend data. |
| Empty/error/fallback states | State panels render when data is unavailable, empty, partial, or query values are invalid; no fake trend rows, bars, charts, or numbers are introduced. |
| Navigation | Homepage links to `/trends`; game detail and history routes link to `/trends?game=<code>`. |
| Compliance | Shows `推薦與統計僅供資料分析與娛樂參考，不保證中獎。`, 18+, responsible-gaming, no ticket sale/agency, no official affiliation, and historical-only wording. |

Slice 8 Playwright coverage:

| Area | Assertion status |
| --- | --- |
| Trend route | `/trends` renders heading, controls, safe state, historical stats sections, compliance copy, and stack-trace absence. |
| Defaults | Default state renders as 大樂透 / 最近 60 期 / Top 8 / 摘要模式. |
| Query controls | Game selector, 30/60/100 limit selector, 6/8/10 top selector, and summary/detailed display mode switch through URL state. |
| Invalid query fallback | Unsupported `game`, invalid `limit`, invalid `top`, and invalid `view` fall back safely and expose no stack trace. |
| Responsive | Desktop and mobile route checks include `/trends` and invalid `/trends` query with no horizontal overflow. |
| Navigation | Homepage link to `/trends`, game detail links to `/trends?game=<code>`, and history links to `/trends?game=<code>` are asserted. |
| Product boundary | Required compliance copy is visible and unsafe wording is absent. |

Deferred:

- trend date-range filtering,
- chart-data API contract,
- heavier charting dependency evaluation,
- draw-number/date backend lookup,
- pagination or full historical search across unloaded rows,
- frontend unit/component tests,
- CI/browser provisioning for E2E,
- adding E2E to `codex-check`.

## Slice 9 SEO / Metadata / Sitemap / Accessibility Readiness

Goal-003 Slice 9 adds public-readiness polish for the existing public read-only
routes. It is frontend-only and does not change backend routes, shared API
schemas, persistence, member flows, admin flows, analytics, telemetry,
automation, or deployment.

Files:

- `docs/goals/goal-003-frontend-read-only-dashboard/slice-9-seo-accessibility-readiness-strategy-brief.md`
- `apps/web/app/layout.tsx`
- `apps/web/app/page.tsx`
- `apps/web/app/games/[code]/page.tsx`
- `apps/web/app/history/page.tsx`
- `apps/web/app/trends/page.tsx`
- `apps/web/app/sitemap.ts`
- `apps/web/app/robots.ts`
- `apps/web/e2e/read-only-dashboard.spec.ts`
- `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- `docs/frontend/frontend-smoke-test-harness-assessment.md`

Implemented behavior:

| Area | Status |
| --- | --- |
| Global metadata | `apps/web/app/layout.tsx` now defines safe default metadata, title template, application name, metadata base, and index/follow defaults for public content. |
| Homepage metadata | `/` has a safe title and description focused on historical data, trends, and rational participation; it includes non-guarantee positioning. |
| Game metadata | `/games/lotto649`, `/games/super-lotto638`, and `/games/daily-cash` use known-code metadata through `generateMetadata`; unsupported codes get safe not-found metadata. |
| History metadata | `/history` has a safe title and description for historical draw review and rational participation. |
| Trends metadata | `/trends` has a safe title and description for historical trend/statistics exploration. |
| Sitemap | `/sitemap.xml` includes only `/`, the three public game detail routes, `/history`, and `/trends`. |
| Robots | `/robots.txt` allows `/`, `/games/`, `/history`, and `/trends`, and disallows `/dashboard/`, `/api/`, `/admin/`, `/member/`, and `/recommendations/`. |
| Accessibility smoke | Playwright checks public route titles/descriptions, at least one heading, visible `main`, accessible primary navigation, required compliance copy, forbidden wording absence, and desktop/mobile no-horizontal-overflow. |

Sitemap exclusion evidence:

- member/dashboard paths are not listed;
- admin paths are not listed;
- API paths are not listed;
- recommendation owner/result/check paths are not listed;
- future non-public paths are excluded until a later approved scope changes
  the crawler policy.

Slice 9 Playwright coverage:

| Area | Assertion status |
| --- | --- |
| Public metadata | `/`, the three known game routes, `/history`, and `/trends` expose route-specific safe titles and meta descriptions. |
| Accessibility basics | Public routes expose a visible heading, visible final `main` landmark, accessible site navigation, brand link, and primary navigation links. |
| Sitemap | `/sitemap.xml` includes the public read-only route set and excludes member/admin/API/result/check paths. |
| Robots | `/robots.txt` allows public read-only routes and disallows dashboard/API/admin/member/recommendation paths. |
| Product boundary | Metadata and visible page text avoid guarantee, prediction-certainty, investment-return, ticket-sale/agency, and official-affiliation wording while preserving required non-guarantee copy. |
| Route safety | Invalid `/history` and `/trends` query routes and unknown game routes remain safe and expose no stack traces. |
| Responsive | Desktop and mobile route checks still include no-horizontal-overflow coverage. |

Deferred:

- production canonical URL / deployment-domain policy;
- full WCAG audit beyond route smoke checks;
- Open Graph / social image package;
- schema.org structured data;
- frontend unit/component tests;
- CI/browser provisioning for E2E;
- adding E2E to `codex-check`.

## Browser Verification

Slice 1 verification used the already built frontend with `next start` on
`http://127.0.0.1:13991` and a temporary Chrome DevTools Protocol session on
port `9225`. Both were stopped after verification.

The existing `http://127.0.0.1:13000` dev server was left running because it
pre-existed this task and was serving a stale dev bundle. It was not used as
final evidence.

### Desktop Viewport

| Metric | Value |
| --- | --- |
| URL | `http://127.0.0.1:13991` |
| Viewport | `1440 x 1200` |
| `window.innerWidth` | `1440` |
| `documentElement.clientWidth` | `1425` |
| `documentElement.scrollWidth` | `1425` |
| `body.scrollWidth` | `1425` |
| Navigation display | `flex` |
| Screenshot | `C:\Users\vince\Downloads\tjg-goal-003-slice-1-cdp-desktop.png` |

Result: no horizontal overflow; three game cards render in a desktop grid.

### Mobile Viewport

| Metric | Value |
| --- | --- |
| URL | `http://127.0.0.1:13991` |
| Viewport | `390 x 1000` |
| `window.innerWidth` | `390` |
| `documentElement.clientWidth` | `390` |
| `documentElement.scrollWidth` | `390` |
| `body.scrollWidth` | `390` |
| Navigation display | `grid` |
| Navigation columns | `181px 181px` |
| Screenshot | `C:\Users\vince\Downloads\tjg-goal-003-slice-1-cdp-mobile.png` |

Result: no horizontal overflow; navigation wraps into two columns; hero text,
status panel, and first card remain within viewport.

Note: local Chrome screenshots render in a dark/high-contrast environment on
this Windows host, but DOM metrics, text content, and responsive layout
assertions were the primary evidence. The repo CSS remains light-oriented and
`color-scheme: only light`.

### Slice 2 CDP Verification

Slice 2 used the production build served by `next start` on
`http://127.0.0.1:13992`. The local API at `http://127.0.0.1:18080/health`
responded with `{"status":"ok"}`, so the page verified API-backed data rather
than fallback-only rendering. The temporary `next start` and Chrome CDP
processes were stopped after verification.

| Metric | Desktop | Mobile |
| --- | --- | --- |
| Viewport | `1440 x 1200` | `390 x 1100` |
| `window.innerWidth` | `1440` | `390` |
| `documentElement.clientWidth` | `1440` | `390` |
| `documentElement.scrollWidth` | `1440` | `390` |
| `body.scrollWidth` | `1440` | `390` |
| Navigation display | `flex` | `grid` |
| Disclaimer visible | yes | yes |
| 18+ reminder visible | yes | yes |
| Responsible-gaming reminder visible | yes | yes |
| State pills | `8` | `8` |
| Latest draw cards | `3` | `3` |
| Game cards | `3` | `3` |
| Game names | `今彩 539, 大樂透, 威力彩` | `今彩 539, 大樂透, 威力彩` |
| Screenshot | `C:\Users\vince\Downloads\tjg-goal-003-slice-2-cdp-desktop.png` | `C:\Users\vince\Downloads\tjg-goal-003-slice-2-cdp-mobile.png` |

Result: desktop and mobile had no horizontal overflow, required sections were
present, compliance copy was visible, and unsafe copy patterns were absent.

### Slice 3 CDP Verification

Slice 3 used the production build served by `next start` on
`http://127.0.0.1:13993`. The local API at `http://127.0.0.1:18080/health`
responded with `{"status":"ok"}`, and `GET /api/games` returned the three
supported MVP games. The route verified API-backed data rather than
fallback-only rendering.

| Case | Route | Viewport | `body.scrollWidth / innerWidth` | Screenshot |
| --- | --- | --- | --- | --- |
| Homepage desktop | `/` | `1440 x 1100` | `1425 / 1440` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-home-desktop.png` |
| Homepage mobile | `/` | `390 x 1100` | `390 / 390` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-home-mobile.png` |
| 大樂透 desktop | `/games/lotto649` | `1440 x 1200` | `1425 / 1440` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-lotto649-desktop.png` |
| 大樂透 mobile | `/games/lotto649` | `390 x 1250` | `390 / 390` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-lotto649-mobile.png` |
| 威力彩 desktop | `/games/super-lotto638` | `1440 x 1200` | `1425 / 1440` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-super-lotto638-desktop.png` |
| 威力彩 mobile | `/games/super-lotto638` | `390 x 1250` | `390 / 390` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-super-lotto638-mobile.png` |
| 今彩 539 desktop | `/games/daily-cash` | `1440 x 1200` | `1425 / 1440` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-daily-cash-desktop.png` |
| 今彩 539 mobile | `/games/daily-cash` | `390 x 1250` | `390 / 390` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-daily-cash-mobile.png` |
| Unknown code mobile | `/games/not-a-game` | `390 x 900` | `390 / 390` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-unknown-mobile.png` |

Assertions passed:

- homepage game cards link to `/games/lotto649`,
  `/games/super-lotto638`, and `/games/daily-cash`;
- known game detail pages show game name, rule summary, latest draw, recent
  draw history, and stats/trend sections;
- unknown game route renders a safe not-found page;
- desktop and mobile cases have no horizontal overflow;
- non-guarantee disclaimer, 18+ reminder, and responsible-gaming reminder are
  visible on homepage and known game detail pages;
- unsafe wording patterns `必中`, `精準預測`, `破解`, `穩賺`, and `補償效應` are absent.

## API Boundary Evidence

Allowed public read-only helpers:

- `getReadOnlyGames`
- `getReadOnlyGame`
- `getReadOnlyGameStats`
- `getReadOnlyGameDraws`

The read-only helper removes any accidental `Authorization` header and uses the
existing GET-only JSON helper. It does not expose member, result-checking,
admin, import, scheduler, notification, or mutation endpoints.

Slice 2 adds `apps/web/src/lib/dashboard-data.ts` as the adapter layer between
read-only API responses and UI view models. API and network errors are caught in
that adapter before rendering; raw API exceptions are not thrown into React UI
components.

Slice 3 adds `apps/web/src/lib/game-detail-data.ts` as the adapter layer for
game detail routes. It catches each public API call independently so a rules,
draws, or stats failure renders a section state instead of crashing the whole
page.

Slice 5 extends the same game-detail adapter with validated frontend query
state for `drawLimit` and `historyView`. Only `drawLimit` is sent to the public
draw-history endpoint as `limit`; `historyView` is frontend presentation state.
No member, owner-scoped recommendation result, admin/import/scheduler,
notification, authentication, or mutation endpoint was added or called.

Slice 6 adds presentation components only. It does not change
`apps/web/src/lib/game-detail-data.ts`, `apps/web/src/lib/read-only-api.ts`,
shared TypeScript API schemas, backend routes, or stats endpoint parameters.
The trend section still reads only the existing aggregate stats view model.

Slice 7 adds `apps/web/src/lib/draw-history-data.ts` as the adapter layer for
the dedicated `/history` explorer. It validates `game`, `limit`, and `view`,
sanitizes `q`, calls only `GET /api/games/{code}/draws?limit=...`, and filters
only currently loaded rows. It does not change `apps/web/src/lib/read-only-api.ts`,
shared TypeScript API schemas, backend routes, or backend query behavior.

Slice 8 adds `apps/web/src/lib/trend-explorer-data.ts` as the adapter layer for
the dedicated `/trends` explorer. It validates `game`, `limit`, `top`, and
`view`, calls only `GET /api/games/{code}/stats?limit=...&top=...`, and keeps
`view` as frontend presentation state. It does not change
`apps/web/src/lib/read-only-api.ts`, shared TypeScript API schemas, backend
routes, or backend query behavior.

Slice 9 adds no adapter and no API consumption. Metadata, sitemap, and robots
are implemented through App Router files only. The sitemap and robots outputs
do not call owner-scoped recommendation result APIs, auth APIs, admin APIs,
import/scheduler APIs, notifications, or mutation endpoints.

## Product Boundary Evidence

Homepage copy now uses product-facing Traditional Chinese terms:

- `讀取型儀表板`
- `資料服務`
- `資料範圍`
- `資料服務已連線`

It avoids public UI wording such as:

- `GET /api/...`
- `mutation API`
- `owner-scoped`
- `API Base URL`

Required compliance concept is present:

```text
推薦與統計僅供資料分析與娛樂參考，不保證中獎。
```

The app shell also preserves random-draw, no investment return, no ticket sale,
no ticket agency, no Taiwan Lottery affiliation, 18+ and responsible-gaming
copy.

Slice 9 metadata uses the same safe positioning. Titles and meta descriptions
describe historical data, statistics, trends, rational participation, and
non-guarantee boundaries. They do not claim prediction certainty, guaranteed
winning, investment return, ticket sales, ticket agency, or Taiwan Lottery
affiliation. Playwright checks route metadata and rendered page text for these
boundaries.

## Strategy Self-Review

Strategy source:

- `docs/goals/goal-003-frontend-read-only-dashboard/slice-9-seo-accessibility-readiness-strategy-brief.md`

Was the Strategy Brief followed?

- Yes. Implementation stayed inside frontend-only public route metadata,
  sitemap, robots, and smoke-test readiness scope. It did not add backend
  routes, API schema changes, charting dependencies, member flows, result UI,
  admin flows, analytics/telemetry, automation, deployment, or production data
  writes.

Deviations:

- The first metadata implementation attempted to import shared game config at
  runtime from the shared package index; `next build` exposed an unresolved
  package import. The final implementation uses a small local metadata map for
  display names while preserving route allowlists through existing frontend
  code.
- The first route-title expectation assumed the root title template would apply
  to page metadata. Browser verification showed exact page titles, so route
  metadata now defines full safe titles explicitly.
- Playwright navigation and accessibility selectors were tightened after route
  smoke exposed ambiguous navigation links and App Router query-navigation
  timing on the trends page.

Wasteful steps:

- The failed `next build` and early E2E runs were useful red/green evidence.
  They exposed package-boundary, metadata-title, role-name, strict-selector, and
  route-navigation assumptions before finalizing the implementation.

Risky steps:

- Low. No external tools, dependencies, auth/member data, backend behavior,
  migrations, analytics/telemetry, automation, deployment, or
  production-impacting actions were introduced.

Validation evidence:

- `npm run typecheck:shared`: passed.
- `npm run lint -w @taiwan-jackpot-genius/web`: passed.
- `npm run typecheck -w @taiwan-jackpot-genius/web`: passed.
- `npm run build -w @taiwan-jackpot-genius/web`: passed.
- `npm run test:e2e -w @taiwan-jackpot-genius/web`: passed, 22 tests.
- `.\scripts\codex-check.ps1 -SkipInstall`: passed with 120 Python tests and
  89% total coverage.

Strategy revision needed:

- No.

Recommendation:

- Keep this strategy for frontend-only read-only route slices. Use a new
  strategy brief before draw-number/date backend search, pagination, trend
  date-range filtering, chart-data APIs, charting dependencies, production SEO
  domain/canonical policy, full WCAG audit, member result UI, or CI
  quality-gate expansion.

## Rubric Judge

Rubric used: `docs/agent/rubrics/frontend-ui-rubric.md`.

Evidence reviewed:

- Goal-003 Slice 9 strategy brief.
- Public route metadata in `layout.tsx`, homepage, game detail, history, and
  trends routes.
- `apps/web/app/sitemap.ts` and generated `/sitemap.xml` route scope.
- `apps/web/app/robots.ts` and generated `/robots.txt` allow/disallow scope.
- Extended Playwright route smoke coverage for metadata, sitemap, robots, and
  accessibility basics.
- Goal-003 Slice 8 strategy brief.
- `/trends` route implementation.
- `apps/web/src/lib/trend-explorer-data.ts`.
- Trend explorer components.
- Homepage, game detail, and history navigation links to the trend explorer.
- Extended Playwright route smoke coverage for `/trends`.
- Goal-003 Slice 7 strategy brief.
- `/history` route implementation.
- `apps/web/src/lib/draw-history-data.ts`.
- Draw-history explorer components.
- Homepage and game detail navigation links to the history explorer.
- Extended Playwright route smoke coverage for `/history`.
- API consumption plan and smoke harness assessment updates.
- Goal-003 Slice 6 strategy brief.
- Lightweight trend visualization components.
- Game detail route integration for summary cards, historical number badges,
  frequency ranking, and missing-period observations.
- Extended Playwright route smoke coverage for trend visualization labels.
- Goal-003 Slice 5 strategy brief.
- Draw-history control and trend refinement implementation.
- Extended Playwright route smoke spec.
- Goal-003 Slice 4 strategy brief.
- Frontend smoke test harness assessment.
- Playwright config and read-only route smoke spec.
- `apps/web/package.json`, root `package.json`, and `package-lock.json`.
- Goal-003 Slice 3 strategy brief.
- `apps/web/src/lib/dashboard-data.ts`.
- `apps/web/src/lib/game-detail-data.ts`.
- `apps/web/app/page.tsx`.
- `apps/web/app/games/[code]/page.tsx`.
- `apps/web/app/games/[code]/loading.tsx`.
- `apps/web/app/globals.css`.
- `apps/web/src/lib/read-only-api.ts`.
- API consumption plan update.
- Goal contract, WBS, roadmap, project-state, and memory updates.
- Frontend lint/typecheck/build results.
- Playwright route smoke/E2E results.
- Browser CDP homepage, game detail, and unknown route metrics.
- Full `.\scripts\codex-check.ps1 -SkipInstall` output.

Scores:

| Dimension | Score | Note |
| --- | --- | --- |
| Page job and workflow | 5 | The public read-only route set now has safe metadata, sitemap, robots, and route smoke coverage while preserving homepage, game detail, history, and trends workflows. |
| Design quality | 4 | Trustworthy data-product style and clear hierarchy remain intact; Slice 9 adds readiness polish without gambling hype, unsupported chart-heavy UI, or new visual churn. |
| Compliance copy | 5 | Non-guarantee, historical-only, no-ticket-sale/agency, no official affiliation, 18+, and budget reminder are visible on public routes and checked in metadata-aware smoke tests. |
| Responsiveness / accessibility | 5 | Playwright desktop/mobile route checks include public routes, invalid query routes, heading/main landmark checks, accessible primary navigation, and no horizontal overflow. |
| Verification | 5 | Shared typecheck, frontend lint/typecheck/build, explicit Playwright smoke/E2E with 22 tests, sitemap/robots checks, forbidden-copy checks, and full codex-check passed. |

Critical failures: none.

Decision: Pass.

Required revisions: none for Slice 9.

Residual risks:

- Frontend unit/component tests are still absent.
- E2E is explicit-only and not yet part of CI or `codex-check`.
- E2E depends on local Chrome channel availability until CI/browser
  provisioning is documented.
- Draw-number/date backend lookup, pagination, full historical search, trend
  date-range filtering, chart-data API, heavier charting, production
  canonical-domain policy, and full WCAG audit remain future slices; Slice 9 is
  only public readiness polish over the existing public route set.
- Existing npm moderate Next/PostCSS advisory remains a pre-production review
  item under the current high-severity gate.

## Residual Risks

- No frontend unit/component test framework is configured yet.
- Playwright smoke/E2E now exists but remains explicit-only and is not part of
  CI or `codex-check`.
- Local E2E depends on the system Chrome channel; future CI adoption needs an
  explicit browser provisioning decision.
- Manual CDP was not rerun for Slice 9 because Playwright route smoke covered
  desktop/mobile no-horizontal-overflow for the public route set, invalid
  history/trend query routes, and unknown game route safety;
  prior CDP evidence remains recorded for Slice 1 through Slice 3.
- Draw-number/date backend lookup, pagination, full historical search,
  trend date-range filtering, chart-data API, and chart pages remain deferred
  to later Goal-003 slices.
- Production canonical URL / metadataBase is currently a placeholder local
  project URL until deployment-domain policy is explicitly selected.
- Slice 9 adds accessibility smoke coverage only; it is not a full WCAG audit,
  screen-reader audit, keyboard-only audit, or legal accessibility certification.
- Existing member recommendation page still exists at
  `/dashboard/recommendations`, but the public app shell no longer promotes it.
- Existing npm moderate Next/PostCSS advisories remain pre-production review
  items under the current high-severity gate. The final `codex-check` run
  reported GHSA-qx2v-qp2m-jg93 for PostCSS through Next.js; the available
  `npm audit fix --force` path is breaking and was not applied in this slice.
