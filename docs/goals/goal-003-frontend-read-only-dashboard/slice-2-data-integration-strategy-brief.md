# Goal-003 Slice 2 Strategy Brief: Read-only Dashboard Data Integration

Status: Planned for implementation
Date: 2026-06-18
Timezone: Asia/Taipei

## Mission

Wire the existing public read-only dashboard shell to safe public API data and
make each dashboard section explicit about loading, error, and empty states.

This is a read-only frontend data integration slice. It does not consume
owner-scoped APIs, does not implement member UI, does not modify backend routes,
does not enable automation, and does not authorize production deployment.

## Non-goals

- Do not add member login UI, member dashboard, recommendation saving UI, or
  recommendation result UI.
- Do not consume owner-scoped APIs:
  - `POST /api/recommendations/{id}/check`
  - `GET /api/recommendations/{id}/result`
- Do not add notifications, ML Ranker UI, admin UI, batch checking UI, remote
  official download UI, or scheduled import UI.
- Do not modify backend behavior, add backend routes, add migrations, write
  production DB data, enable Codex automation, execute external tools, or add
  production deployment configuration.
- Do not use copy that implies prediction certainty, guaranteed outcomes,
  lottery-system cracking, profit certainty, or compensating-loss effects.

## Allowed Files

- `docs/goals/goal-003-frontend-read-only-dashboard/slice-2-data-integration-strategy-brief.md`
- `apps/web/src/lib/read-only-api.ts`
- `apps/web/src/lib/dashboard-data.ts`
- `apps/web/app/page.tsx`
- `apps/web/app/loading.tsx`, only if route loading copy needs a small
  read-only-dashboard alignment update.
- `apps/web/app/globals.css`
- `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- `docs/verification/goal-003-frontend-read-only-dashboard.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `docs/roadmap/tjg-engineering-development-blueprint.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-2-goal-003-read-only-dashboard.md`

## Forbidden Files

- `apps/api/**`
- `apps/api/alembic/**`
- database migration files
- backend route, service, persistence, auth, recommendation, result-checking,
  import, notification, scheduler, or ML runtime files
- production deployment configuration
- external tool, skill, connector, automation, or loop-runner configuration

## Frontend Data Policy

- Prefer existing public read-only API contracts over local mock data.
- Use fallback game configuration only when the public games endpoint is
  unavailable.
- Never display fake draw numbers, fake frequencies, or fake trend values.
- A single widget failure must not fail the full homepage.
- Empty data must be labeled as empty or waiting for imported data.
- Endpoint names and owner-boundary terminology belong in docs, not the public
  product UI.

## API Consumption Policy

Allowed public endpoints in this slice:

- `GET /api/games`
- `GET /api/games/{code}/stats?limit=...&top=...`
- `GET /api/games/{code}/draws?limit=1`, only for latest draw summary where
  the documented response type remains `LotteryDrawResponse[]`.

Forbidden endpoint categories:

- owner-scoped recommendation result endpoints,
- member recommendation record endpoints,
- auth endpoints,
- admin/import/scheduler endpoints,
- mutation endpoints.

All public helper calls must use the configured API base URL through the
existing client convention and must not attach auth tokens.

## Loading / Error / Empty-state Policy

- Route-level loading is handled by `apps/web/app/loading.tsx`.
- Server-rendered dashboard sections must still show safe fallback content when
  one API call fails.
- Supported games, latest draws, statistics, hot/cold numbers, frequency, and
  missing-period sections must each have an explicit ready, error, empty, or
  unavailable state.
- Error copy must be useful but not leak stack traces or raw internal details.
- Empty-state copy must not imply that missing data means a number is due.

## Responsible-gaming Copy Policy

The dashboard must visibly preserve:

```text
推薦與統計僅供資料分析與娛樂參考，不保證中獎。
```

It must also preserve:

- lottery draws are random,
- historical statistics are not predictions,
- 18+ reminder,
- budget / responsible-gaming reminder,
- no ticket sale,
- no ticket agency,
- no official Taiwan Lottery affiliation.

## Validation Commands

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

Browser verification should cover desktop and mobile layout, no horizontal
overflow, visible disclaimer, visible 18+ reminder, and rendered dashboard
sections with safe data states.

## Stop Conditions

- Stop if a required UI state needs a backend contract change.
- Stop if a new frontend dependency becomes necessary.
- Stop if a section can only be implemented with fake data.
- Stop if owner-scoped APIs or auth/session behavior become necessary.
- Stop if browser verification reveals overlap or horizontal overflow that
  cannot be fixed inside this slice.
- Stop if copy would imply prediction certainty or improved winning outcomes.

## Human Approval Gates

- Adding frontend dependencies.
- Changing public API response shapes.
- Starting member UI, result UI, admin UI, or notification UI.
- Enabling automation, external tools, deployment, or production writes.
- Editing legal, privacy, or responsible-gaming policy beyond preserving
  existing approved concepts.

## Rollback Notes

- Revert the data adapter and homepage changes to return to the Slice 1 shell.
- Keep documentation changes traceable in a separate commit so behavior and
  evidence can be reviewed independently.
- No migration or backend rollback is expected because this slice must not touch
  backend runtime behavior.

## Verification Evidence Plan

Record in `docs/verification/goal-003-frontend-read-only-dashboard.md`:

- Slice 2 changed files and commits.
- API client and dashboard adapter changes.
- Dashboard section data status.
- Loading, error, and empty-state coverage.
- Frontend lint, typecheck, build, shared typecheck, and full codex-check
  results.
- Browser CDP desktop/mobile result if rerun.
- Rubric Judge verdict using `docs/agent/rubrics/frontend-ui-rubric.md`.
- Residual risks, including absent frontend unit/E2E tests if still true.
