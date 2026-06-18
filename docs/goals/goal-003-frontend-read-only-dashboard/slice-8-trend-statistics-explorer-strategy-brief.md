# Goal-003 Slice 8 Trend / Statistics Explorer Strategy Brief

Date: 2026-06-19
Status: Proposed for execution

## Mission

Create a dedicated public read-only `/trends` route for Taiwan Jackpot Genius.
The route lets visitors inspect historical frequency, hot/cold rankings, and
missing-period observations for 大樂透、威力彩、今彩539 using only the existing
public statistics endpoint.

This is a frontend-only public read-only route slice. It does not consume
owner-scoped APIs, does not implement member UI, does not modify backend
routes, does not enable automation, and does not authorize production
deployment.

## Goal Prompt

Goal:

- Add a dedicated `/trends` trend/statistics explorer route with safe URL query
  state, historical-only wording, fallback/error/empty states, navigation links,
  and Playwright route smoke coverage.

Non-goals:

- Do not add member login, member dashboard, recommendation saving, result UI,
  notifications, ML Ranker UI, admin UI, batch checking, remote official
  download UI, scheduled import UI, automation, backend routes, migrations,
  production writes, external tools, or production deployment.

Scope:

- `docs/goals/goal-003-frontend-read-only-dashboard/`
- `apps/web/app/trends/page.tsx`
- `apps/web/src/lib/trend-explorer-data.ts`
- `apps/web/src/components/trends/`
- Existing frontend navigation files under `apps/web/app`
- Existing lightweight game-detail trend components when reusable
- `apps/web/app/globals.css`
- `apps/web/e2e/read-only-dashboard.spec.ts`
- Frontend docs, verification evidence, WBS, roadmap, and memory docs

Verification:

- `npm run typecheck:shared`
- `npm run lint -w @taiwan-jackpot-genius/web`
- `npm run typecheck -w @taiwan-jackpot-genius/web`
- `npm run build -w @taiwan-jackpot-genius/web`
- `npm run test:e2e -w @taiwan-jackpot-genius/web`
- `.\scripts\codex-check.ps1 -SkipInstall`

Rubric:

- `docs/agent/rubrics/frontend-ui-rubric.md`

Stop conditions:

- Stop if the route needs backend behavior changes, undocumented stats query
  params, owner-scoped APIs, auth/session access, migrations, new dependencies,
  external tools, production writes, or predictive lottery wording.

Human gates:

- Explicit approval is required before backend/API contract expansion,
  dependency installation, automation, production deployment, external service
  calls, member/result UI, or legal/privacy/responsible-gaming policy edits.

## Non-goals

- No owner-scoped result APIs:
  - `POST /api/recommendations/{id}/check`
  - `GET /api/recommendations/{id}/result`
- No mutating or authenticated endpoint consumption.
- No member, recommendation, result-checking, notification, ML Ranker, admin,
  import, scheduler, or batch-checking UI.
- No backend behavior changes, routes, schemas, migrations, production DB
  writes, external tools, or deployment configuration.
- No large charting dependency.
- No fake or synthetic chart/stat data.
- No predictive wording, guaranteed-outcome wording, or investment-return
  implication.

## Allowed Files

- `docs/goals/goal-003-frontend-read-only-dashboard/slice-8-trend-statistics-explorer-strategy-brief.md`
- `apps/web/app/trends/page.tsx`
- `apps/web/src/lib/trend-explorer-data.ts`
- `apps/web/src/components/trends/*.tsx`
- `apps/web/src/components/game-detail/*.tsx` only if a small reusable trend
  component adjustment is needed.
- `apps/web/app/page.tsx`
- `apps/web/app/games/[code]/page.tsx`
- `apps/web/app/history/page.tsx`
- `apps/web/app/globals.css`
- `apps/web/e2e/read-only-dashboard.spec.ts`
- `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- `docs/frontend/frontend-smoke-test-harness-assessment.md`
- `docs/verification/goal-003-frontend-read-only-dashboard.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `docs/roadmap/tjg-engineering-development-blueprint.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-2-goal-003-read-only-dashboard.md`
- Optional new route memory under `.agents/memory/tasks/`

## Forbidden Files

- `apps/api/**`
- `apps/api/alembic/**`
- `packages/shared/src/api-schemas.ts`
- `packages/shared/config/lottery-games.json`
- `ml/**`
- `infra/**`
- Deployment or automation configuration
- `.env*` other than documentation-only examples, which are not needed here

## Route Policy

- Add `apps/web/app/trends/page.tsx`.
- Use a Server Component route with `dynamic = "force-dynamic"` to match current
  public dashboard routes.
- The page must be public, read-only, and unauthenticated.
- The route must render safe fallback/error/empty states instead of throwing
  stack traces into UI.
