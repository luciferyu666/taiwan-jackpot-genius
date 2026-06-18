# Goal-003 Slice 1 Strategy Brief: Read-only Dashboard App Shell

Status: Active strategy for Slice 1
Date: 2026-06-18

## Mission

Start Goal-003 after the Goal-002 Slice 8 readiness gate by creating a minimal,
safe, read-only frontend foundation for Taiwan Jackpot Genius.

This slice establishes:

- frontend app shell direction,
- homepage/dashboard skeleton refinement,
- supported-game overview entry points,
- read-only API consumption plan,
- responsible-gaming and non-guarantee copy placement,
- verification evidence for the current frontend workspace.

This is a read-only frontend foundation slice. It does not implement member UI,
does not call owner-scoped result-checking APIs from the public dashboard, does
not send notifications, does not enable automation, and does not authorize
production deployment.

## Goal Prompt

Goal:

- Create Goal-003 Slice 1 read-only dashboard app shell and API consumption
  plan using the existing `apps/web` workspace.

Non-goals:

- No member login UI, member dashboard, recommendation saving UI, notification
  UI, ML Ranker UI, payment/subscription UI, admin UI, batch-checking UI,
  remote official download UI, scheduled import UI, automation, production DB
  writes, production deployment, external tools, backend result-checking
  behavior changes, recommendation generation changes, or gambling-style
  marketing copy.

Scope:

- Existing Next.js App Router frontend under `apps/web`.
- Read-only frontend docs under `docs/frontend`.
- Goal/verification/project-state/WBS/memory docs.
- Shared TypeScript imports only if needed for existing read-only endpoints.

Forbidden scope:

- `apps/api/**`
- `apps/web/app/dashboard/recommendations/**`, unless only documenting that it
  remains out of scope.
- Auth/member flows.
- Owner-scoped result-checking API consumption:
  - `POST /api/recommendations/{id}/check`
  - `GET /api/recommendations/{id}/result`
- Notifications, imports, scheduled jobs, ML ranker, admin UI, production
  deployment, production DB writes, external tools, dependency installation,
  or new frontend test framework setup.

Source of truth:

- `AGENTS.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-2-frontend-scaffold.md`
- `.agents/memory/tasks/phase-2-homepage-games-stats.md`
- `docs/goals/goal-003-frontend-read-only-dashboard.md`
- `docs/goals/goal-003-frontend-read-only-dashboard/readiness-from-goal-002.md`
- `docs/frontend-design-foundation.md`
- existing `apps/web` implementation.

Required skills:

- `tjg-goal-mode`
- `tjg-frontend-design-system`
- `tjg-content-writer`
- `tjg-release-check`
- `tjg-rubric-judge`

Acceptance criteria:

- Strategy brief exists.
- Frontend workspace assessment exists.
- Read-only dashboard API consumption plan exists.
- Public homepage/app shell provides a clear read-only dashboard foundation.
- Supported games are visible:
  - 大樂透
  - 威力彩
  - 今彩539
- Dashboard placeholders or existing snapshot regions cover:
  - latest draws,
  - basic statistics,
  - hot/cold numbers,
  - gap / missing count.
- Non-guarantee disclaimer is visible.
- 18+ / responsible-gaming reminder is visible.
- No forbidden wording is introduced:
  - 必中
  - 保證
  - 精準預測
  - 破解
  - 穩賺
  - 補償效應
- Owner-scoped result-checking APIs are not consumed by the public dashboard.
- Member UI, notifications, ML Ranker, backend behavior changes, automation,
  production deployment, external tools, and production DB writes remain out of
  scope.

## Allowed Files

