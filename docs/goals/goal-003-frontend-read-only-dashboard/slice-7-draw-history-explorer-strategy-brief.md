# Goal-003 Slice 7 Draw History Explorer Strategy Brief

Status: Planned for execution
Date: 2026-06-18
Timezone: Asia/Taipei

## Mission

Create a dedicated public read-only draw history explorer route for Taiwan
Jackpot Genius. The route lets users inspect recent historical draw rows across
the three supported MVP games using existing public read-only endpoints and
safe URL query state.

This is a frontend-only public read-only route slice.

## Non-goals

- Do not add member login UI, member dashboard, or recommendation saving UI.
- Do not add recommendation result UI or result-checking flows.
- Do not consume owner-scoped APIs such as
  `POST /api/recommendations/{id}/check` or
  `GET /api/recommendations/{id}/result`.
- Do not add notifications, ML Ranker UI, admin UI, import UI, scheduler UI, or
  automation.
- Do not modify backend behavior, add backend routes, change shared API
  response shapes, or add database migrations.
- Do not add charting dependencies, fake chart data, or unsupported backend
  search requirements.
- Do not authorize production deployment, production DB writes, external
  publishing, external tool execution, or unattended runners.

## Allowed Files

- `apps/web/app/history/page.tsx`
- `apps/web/app/page.tsx`
- `apps/web/app/games/[code]/page.tsx`
- `apps/web/app/globals.css`
- `apps/web/src/lib/draw-history-data.ts`
- `apps/web/src/components/draw-history/*.tsx`
- `apps/web/e2e/read-only-dashboard.spec.ts`
- Goal-003 frontend docs, verification evidence, WBS/project-state docs, and
  `.agents/memory` project/task memory.

## Forbidden Files

- Backend route handlers, FastAPI services, persistence repositories, database
  migrations, API auth/RBAC code, and recommendation/result-checking domain
  services.
- Production deployment, external tool, scheduler, automation, notification, or
  import pipeline configuration.
- Member-only frontend pages except existing link assertions if needed.

## Route Policy

- Add a public App Router page at `/history`.
- The route must not require authentication.
- The route must use Server Components and existing read-only API helpers where
  practical.
- Unknown or invalid query values must fall back to safe defaults and never
  render stack traces.
- The route must show empty, error, and fallback states instead of fake draw
  rows.

## URL Query / Search-param Policy

Allowlisted query state:

| Param | Allowed values | Default | Behavior |
| --- | --- | --- | --- |
| `game` | `lotto649`, `super-lotto638`, `daily-cash` | `lotto649` | Selects the supported public game code. Invalid values fall back before API calls. |
| `limit` | `10`, `20`, `50` | `20` | Passed to the public draw-history endpoint as `limit`. |
| `view` | `compact`, `detailed` | `detailed` | Frontend presentation only. |
| `q` | sanitized string | empty | Filters currently loaded rows only. |

Do not pass `q`, `view`, unsupported game values, date ranges, or search terms
to the backend. Do not use undocumented backend query params.

## API Consumption Policy

Allowed endpoint:

- `GET /api/games/{code}/draws?limit=...`

Optional existing read-only endpoints:

- `GET /api/games`
- `GET /api/games/{code}`

Forbidden API consumption:

- owner-scoped recommendation result APIs,
- mutation endpoints,
- auth/member endpoints,
- admin/import/scheduler endpoints,
- external services,
- bearer-token or cookie-authenticated calls for this route.

## Client-side Filtering Policy

- Filtering is scoped to the rows already loaded by the current `game` and
  `limit` selection.
- Filterable text may include draw number, date text, main/special number text,
  and source label from the current loaded rows.
- The UI must state `目前篩選的是已載入資料`.
- Date-range search, draw-number backend lookup, pagination, and full historical
  search remain deferred unless a later API contract slice explicitly adds them.

## Responsible-gaming Copy Policy

The route must preserve historical-only framing and visible compliance copy:

- `歷史開獎紀錄`
- `近期開獎資料`
- `目前篩選的是已載入資料`
- `推薦與統計僅供資料分析與娛樂參考，不保證中獎。`
- 18+ reminder.
- Budget / responsible-gaming reminder.
- No ticket sale, ticket agency, official-affiliation, investment-return, or
  prediction-certainty copy.

Forbidden wording remains:

- `必中`
- `保證` except within required non-guarantee wording such as `不保證中獎`
- `精準預測`
- `破解`
- `穩賺`
- `補償效應`

## Testing Policy

Extend `apps/web/e2e/read-only-dashboard.spec.ts` to cover:

- `/history` renders.
- Defaults for game, limit, and view render safely.
- Supported game selector links work.
- Limit selector supports `10`, `20`, and `50`.
- Compact/detailed view selector works.
- Invalid query params fall back safely.
- `q` filtering does not crash and is visibly limited to loaded rows.
- Empty/error/fallback state can render.
- Disclaimer, 18+, and responsible-gaming copy are visible.
- Forbidden wording and stack traces are absent.
- Desktop and mobile layouts have no horizontal overflow.
- Homepage links to `/history`.
- Game detail pages link to `/history?game=<code>`.

Do not assert exact live draw values.

## Validation Commands

Run:

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

If a command cannot run, stop and record the reason before claiming completion.

## Stop Conditions

- Stop if the route requires a backend route or API response shape change.
- Stop if a frontend dependency becomes necessary.
- Stop if a query parameter would need unsupported backend filtering.
- Stop if product copy would imply prediction certainty, official
  endorsement, ticket sale, or investment return.
- Stop if the required full `codex-check` cannot run.

## Human Approval Gates

Explicit approval is required before:

- adding dependencies,
- adding backend routes or migrations,
- changing public API contracts,
- expanding to member/result/admin/auth flows,
- enabling automation or deployment,
- running external tools or publishing externally.

## Rollback Notes

The slice can be rolled back by reverting the route, draw-history adapter,
draw-history components, CSS additions, E2E updates, and documentation/tracking
updates. No backend data or schema rollback should be required because this
slice must remain frontend-only.

## Verification Evidence Plan

Record in `docs/verification/goal-003-frontend-read-only-dashboard.md`:

- commits,
- route status,
- query-state behavior,
- client-side filtering scope,
- API consumption status,
- Playwright tests added,
- frontend lint/typecheck/build results,
- full `codex-check` result,
- residual risks,
- Rubric Judge verdict,
- confirmation that member UI, result UI, notifications, ML Ranker, backend
  route changes, migrations, automation, production deployment, and external
  tools remain out of scope.

## Goal Prompt

Goal: add a public `/history` draw history explorer using existing public
draw-history APIs, safe URL query state, and visible responsible-gaming copy.

Non-goals: backend changes, member/result/admin flows, automation, production
deployment, new dependencies, or unsupported search behavior.

Scope: frontend route, adapter, components, CSS, E2E, docs, WBS/project state,
and memory.

Verification: shared typecheck, web lint/typecheck/build, Playwright E2E, full
`codex-check`, strategy self-review, and frontend UI rubric judge.

Rubric: `docs/agent/rubrics/frontend-ui-rubric.md`, with compliance copy and
verification score 4 or above and no dimension below 3.

Stop conditions: unsupported backend/API requirement, dependency need, unsafe
copy, unavailable required check, or scope pressure toward member/backend
flows.

Human gates: any dependency, backend/API/schema, deployment, automation,
external tool, or member/result/admin expansion.
