# Goal-003: Frontend Read-only Dashboard

Status: Slice 9 complete; full goal not complete
Last updated: 2026-06-19
Source: `https://app.notion.com/p/382baa9ca5ec805d91e3c416580391c2`
Readiness gate: `docs/goals/goal-003-frontend-read-only-dashboard/readiness-from-goal-002.md`

## Goal Prompt

Readiness note:

- Goal-002 Slice 8 created a backend readiness gate for Goal-003 planning.
  Goal-003 Slice 1 created the bounded read-only app shell and API consumption
  plan. Goal-003 Slice 2 wires the homepage shell to public read-only data and
  explicit UI states. Goal-003 Slice 3 adds the first read-only game detail
  route with recent draw history and basic trend/stat sections. Goal-003 Slice
  4 adds explicit Playwright smoke / E2E route regression coverage. Goal-003
  Slice 5 refines game detail draw-history controls and historical-only trend
  wording. Goal-003 Slice 6 adds lightweight accessible trend visualization
  components to the existing game detail aggregate stats section. Goal-003
  Slice 7 adds the dedicated public read-only `/history` draw-history explorer
  route with safe URL query state and loaded-row filtering. Goal-003 Slice 8
  adds the dedicated public read-only `/trends` trend/statistics explorer route
  with safe URL query state and no-dependency historical stat visualization.
  Goal-003 Slice 9 adds public route metadata, sitemap, robots, and stronger
  metadata / accessibility route smoke coverage. Draw-number/date backend
  lookup, pagination, date-range trend filtering, chart-data APIs, heavy
  charting, production canonical URL policy, full WCAG audit, CI E2E
  provisioning, and frontend unit tests still require later slices.

Goal name:

- Goal-003 Frontend Read-only Dashboard.

Outcome:

- Extend the existing API-backed homepage into dedicated read-only frontend views for game detail, draw-history lookup, and trend/statistics exploration using existing Games, Draws, and Stats API contracts.

## Slice 1 Completion

Completed scope:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-1-app-shell-strategy-brief.md`.
- Frontend app-shell assessment:
  `docs/frontend/frontend-app-shell-assessment.md`.
- API consumption plan:
  `docs/frontend/read-only-dashboard-api-consumption-plan.md`.
- Public homepage repositioned as a read-only dashboard shell.
- Public navigation limited to read-only dashboard anchors.
- Read-only API helper added at `apps/web/src/lib/read-only-api.ts`.
- Browser verification recorded in
  `docs/verification/goal-003-frontend-read-only-dashboard.md`.

Slice 1 did not complete the full Goal-003 outcome. The following remain
future slices:

- Dedicated game detail page.
- Dedicated draw-history query page.
- Dedicated trend/statistics exploration page.
- Frontend unit tests or E2E tests.
- Charting dependency evaluation, if needed.

## Slice 2 Completion

Completed scope:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-2-data-integration-strategy-brief.md`.
- Dashboard data adapter:
  `apps/web/src/lib/dashboard-data.ts`.
- Homepage consumes the adapter rather than raw API response shapes.
- Public homepage reads:
  - `GET /api/games`
  - `GET /api/games/{code}/stats?limit=30&top=6`
  - `GET /api/games/{code}/draws?limit=1`
- Homepage sections now include overview stats, latest draw summaries,
  supported game cards, hot/cold numbers, frequency bars, missing periods, and
  explicit state panels.
- UI state coverage includes route loading, ready, partial, empty, error, and
  fallback states.
- Browser CDP desktop/mobile verification is recorded in
  `docs/verification/goal-003-frontend-read-only-dashboard.md`.

## Slice 3 Completion

Completed scope:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-3-game-detail-draw-history-strategy-brief.md`.
- Read-only game detail adapter:
  `apps/web/src/lib/game-detail-data.ts`.
- Dynamic route:
  `apps/web/app/games/[code]/page.tsx`.
- Route loading:
  `apps/web/app/games/[code]/loading.tsx`.
- Read-only API helper now includes:
  - `getReadOnlyGame`
  - existing `getReadOnlyGameDraws`
  - existing `getReadOnlyGameStats`
- Homepage game cards link to:
  - `/games/lotto649`
  - `/games/super-lotto638`
  - `/games/daily-cash`
- Game detail pages render:
  - game display name,
  - game rule summary,
  - latest draw summary,
  - recent draw history table,
  - hot/cold/frequency/missing-period trend summary,
  - non-guarantee, 18+, and responsible-gaming copy.
- Unknown route code renders safe not-found.
- Browser CDP desktop/mobile verification is recorded in
  `docs/verification/goal-003-frontend-read-only-dashboard.md`.

## Slice 4 Completion

Completed scope:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-4-frontend-smoke-e2e-strategy-brief.md`.
- Frontend smoke test harness assessment:
  `docs/frontend/frontend-smoke-test-harness-assessment.md`.