- The page job is exploration and comparison of historical statistics only.

## URL Query / Search-param Policy

Allowed params:

- `game=lotto649|super-lotto638|daily-cash`, default `lotto649`
- `limit=30|60|100`, default `60`
- `top=6|8|10`, default `8`
- `view=summary|detailed`, default `summary`

Invalid params must:

- fall back to safe defaults,
- not crash the page,
- not trigger unsupported API calls,
- not show stack traces,
- show a visible safe-default state when useful.

## API Consumption Policy

Allowed endpoint:

- `GET /api/games/{code}/stats?limit=...&top=...`

Optional public endpoints:

- `GET /api/games`
- `GET /api/games/{code}`

This slice should not need optional public endpoints because game options can be
derived from the versioned shared game config already used by existing frontend
adapters.

Forbidden:

- owner-scoped result APIs,
- mutation endpoints,
- member/admin endpoints,
- auth tokens,
- external service calls,
- unsupported backend query params,
- date-range filtering unless a later API contract slice accepts it.

## Statistics Visualization Policy

- Reuse existing lightweight trend components when practical:
  - `TrendSummaryCards`
  - `FrequencyRanking`
  - `GapObservationList`
  - `HistoricalNumberBadgeList`
  - `StatWindowLabel`
- Add only small route-specific wrappers under `apps/web/src/components/trends/`.
- Do not add a charting dependency.
- Do not fake rankings, bars, counts, rates, dates, or draw counts.
- Show explicit empty/error/fallback states when stats are unavailable.
- Keep visual hierarchy dense, scan-friendly, and trustworthy.

## Historical-only Wording Policy

Required visible concepts:

- `歷史頻率統計`
- `遺漏期數觀察`
- `歷史高頻號`
- `歷史低頻號`
- `最近 60 期` in the default view
- `推薦與統計僅供資料分析與娛樂參考，不保證中獎。`
- 18+ reminder
- responsible-gaming / budget reminder
- no ticket sale, no ticket agency, no official affiliation

Forbidden wording:

- `必中`
- `保證`
- `精準預測`
- `破解`
- `穩賺`
- `補償效應`

Historical hot/cold/frequency/missing-period data must not be described as a
future draw direction, prediction, or advantage.

## Accessibility Policy

- Controls must be links or form controls with clear accessible names.
- Current selections must expose `aria-current="true"` or equivalent visible
  selected state.
- Summary and detailed views must have stable headings and section labels.
- Mobile layout must avoid horizontal overflow.
- State panels must use visible text, not color alone.

## Testing Policy

Extend `apps/web/e2e/read-only-dashboard.spec.ts` with stable route behavior
assertions:

- `/trends` renders.
- Default game/window/top/view render safely.
- Game selector switches supported games.
- `limit=30|60|100` and `top=6|8|10` controls use allowlisted values.
- Summary/detailed view switches.
- Invalid query params fall back safely.
- Frequency, gap, hot/cold, historical-only wording, disclaimer, 18+, and
  responsible-gaming copy are visible or safe fallback states are visible.
- Forbidden wording and stack traces are absent.
- Desktop and mobile have no horizontal overflow.
- Homepage, game detail, and history pages link to `/trends` where implemented.

Do not assert exact live numeric values.

## Validation Commands

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

## Stop Conditions

- Backend route or schema change appears necessary.
- Existing public stats endpoint cannot support `limit`/`top` allowlist.
- A new dependency appears necessary.
- Auth/member/result/admin/notification/automation/deploy work becomes needed.
- Any user-facing copy implies prediction, guarantee, investment return, or
  official endorsement.
- Required frontend checks or `codex-check` cannot run.

## Human Approval Gates

Ask for approval before:

- expanding backend API contracts,
- adding dependencies,
- touching auth/member/result APIs,
- adding migrations,
- enabling automation,
- using external tools or services,
- writing production data,
- starting deployment,
- changing legal/privacy/responsible-gaming policy text.

## Rollback Notes

Rollback is limited to reverting the frontend route, adapter, components, route
links, tests, and docs/memory updates. No backend, database, dependency, or
deployment rollback should be required because this slice must not touch those
areas.

## Verification Evidence Plan

Record in `docs/verification/goal-003-frontend-read-only-dashboard.md`:

- files changed,
- commits,
- `/trends` route behavior,
- query/search-param fallback behavior,
- API consumption boundary,
- visualization components reused/added,
- Playwright tests added,
- validation command results,
- Strategy Self-Review,
- Rubric Judge verdict,
- residual risks,
- confirmation that member UI, result UI, notifications, ML Ranker, backend
  route changes, migrations, automation, production deployment, and external
  tools remain out of scope.
