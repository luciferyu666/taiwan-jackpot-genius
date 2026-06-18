# Goal-002 Slice 5 Strategy Brief: API Contract And Owner Boundary

Date: 2026-06-18
Status: Active strategy for Slice 5

## Mission

Create a contract-first and security-first planning slice for future
recommendation result-checking API work.

Slice 5 defines the future HTTP API shape, ownership rules, required tests,
auth/RBAC readiness, and approval gates before any route is implemented.

## Non-goals

- Do not start Goal-003 Frontend Read-only Dashboard.
- Do not start Goal-004 Quality Gate Expansion.
- Do not add member UI.
- Do not add notifications.
- Do not add ML Ranker.
- Do not add batch checking implementation.
- Do not add remote official data download.
- Do not add scheduled import.
- Do not enable Codex automation or unattended runner.
- Do not write production DB.
- Do not execute external tools.
- Do not change recommendation generation logic.
- Do not hard-code unconfirmed prize tier rules.
- Do not add a public or owner-scoped API implementation.
- Do not add Auth/RBAC implementation.
- Do not add frontend code.

## Goal Prompt

Goal:
Draft the Goal-002 Slice 5 recommendation result-checking API contract,
owner-boundary test plan, and auth/RBAC readiness assessment.

Non-goals:
No endpoint, route handler, schema class, shared TypeScript type, auth/RBAC
implementation, migration, frontend, notification, automation, external tool, or
production DB write.

Scope:
Documentation under `docs/goals`, `docs/api`, `docs/security`,
`docs/verification`, WBS/project-state docs, and repo-local memory.

Verification:
Run `git diff --check` at minimum. Run `.\scripts\codex-check.ps1 -SkipInstall`
if documentation references or state updates require full repository evidence.

Rubric:
Use `backend-feature-rubric.md` for API contract quality and
`security-review-rubric.md` for owner-boundary and privacy quality.

Stop conditions:
Stop before implementing API routes, auth/RBAC changes, migrations, production
writes, external tools, frontend code, batch jobs, notifications, or automation.

Human gates:
Future owner-scoped endpoint implementation requires explicit approval after
this contract and test plan are reviewed.

## Allowed Files

- `docs/goals/goal-002-recommendation-result-checking/slice-5-api-contract-owner-boundary-strategy-brief.md`
- `docs/api/recommendation-result-checking-api-contract.md`
- `docs/04-api-contract.md`
- `docs/security/recommendation-result-owner-boundary-test-plan.md`
- `docs/security/auth-rbac-readiness-for-result-checking.md`
- `docs/verification/goal-002-result-checking.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `docs/10-wbs.md`
- `docs/goals/README.md`
- `docs/goals/goal-002-recommendation-result-checking-domain-service.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-1-result-checking.md`

## Forbidden Files

- `apps/api/src/tjg_api/main.py`
- `apps/api/src/tjg_api/schemas.py`
- `apps/api/src/tjg_api/domain/auth.py`
- `apps/api/src/tjg_api/persistence/member_repository.py`
- `apps/api/src/tjg_api/persistence/recommendation_results.py`
- `apps/api/alembic/**`
- `packages/shared/**`
- `apps/web/**`
- `scripts/**`
- `.env`, `.env.*`, local database files, raw official data, and secrets files

## API Contract Policy

- Contract status is draft only.
- Implementation status is deferred.
- Owner-boundary tests are required before implementation.
- The preferred endpoint shape is
  `POST /api/recommendations/{recommendation_id}/check`.
- A read endpoint, if later approved, should be
  `GET /api/recommendations/{recommendation_id}/result`.
- The contract must define request, response, error responses, idempotency,
  authentication, authorization, duplicate-result behavior, validation warnings,
  and non-guarantee/result-checking boundaries.
- The contract must not imply the endpoint is available today.

## Owner-Boundary Policy

- All future result-checking API calls must require bearer authentication.
- The current user must own the recommendation before any result is computed,
  read, or persisted.
- Recommendation ownership must be evaluated through
  `recommendations.user_id`.
- `recommendation_results` inherits ownership through
  `recommendation_results.recommendation_id -> recommendations.id`.
- Cross-user requests must not reveal whether the target recommendation exists.
- Admin and service-account behavior remains deferred until a separate policy
  explicitly defines access, audit logging, and abuse controls.
- Batch checking remains deferred.

## Validation Commands

Minimum:

```powershell
git diff --check
```

Preferred full verification:

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

## Stop Conditions

Stop and request a new approved slice before:

- Adding FastAPI routes, Pydantic schemas, or shared TypeScript API types.
- Changing auth token, session, role, or current-user behavior.
- Adding or modifying Alembic migrations.
- Writing production database data.
- Adding batch result checking or scheduled checking.
- Adding notifications or member UI.
- Executing external tools or installing new dependencies.
- Discovering that the existing recommendation ownership model cannot support
  the planned endpoint safely.

## Human Approval Gates

Explicit approval is required before:

- Implementing `POST /api/recommendations/{recommendation_id}/check`.
- Implementing `GET /api/recommendations/{recommendation_id}/result`.
- Changing Auth/RBAC behavior.
- Adding an admin or service-account exception.
- Changing duplicate-result policy from conflict to idempotent return.
- Applying a production migration or production DB write.
- Enabling batch checking, notifications, external integrations, or automation.

## Rollback Notes

Slice 5 is documentation-only. Rollback consists of reverting the Slice 5 docs,
verification evidence, WBS/project-state updates, and memory updates. No runtime
state, database schema, API route, auth behavior, frontend behavior, or external
tooling should require rollback.

## Verification Evidence Plan

Record in `docs/verification/goal-002-result-checking.md`:

- Files created or updated.
- Contract status: draft only.
- Implementation status: deferred.
- Owner-boundary test plan status.
- Auth/RBAC readiness conclusion.
- Commands run and results.
- Migration status: no new migration added in Slice 5.
- Residual risks.
- Rubric Judge verdict.
- Forbidden-scope confirmation.
- Strategy self-review.