- Minimal Playwright smoke harness:
  - `apps/web/playwright.config.ts`
  - `apps/web/e2e/read-only-dashboard.spec.ts`
- Explicit E2E scripts:
  - `npm run test:e2e -w @taiwan-jackpot-genius/web`
  - `npm run test:e2e:web`
- Route smoke coverage for:
  - `/`
  - `/games/lotto649`
  - `/games/super-lotto638`
  - `/games/daily-cash`
  - `/games/not-a-game`
- Regression assertions for product positioning, game detail links,
  route-section presence, safe not-found behavior, desktop/mobile overflow,
  non-guarantee disclaimer, 18+ reminder, responsible-gaming copy, forbidden
  wording, top-level heading, `main` landmark, accessible links, visible state
  text, and stack-trace absence.

Slice 4 did not complete the full Goal-003 outcome. The following remain future
slices:

- Dedicated draw-history query page with filters or lookup.
- Dedicated trend/statistics exploration page beyond the current aggregate
  section.
- Frontend unit tests.
- CI/browser provisioning for E2E.
- Adding E2E to `codex-check`.
- Charting dependency evaluation, if needed.

## Slice 5 Completion

Completed scope:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-5-draw-history-trend-refinement-strategy-brief.md`.
- Game detail URL query state:
  - `drawLimit=10|20|50`, default `20`.
  - `historyView=detailed|compact`, default `detailed`.
- Game detail route passes the validated draw limit into:
  - `GET /api/games/{code}/draws?limit=...`
- Game detail route renders:
  - draw-history count controls,
  - detailed table mode,
  - compact list mode,
  - safe fallback for invalid query params,
  - historical-only trend labels and `最近 60 期` data-window copy.
- Playwright route smoke coverage now includes draw-history controls,
  count/mode changes, invalid query fallback, mobile control usability, trend
  labels, compliance copy, forbidden wording absence, unknown route safety, and
  desktop/mobile no-horizontal-overflow.
- API consumption plan, frontend smoke assessment, verification evidence,
  project state, WBS, roadmap, and memory are updated.

Slice 5 did not complete the full Goal-003 outcome. The following remain future
slices:

- Dedicated draw-history query/search page with draw-number/date lookup.
- Dedicated trend/statistics exploration page beyond current aggregate
  refinement.
- Frontend unit tests.
- CI/browser provisioning for E2E.
- Adding E2E to `codex-check`.
- Charting dependency evaluation, if needed.

## Slice 6 Completion

Completed scope:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-6-trend-visualization-strategy-brief.md`.
- Reusable game detail trend components:
  - `apps/web/src/components/game-detail/TrendSummaryCards.tsx`
  - `apps/web/src/components/game-detail/StatWindowLabel.tsx`
  - `apps/web/src/components/game-detail/HistoricalNumberBadge.tsx`
  - `apps/web/src/components/game-detail/FrequencyRanking.tsx`
  - `apps/web/src/components/game-detail/GapObservationList.tsx`
- Game detail route now renders summary cards, historical number badges,
  frequency ranking, and missing-period observations from the existing stats
  view model.
- No backend route, API schema, shared TypeScript response shape, or charting
  dependency was added.
- Playwright route smoke coverage now asserts `資料視窗`,
  `資料視窗：最近 60 期`, `出現次數`, `出現率`, historical trend labels, visible
  stats state copy, compliance copy, forbidden wording absence, and mobile
  no-horizontal-overflow.
- API consumption plan and verification evidence are updated.

Slice 6 did not complete the full Goal-003 outcome. The following remain future
slices:

- Dedicated draw-history query/search page with draw-number/date lookup.
- Dedicated trend/statistics exploration page beyond current aggregate
  visualization.
- Chart-data API contract and charting dependency evaluation, if needed.
- Frontend unit tests.
- CI/browser provisioning for E2E.
- Adding E2E to `codex-check`.

## Slice 7 Completion

