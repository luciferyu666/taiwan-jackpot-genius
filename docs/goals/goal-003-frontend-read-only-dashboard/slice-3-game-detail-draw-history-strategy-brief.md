# Goal-003 Slice 3 Strategy Brief: Game Detail / Draw History Read-only Route

Status: Planned for implementation
Date: 2026-06-18
Timezone: Asia/Taipei

## Mission

Create the first public read-only game detail route for the supported MVP games:
大樂透, 威力彩, and 今彩 539.

This slice adds route-level navigation from the homepage into a dedicated game
detail page that shows game rules, latest draw summary, recent draw history, and
basic historical-statistics/trend sections. It is a read-only frontend route
slice. It does not consume owner-scoped APIs, does not implement member UI, does
not modify backend routes, does not enable automation, and does not authorize
production deployment.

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
- Do not add fake draw-history rows, fake charts, fake frequencies, or any copy
  that implies prediction certainty, guaranteed outcomes, system cracking,
  profit certainty, or compensating-loss effects.

## Allowed Files

- `docs/goals/goal-003-frontend-read-only-dashboard/slice-3-game-detail-draw-history-strategy-brief.md`
- `apps/web/src/lib/read-only-api.ts`
- `apps/web/src/lib/game-detail-data.ts`
- `apps/web/app/games/[code]/page.tsx`
- `apps/web/app/games/[code]/loading.tsx`, only if route-specific loading copy
  is useful.
- `apps/web/app/page.tsx`
- `apps/web/app/globals.css`
- `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- `docs/verification/goal-003-frontend-read-only-dashboard.md`
- `docs/goals/goal-003-frontend-read-only-dashboard.md`
- `docs/goals/README.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `docs/10-wbs.md`, only for execution-history alignment.
- `docs/roadmap/tjg-engineering-development-blueprint.md`
- `docs/project-state/*.md`, only for a dated project-state snapshot.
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

## Route Policy

- Route path: `/games/[code]`.
- Supported route codes must come from existing shared/API game config:
  - `lotto649`
  - `super-lotto638`
  - `daily-cash`
- Unknown game codes must render a safe not-found or safe error state.
- Homepage game cards may link to detail routes, but must not add login prompts,
  member flows, recommendation result links, or mutation actions.

## Dynamic Route Policy

- Use the existing Next.js App Router convention.
- Keep the route server-rendered unless a concrete interaction requires client
  JavaScript.
- Use dynamic rendering for fresh local API reads.
- Route-level loading may use `loading.tsx`; server-rendered widgets must still
  show explicit ready, partial, empty, error, or fallback states after data
  resolves.
- One failed API call must not fail the whole page when local fallback config can
  still render the game rule summary.

## API Consumption Policy

Allowed public endpoints in this slice:

- `GET /api/games/{code}`
- `GET /api/games/{code}/draws?limit=20`
- `GET /api/games/{code}/stats?limit=60&top=8`

Allowed support endpoint if needed:

- `GET /api/games`

Forbidden endpoint categories:

- owner-scoped recommendation result endpoints,
- member recommendation record endpoints,
- auth endpoints,
- admin/import/scheduler endpoints,
- mutation endpoints.

All public helper calls must use the configured API base URL through the
existing client convention and must not attach auth tokens.

## Loading / Error / Empty-state Policy

- Use explicit section states for game rules, latest draw, recent draw history,
  and statistics/trends.
- If the game rule endpoint fails, use shared fallback game configuration only
  for the known supported route code.
- If recent draws are empty, show an empty draw-history state rather than fake
  rows.
- If stats are empty or unavailable, show an empty/error/fallback trend state
  rather than fake charts.
- Error copy must be useful but must not expose stack traces or raw internal
  details.
- Empty-state copy must not imply that a missing or delayed number is due.

## Responsible-gaming Copy Policy

Every game detail page must visibly preserve:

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

Forbidden wording:

- `必中`
- `保證`
- `精準預測`
- `破解`
- `穩賺`
- `補償效應`

The only acceptable use of `保證` is inside an explicit non-guarantee phrase
such as `不保證中獎`.

## Validation Commands

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

Browser CDP verification should cover:

- homepage desktop layout,
- homepage mobile layout,
- each supported game detail page on desktop,
- each supported game detail page on mobile,
- unknown game route behavior,
- no horizontal overflow,
- visible disclaimer,
- visible 18+ reminder,
- visible responsible-gaming reminder.

## Stop Conditions

- Stop if a required UI state needs a backend route or API response shape change.
- Stop if a new frontend dependency becomes necessary.
- Stop if a section can only be implemented with fake data.
- Stop if owner-scoped APIs or auth/session behavior become necessary.
- Stop if browser verification reveals overlap or horizontal overflow that
  cannot be fixed inside this slice.
- Stop if copy would imply prediction certainty or improved winning outcomes.
- Stop if full `codex-check` cannot run; record why and do not claim full
  verification.

## Human Approval Gates

- Adding frontend dependencies.
- Changing public API response shapes.
- Starting member UI, result UI, admin UI, recommendation-saving UI, or
  notification UI.
- Enabling automation, external tools, deployment, or production writes.
- Editing legal, privacy, or responsible-gaming policy beyond preserving
  existing approved concepts.

## Rollback Notes

- Revert `apps/web/app/games/[code]/page.tsx`,
  `apps/web/src/lib/game-detail-data.ts`, and homepage link changes to return
  to the Slice 2 homepage-only dashboard.
- Keep documentation/evidence changes separate enough that behavior and
  verification can be reviewed independently.
- No migration or backend rollback is expected because this slice must not touch
  backend runtime behavior.

## Verification Evidence Plan

Record in `docs/verification/goal-003-frontend-read-only-dashboard.md`:

- Slice 3 changed files and commits.
- Route-code mapping.
- API client and game-detail adapter changes.
- Game detail section data status.
- Loading, error, empty, partial, and fallback-state coverage.
- Frontend lint, typecheck, build, shared typecheck, and full codex-check
  results.
- Browser CDP desktop/mobile result.
- Frontend unit/E2E test gap if still true.
- Rubric Judge verdict using `docs/agent/rubrics/frontend-ui-rubric.md`.
- Residual risks.
- Confirmation that member UI, result UI, notifications, ML Ranker, backend
  route changes, migrations, automation, production deployment, and external
  tools remained out of scope.
