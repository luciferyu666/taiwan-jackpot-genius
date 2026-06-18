# Goal-003 Slice 6 Strategy Brief: Lightweight Trend Visualization

Status: Planned for implementation
Date: 2026-06-18
Timezone: Asia/Taipei

## Mission

Upgrade the existing public read-only game detail trend section with lightweight,
accessible HTML/CSS visualization components for historical frequency, hot/cold
number groups, and missing-period observations.

## Non-goals

- No backend API contract changes.
- No new charting dependency.
- No fake, seeded, placeholder, or hard-coded trend data.
- No member, auth, owner-scoped recommendation result, notification, admin,
  import, scheduler, ML, production deployment, or production database work.
- No dedicated draw-history query/search page.
- No dedicated trend/statistics exploration page beyond the current game detail
  aggregate section.
- No claim that historical frequency or missing periods predict future draws.

## Context

- Goal-003 Slice 5 completed validated draw-history controls and historical-only
  trend labels on the public game detail routes.
- The existing game detail adapter already exposes `dataWindowLabel`,
  `drawCountLabel`, `latestDrawLabel`, `dateRangeLabel`, hot/cold number groups,
  frequency bars, missing periods, and explicit `ready` / `partial` / `empty` /
  `error` / `fallback` states.
- `rg` found no existing charting package such as Recharts, Chart.js, D3, VisX,
  Nivo, Victory, ECharts, or ApexCharts in the workspace dependency manifests.

## Constraints

- Product copy must use Traditional Chinese and preserve the responsible-gaming
  boundary.
- The required non-guarantee concept must remain visible:

```text
推薦與統計僅供資料分析與娛樂參考，不保證中獎。
```

- Trend UI must explicitly say that the values describe historical imported
  draw data only.
- Visual meaning must not rely only on color; numeric labels and text labels
  must remain visible.
- Empty, error, partial, and fallback states must render without crashes or fake
  values.
- Mobile layout must avoid horizontal overflow.

## Allowed Scope

- `apps/web/src/components/game-detail/*`
- `apps/web/app/games/[code]/page.tsx`
- `apps/web/app/globals.css`
- `apps/web/e2e/read-only-dashboard.spec.ts`
- `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- `docs/verification/goal-003-frontend-read-only-dashboard.md`
- Goal-003, WBS, roadmap, project-state, and memory documents.

## Forbidden Scope

- Backend routes, schemas, migrations, repositories, and services.
- Shared API response shapes unless a compile failure proves a type export is
  needed.
- New npm dependencies.
- Owner-scoped, authenticated, admin, import, scheduler, notification, or
  mutation endpoints.
- External publishing, production deployment, production database writes, and
  external tool or skill installation.

## Tactical Phases

1. Add reusable, server-compatible game detail components:
   - `TrendSummaryCards`
   - `StatWindowLabel`
   - `HistoricalNumberBadge`
   - `FrequencyRanking`
   - `GapObservationList`
2. Wire the existing game detail route to those components without changing
   public API helpers or adapter response shape.
3. Add responsive CSS for summary cards, number badges, frequency rankings, and
   missing-period observations.
4. Extend Playwright route smoke tests to assert visible historical-frequency,
   gap-observation, data-window, disclaimer, forbidden-wording, and mobile
   no-overflow behavior.
5. Update verification, API-consumption, WBS, roadmap, project state, and memory
   documents with Slice 6 evidence and residual risks.

## Validation Plan

Run:

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

Also review:

- no new dependency appears in `package.json` or `package-lock.json`;
- trend copy avoids prediction-certainty wording;
- UI states do not render fake numbers or fake chart data.

## Stop Conditions

- Stop if the desired visualization requires an API shape not available from
  the current public `GET /api/games/{code}/stats` response.
- Stop if a charting dependency becomes necessary.
- Stop if implementation would require client-side mutable state, authenticated
  APIs, member records, or backend changes.
- Stop if the responsive layout cannot avoid horizontal overflow within the
  allowed CSS/component scope.

## Human Approval Gates

- Adding a frontend dependency.
- Changing public API contracts or shared response schemas.
- Expanding to dedicated trend pages, member flows, admin UI, or mutations.
- Publishing, deploying, or writing to production data stores.

## Strategy Revision Gate

Revise this brief before continuing if the current stats view model is
insufficient, if tests expose hidden API contract drift, if a dependency is
required, or if the work expands beyond the game detail aggregate trend section.

## Rubric

Primary rubric: `docs/agent/rubrics/frontend-ui-rubric.md`.

Pass threshold:

- Compliance copy score at least 4.
- Verification score at least 4.
- No dimension below 3.
- No critical failure involving lottery guarantees, prediction certainty,
  cross-user data, fake trend data, or unreviewed external tools.