Completed scope:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-7-draw-history-explorer-strategy-brief.md`.
- Dedicated read-only history adapter:
  `apps/web/src/lib/draw-history-data.ts`.
- Dedicated route:
  `apps/web/app/history/page.tsx`.
- Draw-history explorer components:
  - `apps/web/src/components/draw-history/DrawHistoryControls.tsx`
  - `apps/web/src/components/draw-history/DrawHistoryTable.tsx`
  - `apps/web/src/components/draw-history/DrawHistoryCards.tsx`
  - `apps/web/src/components/draw-history/DrawHistoryStatusPanel.tsx`
  - `apps/web/src/components/draw-history/DrawHistoryNumberSet.tsx`
- URL query state:
  - `game=lotto649|super-lotto638|daily-cash`, default `lotto649`.
  - `limit=10|20|50`, default `20`.
  - `view=compact|detailed`, default `detailed`.
  - sanitized `q`, applied only to currently loaded rows.
- The route consumes only:
  - `GET /api/games/{code}/draws?limit=...`
- Homepage links to `/history`.
- Game detail pages link to `/history?game=<code>`.
- Playwright route smoke coverage now includes `/history`, invalid history
  query fallback, game/limit/view switches, loaded-row filtering, navigation
  links, desktop/mobile no-horizontal-overflow, compliance copy, forbidden
  wording absence, and stack-trace absence.
- API consumption plan, smoke harness assessment, verification evidence,
  project state, WBS, roadmap, and memory are updated.

Slice 7 did not complete the full Goal-003 outcome. The following remain future
slices:

- Draw-number backend lookup.
- Date-range filtering.
- Pagination.
- Full historical search across unloaded rows.
- Dedicated trend/statistics exploration page.
- Chart-data API contract and charting dependency evaluation, if needed.
- Frontend unit tests.
- CI/browser provisioning for E2E.
- Adding E2E to `codex-check`.

## Slice 8 Completion

Completed scope:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-8-trend-statistics-explorer-strategy-brief.md`.
- Dedicated read-only trend/statistics adapter:
  `apps/web/src/lib/trend-explorer-data.ts`.
- Dedicated route:
  `apps/web/app/trends/page.tsx`.
- Trend explorer components:
  - `apps/web/src/components/trends/TrendExplorerControls.tsx`
  - `apps/web/src/components/trends/TrendExplorerSections.tsx`
  - `apps/web/src/components/trends/TrendExplorerStatusPanel.tsx`
- URL query state:
  - `game=lotto649|super-lotto638|daily-cash`, default `lotto649`.
  - `limit=30|60|100`, default `60`.
  - `top=6|8|10`, default `8`.
  - `view=summary|detailed`, default `summary`.
- The route consumes only:
  - `GET /api/games/{code}/stats?limit=...&top=...`
- Homepage links to `/trends`.
- Game detail pages link to `/trends?game=<code>`.
- History explorer links to `/trends?game=<code>`.
- The route reuses lightweight trend visualization components for historical
  summary cards, hot/cold rankings, frequency ranking, and missing-period
  observations.
- Detailed mode adds a route-local main-number statistics table without adding
  charting dependencies.
- Playwright route smoke coverage now includes `/trends`, invalid trends query
  fallback, game/limit/top/view switches, detailed mode, navigation links,
  desktop/mobile no-horizontal-overflow, compliance copy, forbidden wording
  absence, and stack-trace absence.
- API consumption plan, smoke harness assessment, verification evidence,
  project state, WBS, roadmap, and memory are updated.

Slice 8 did not complete the full Goal-003 outcome. The following remain future
slices:

- Draw-number backend lookup.
- Date-range filtering for trend/history views.
- Pagination.
- Full historical search across unloaded rows.
- Chart-data API contract and charting dependency evaluation, if needed.
- Frontend unit tests.
- CI/browser provisioning for E2E.
- Adding E2E to `codex-check`.

## Slice 9 Completion

