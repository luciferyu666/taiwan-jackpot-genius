# Goal-003 Slice 5 Strategy Brief: Draw History Controls And Trend Refinement

Status: Planned for implementation
Date: 2026-06-18
Timezone: Asia/Taipei

## Goal

Refine the existing public read-only game detail routes by adding safe draw-history
display controls and clearer historical-statistics trend copy.

## Non-goals

- No backend API contract changes.
- No member, auth, owner-scoped recommendation result, notification, admin,
  import, scheduler, ML, or production deployment work.
- No charting dependency.
- No fake or hard-coded chart data.
- No date-range, draw-number, or free-text search UI in this slice.

## Scope

- `apps/web/app/games/[code]/page.tsx`
- `apps/web/src/lib/game-detail-data.ts`
- `apps/web/src/lib/read-only-api.ts` only if the current read-only query helper
  needs narrowing or typed documentation.
- `apps/web/app/globals.css`
- `apps/web/e2e/read-only-dashboard.spec.ts`
- Goal-003, frontend, verification, WBS, roadmap, and memory documentation.

## Source Of Truth

- `AGENTS.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-2-goal-003-read-only-dashboard.md`
- `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- `docs/verification/goal-003-frontend-read-only-dashboard.md`
- `packages/shared/src/api-schemas.ts`
- Existing public FastAPI endpoints:
  - `GET /api/games/{code}`
  - `GET /api/games/{code}/draws`
  - `GET /api/games/{code}/stats`

## API Boundary

The current draw-history endpoint supports `drawNo`, `dateFrom`, `dateTo`, and
`limit`. Slice 5 will use only `limit` for the visible draw-history count
control because the requested UI is a display-control slice, not a query/search
page.

Deferred:

- draw-number lookup UI,
- date-range filtering UI,
- dedicated draw-history query/search page,
- trend chart or time-series exploration page.

## Implementation Approach

1. Add typed, validated frontend query-state helpers for:
   - `drawLimit`: `10`, `20`, `50`; default `20`.
   - `historyView`: `detailed`, `compact`; default `detailed`.
2. Pass the validated limit into `getReadOnlyGameDraws(code, { limit })`.
3. Render draw-history controls as accessible links so the route remains a
   Server Component and no mutation or client-side data fetching is introduced.
4. Render detailed mode as the existing table and compact mode as a compact
   read-only draw list using the same loaded rows.
5. Refine trend labels to emphasize historical data only:
   - `歷史頻率統計`
   - `遺漏期數觀察`
   - `歷史高頻號`
   - `歷史低頻號`
   - `最近 60 期`
6. Preserve fallback, empty, partial, and error states for each section.

## Acceptance Criteria

- Known game detail routes render draw-history count controls for 10, 20, and
  50 rows.
- Known game detail routes render display-mode controls for detailed and compact
  modes.
- Invalid query params fall back to safe defaults without a crash.
- The visible trend section describes only historical frequency, missing
  periods, and current imported-data windows.
- The required disclaimer concept remains visible:

```text
推薦與統計僅供資料分析與娛樂參考，不保證中獎。
```

- Playwright smoke tests cover controls, invalid params, mobile usability,
  trend labels, safe unknown route, compliance copy, and forbidden wording.
- No public UI implies prediction certainty, guaranteed results, investment
  return, ticket sale, ticket agency, or official Taiwan Lottery affiliation.

## Verification

Run:

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

Optional browser/CDP verification can be skipped when Playwright smoke covers
desktop/mobile route behavior and there is no visual ambiguity after the build.

## Rubric

Primary rubric: `docs/agent/rubrics/frontend-ui-rubric.md`.

Pass threshold:

- Compliance copy score at least 4.
- Verification score at least 4.
- No dimension below 3.
- No critical failure around lottery guarantees, prediction certainty,
  cross-user data, or unreviewed external tools.

## Stop Conditions

- Stop if implementing the requested controls requires backend query semantics
  beyond the current read-only API contract.
- Stop if a charting dependency becomes necessary.
- Stop if a member or owner-scoped API call appears necessary.
- Stop if the UI cannot remain responsive without broader layout redesign.
