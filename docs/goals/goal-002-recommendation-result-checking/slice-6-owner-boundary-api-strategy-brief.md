# Goal-002 Slice 6 Strategy Brief: Owner-Boundary API

Date: 2026-06-18
Status: Active strategy for Slice 6

## Mission

Add owner-boundary API tests and implement the smallest local/test
recommendation result-checking endpoint using existing FastAPI, auth, database,
domain, persistence, and orchestration patterns.

This slice is security-first:

- Owner-boundary tests must exist before route implementation.
- The route must authenticate the current user through existing bearer-token
  behavior.
- The route must verify recommendation ownership before reading draw details,
  computing a result, or persisting a result.
- If existing auth/RBAC is insufficient, stop and record the blocker instead of
  inventing production auth.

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
- Do not add production auth/RBAC hardening.
- Do not add password reset, refresh tokens, revocation, audit logging, or
  production auth infrastructure.
- Do not add frontend code.

## Goal Prompt

Goal:
Implement local/test owner-scoped recommendation result checking through
`POST /api/recommendations/{recommendation_id}/check`.

Non-goals:
No read endpoint unless separately approved, no member UI, no notifications, no
batch checking, no production auth hardening, no migration, no production DB
write, no external tools, and no recommendation generation changes.

Scope:
Backend API tests, FastAPI route mapping, Pydantic request/response schemas,
local owner-aware query helpers, API docs, verification docs, WBS/project state,
and repo memory.

Forbidden scope:
Production deploys, production DB writes, external notifications, external tool
execution, auth/RBAC hardening beyond existing patterns, frontend code, batch
jobs, and legal/privacy/responsible-gaming policy changes.

Source of truth:
`AGENTS.md`, project memory, result-checking task memory, Slice 5 API contract,
owner-boundary test plan, Auth/RBAC readiness assessment, existing auth tests,
existing result-checking service/persistence tests.

Required skills:
`tjg-goal-mode`, `tjg-strategy-planner`, `tjg-api-tdd`,
`tjg-security-privacy-review`, `tjg-lottery-domain`, `tjg-rubric-judge`, and
`tjg-strategy-self-review`.

Acceptance criteria:
Owner-boundary API tests exist and pass, local/test API endpoint exists, own-user
checks can create a result, cross-user checks and reads are rejected without
enumeration leaks, duplicate checks return the existing repository duplicate
policy, wrong-game and unsupported game-code cases are rejected, future draws are
rejected, no production DB dependency exists, and existing targeted/full checks
pass.

Verification:
Targeted API, service, persistence, and domain tests; full
`.\scripts\codex-check.ps1 -SkipInstall`; migration dry-run evidence; security
and residual-risk notes.

Rubric:
Backend feature rubric and security review rubric. Access control, data
protection, tests, and verification must score 4 or above.

Iteration policy:
Use Red -> Green -> Refactor. Stop after three focused implementation loops if
owner-boundary or auth assumptions fail.

Stop conditions:
Stop if owner lookup cannot be implemented with existing user identity, if
auth/RBAC hardening is required, if a migration becomes necessary, if result
checking requires unconfirmed prize rules, if production data access is needed,
or if scope expands to UI/notifications/batch/automation.

Human approval gates:
Read endpoint implementation, admin/service-account exceptions, idempotent
duplicate policy, production auth hardening, migrations, production DB writes,
batch checking, notifications, frontend work, or production release.

## Allowed Files

- `docs/goals/goal-002-recommendation-result-checking/slice-6-owner-boundary-api-strategy-brief.md`
- `apps/api/tests/test_recommendation_result_checking_api.py`
- `apps/api/src/tjg_api/main.py`
- `apps/api/src/tjg_api/schemas.py`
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
- `docs/domain-result-checking.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-1-result-checking.md`

## Forbidden Files