Completed scope:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-9-seo-accessibility-readiness-strategy-brief.md`.
- Public route metadata:
  - `apps/web/app/layout.tsx`
  - `apps/web/app/page.tsx`
  - `apps/web/app/games/[code]/page.tsx`
  - `apps/web/app/history/page.tsx`
  - `apps/web/app/trends/page.tsx`
- Sitemap and robots:
  - `apps/web/app/sitemap.ts`
  - `apps/web/app/robots.ts`
- Playwright route smoke coverage now includes route titles, meta
  descriptions, visible headings, visible `main` landmark, accessible primary
  navigation, sitemap allow/exclude checks, robots allow/disallow checks,
  invalid query safety, unknown route safety, compliance copy, forbidden
  wording absence, and desktop/mobile no-horizontal-overflow.
- API consumption plan, smoke harness assessment, verification evidence,
  project state, WBS, roadmap, and memory are updated.

Slice 9 did not complete the full Goal-003 outcome. The following remain future
slices:

- Draw-number backend lookup.
- Date-range filtering for trend/history views.
- Pagination.
- Full historical search across unloaded rows.
- Chart-data API contract and charting dependency evaluation, if needed.
- Production canonical URL / `metadataBase` policy.
- Full WCAG audit and keyboard/screen-reader validation.
- Frontend unit tests.
- CI/browser provisioning for E2E.
- Adding E2E to `codex-check`.

Non-goals:

- Do not add mutating user actions.
- Do not add member-only result checking UI unless explicitly added.
- Do not create admin pages.
- Do not add charting dependencies unless the implementation plan justifies them and the user approves dependency impact.
- Do not introduce gambling-hype design or prediction-certainty copy.

Scope:

- Next.js routes and components under `apps/web/app`.
- Frontend smoke tests under `apps/web/e2e`.
- Playwright test config under `apps/web/playwright.config.ts`.
- API client helpers under `apps/web/src/lib`.
- Shared TypeScript response types under `packages/shared` only when API contract changes are necessary.
- Frontend styles under `apps/web/app/globals.css`.
- Documentation, browser verification evidence, WBS state, and task memory.

Forbidden scope:

- Production deploys: forbidden.
- Production DB writes: forbidden.
- Member data export: forbidden.
- External notifications: forbidden.
- Public publishing: forbidden.
- Legal / privacy / responsible-gaming policy edits: forbidden unless separately approved.
- External tool or skill install: forbidden.
- Auth/session redesign: forbidden unless Goal-003 is revised.

Source of truth:

- `AGENTS.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-2-homepage-games-stats.md`
- `docs/frontend-design-foundation.md`
- `docs/information-architecture.md`
- `docs/04-api-contract.md`
- `packages/shared`
- Existing `apps/web/app/page.tsx` homepage implementation.

Required skills:

- `tjg-goal-mode`
- `tjg-strategy-planner`
- `tjg-frontend-design-system`
- `tjg-content-writer` when product-facing Traditional Chinese copy changes.

Acceptance criteria:

- A user can navigate to read-only game detail, draw-history, and trend/statistics views from the existing frontend.
- Views use current API contracts and handle loading, empty, unavailable, and error states without stale or misleading statistics.
- Copy preserves non-guarantee, no ticket sale/agency, no official-affiliation, and 18+ responsible-gaming boundaries.
- Layout fits desktop and mobile without horizontal overflow or text overlap.
- UI maintains trustworthy data-product styling and avoids generic card-wall or gambling-hype treatment.
- Frontend lint, TypeScript type check, build, explicit smoke/E2E, and browser
  verification evidence are recorded.

Verification plan:

- `npm run typecheck -w @taiwan-jackpot-genius/web`
- `npm run lint -w @taiwan-jackpot-genius/web`
- `npm run build -w @taiwan-jackpot-genius/web` when frontend runtime changes are substantial.
- `npm run test:e2e -w @taiwan-jackpot-genius/web` for explicit route smoke
  regression after Slice 4, Slice 5, Slice 6, Slice 7, Slice 8, and Slice 9.
- `.\scripts\codex-check.ps1 -SkipInstall`
- Browser verification for desktop and mobile using the available local browser path.
- Screenshot or DOM assertion evidence under `docs/verification/` or `logs/` as appropriate.

Rubric:

- Primary: `docs/agent/rubrics/frontend-ui-rubric.md`
- Secondary: `docs/agent/rubrics/docs-quality-rubric.md`
- Pass threshold: compliance copy and verification score 4 or above; no dimension below 3.

Iteration policy:

- Max iterations: 3 focused UI implementation loops.
- Max runtime: one Codex work session unless the user enables a longer goal.
- Max diff: keep to read-only routes, shared components, API client, styles, docs, memory, and verification.
- Revise strategy if a new chart library, auth changes, or API shape changes become necessary.

Stop conditions:

- Stop if the existing APIs cannot support the view without backend contract changes.
- Stop if a dependency must be added without approval.
- Stop if browser verification shows layout overlap that cannot be fixed within the goal scope.
- Stop if requested copy implies prediction certainty or lottery outcome improvement.

Human approval gates:

- Adding frontend dependencies.
- Changing public API response shapes.
- Expanding to authenticated member flows or admin UI.
- Publishing or deploying externally.

Progress checkpoints:

- Checkpoint 1: Route and data-flow plan maps each view to existing API contracts.
- Checkpoint 2: UI states implemented and type/lint pass.
- Checkpoint 3: Browser verification and full codex check recorded.

Completion evidence:

- Files changed.
- Frontend checks and browser evidence.
- API contract changes, if any.
- Residual risks and deferred frontend tests.

Current judge decision:

- Slice 1 through Slice 9 are accepted locally with residual risks documented
  in `docs/verification/goal-003-frontend-read-only-dashboard.md`.
  Full Goal-003 remains open.