- `docs/goals/goal-003-frontend-read-only-dashboard/slice-1-app-shell-strategy-brief.md`
- `docs/frontend/frontend-app-shell-assessment.md`
- `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- `apps/web/app/page.tsx`
- `apps/web/app/layout.tsx`, only if metadata or shell copy requires a narrow
  update.
- `apps/web/app/globals.css`, only if minimal shell styling is needed.
- `apps/web/app/components/**`, only for small read-only shell components.
- `apps/web/src/lib/api-client.ts`, only for read-only API client helpers.
- `apps/web/src/lib/env.ts`, only if documenting existing base URL behavior
  requires no new secret/config.
- `docs/verification/goal-003-frontend-read-only-dashboard.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `docs/roadmap/tjg-engineering-development-blueprint.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-2-homepage-games-stats.md`

## Forbidden Files

- `apps/api/**`
- `apps/web/app/dashboard/recommendations/**`
- `apps/web/app/member/**`
- `apps/web/app/api/**`
- `ml/**`
- `infra/**`
- Alembic migrations.
- Notification, automation, scheduler, import, deployment, or external-tool
  configuration files.
- Package/dependency files unless a later explicit approval allows dependency
  changes.

## Frontend Architecture Policy

- Use the existing Next.js App Router workspace.
- Extend the existing homepage/dashboard foundation minimally.
- Keep the first public dashboard read-only.
- Prefer server-component data loading already used by the homepage.
- Do not introduce a new frontend framework, state library, chart library, or
  test stack in this slice.
- Keep components small and tied to the concrete page, not a broad design-system
  abstraction.

## API Consumption Policy

Allowed public/read-only API candidates:

- `GET /api/games`
- `GET /api/games/{code}`
- `GET /api/games/{code}/draws`
- `GET /api/games/{code}/stats`

Not allowed for the public read-only dashboard in this slice:

- `POST /api/recommendations/{id}/check`
- `GET /api/recommendations/{id}/result`
- owner-scoped recommendation APIs,
- member APIs,
- admin APIs,
- import job admin APIs,
- mutation endpoints.

Any endpoint with uncertain frontend readiness must be documented as
`needs API confirmation` in the API consumption plan instead of called from UI.

## Responsible-gaming Copy Policy

- Product-facing copy should use Traditional Chinese.
- The app must not claim guaranteed winnings, predictive certainty, investment
  return, official affiliation, ticket sale, or ticket agency behavior.
- Required visible concept:

```text
推薦與統計僅供資料分析與娛樂參考，不保證中獎。
```

- Include an 18+ and budget reminder in the public dashboard foundation.
- Avoid gambling-hype words and all forbidden wording listed in the Goal Prompt.

## Validation Commands

Run available frontend checks:

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

Add browser or screenshot verification for desktop and mobile if a local
frontend can be served without production services.

## Stop Conditions

- Stop if the existing frontend workspace is unclear or incompatible with the
  planned slice.
- Stop if implementation requires backend changes, owner-scoped APIs, auth UI,
  member UI, notification flow, automation, dependency installation,
  production DB, production deployment, or external tools.
- Stop if copy or design implies winning certainty, official endorsement, ticket
  sale, or gambling-hype positioning.
- Stop if verification cannot run; record the blocker instead of claiming
  completion.

## Human Approval Gates

- Any frontend dependency addition.
- Any backend API contract change.
- Any owner-scoped API consumption.
- Any member/auth/admin UI.
- Any notification, automation, import, scheduler, deployment, or production DB
  action.
- Any public publishing or external connector/tool execution.

## Rollback Notes

Rollback consists of reverting the Slice 1 strategy brief, frontend assessment,
API consumption plan, app-shell changes, verification evidence, project-state,
WBS, roadmap, and memory updates. No migration, backend behavior change,
dependency change, or production data change is planned.

## Verification Evidence Plan

Record in `docs/verification/goal-003-frontend-read-only-dashboard.md`:

- files changed and commits,
- frontend workspace assessment result,
- API consumption plan status,
- app shell status,
- checks run and results,
- TypeScript/lint/build status,
- browser verification or documented gap,
- residual risks,
- rubric judge verdict,
- forbidden-scope confirmation.