- `apps/web/**`
- `packages/shared/**`, unless a later explicit contract-sync slice requires it
- `apps/api/alembic/**`
- `apps/api/src/tjg_api/domain/auth.py`
- `apps/api/src/tjg_api/domain/recommendations.py`
- `apps/api/src/tjg_api/domain/result_checking.py`, unless existing tests expose
  a route-only integration issue that cannot be solved at the API layer
- `apps/api/src/tjg_api/services/recommendation_result_checking.py`, unless API
  integration exposes a narrow orchestration bug
- `scripts/**`
- `.env`, `.env.*`, raw official data, local DB files, secrets, and generated
  build/cache output

## API Implementation Policy

- Implement only `POST /api/recommendations/{recommendation_id}/check`.
- Do not implement `GET /api/recommendations/{recommendation_id}/result` in
  Slice 6 unless explicitly approved.
- Use existing bearer-token auth and role helper patterns.
- Use privacy-first `404` for direct-ID cross-user recommendation/result access.
- Use repository duplicate behavior as `409 Conflict`.
- Accept draw selection by `drawId` or `drawNo`.
- Accept optional `gameCode` only as a consistency check against the saved
  recommendation and draw.
- Reject request body number overrides.
- Reject future draws.
- Use saved recommendation numbers as the only recommendation number source.
- Return camelCase API JSON consistent with current schemas.
- Preserve `modelVersion` by reading it from the saved recommendation record.
- Use `RecommendationResultCheckingService` for domain + persistence
  orchestration. Do not implement result-checking rules in the route.

## Owner-Boundary Policy

- Resolve current user first.
- Verify current role is allowed before DB mutation.
- Load the recommendation by `(recommendation_id, current_user.id)` before
  reading draw details or computing a result.
- If the recommendation is missing for the current user, return generic `404`.
- Do not reveal another user's game, numbers, model version, score, target draw,
  result state, or timestamps.
- Admin and service-account behavior remain deferred.

## Auth/RBAC Dependency Policy

- Reuse existing token verification and user lookup.
- Reuse existing `member` / `admin` role helper only to match current local API
  conventions.
- Do not add refresh/revocation, password reset, rate limiting, audit log, OAuth,
  SSO, email verification, or production JWT secret gate in Slice 6.
- Record production auth gaps as residual risks.

## Validation Commands

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_result_checking_api.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_result_checking_service.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_results_persistence.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_result_checking.py -q
.\scripts\codex-check.ps1 -SkipInstall
```

## Stop Conditions

- Existing auth/RBAC cannot safely identify current user and owner.
- Owner-boundary tests cannot be made red/green without inventing production
  auth.
- A new migration appears necessary.
- Cross-user access would expose another user's recommendation or result state.
- The implementation requires frontend, notification, batch, remote download,
  automation, external tool, or production DB scope.
- Full `codex-check` cannot run.

## Human Approval Gates

Explicit approval is required before:

- Implementing the read endpoint.
- Allowing admin or service-account result checking.
- Changing duplicate behavior to idempotent `200`.
- Adding migrations or production DB writes.
- Adding production auth/RBAC hardening.
- Adding member UI, notifications, batch checking, remote download, scheduled
  import, automation, external tools, or frontend code.

## Rollback Notes

Rollback consists of reverting the Slice 6 API tests, FastAPI route/schema
changes, API docs, verification evidence, WBS/project-state updates, and memory
updates. No migration, frontend state, production DB state, external tool state,
notification state, or automation state should require rollback.

## Verification Evidence Plan

Record in `docs/verification/goal-002-result-checking.md`:

- Slice 6 files changed.
- Red test evidence before route implementation.
- Targeted test outputs.
- Full `codex-check` result.
- Coverage summary.
- API endpoint status.
- Auth/RBAC readiness conclusion.
- Migration status: no new migration added in Slice 6.
- Residual risks.
- Rubric Judge verdict.
- Forbidden-scope confirmation.
- Strategy Self-Review.
