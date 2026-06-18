# Goal-002 Slice 7 Strategy Brief: Read Result API

Status: Active strategy for Slice 7
Date: 2026-06-18

## Mission

Complete the local/test recommendation result-checking backend slice by adding
read support for persisted recommendation results:

- `POST /api/recommendations/{recommendation_id}/check` computes and persists a
  result.
- `GET /api/recommendations/{recommendation_id}/result` reads an existing
  persisted result.
- Both paths enforce the same owner boundary before result data is read,
  created, or returned.
- Duplicate `POST /check` behavior remains explicit `409 Conflict`.

This is local/test API stabilization only. It does not authorize production
release.

## Goal Prompt

Goal:

- Add the local/test `GET /api/recommendations/{recommendation_id}/result`
  endpoint with owner-boundary tests and duplicate-policy confirmation.

Non-goals:

- No member UI, notifications, ML Ranker, batch checking, remote official data
  download, scheduled import, automation, production auth hardening, production
  release, production DB write, external tools, frontend code, or recommendation
  generation changes.

Scope:

- Backend API tests, FastAPI route, API schemas if strictly needed, shared
  TypeScript API contract if the response shape changes, API docs, verification
  evidence, project state, WBS, and memory.

Verification:

- Targeted API, orchestration, persistence, and domain tests.
- Shared TypeScript typecheck if shared schema changes.
- Full `.\scripts\codex-check.ps1 -SkipInstall`.

Rubric:

- `docs/agent/rubrics/backend-feature-rubric.md`
- `docs/agent/rubrics/security-review-rubric.md`

Stop conditions:

- Stop if implementation requires production DB access, production auth
  hardening, frontend UI, batch job, notification side effect, external tool,
  migration, or a change to recommendation generation.

Human gates:

- Any production release, production DB write, auth/RBAC hardening, frontend
  integration, batch checking, notifications, external tool execution, or
  duplicate policy change away from `409 Conflict`.

## Current State

- Slice 6 implemented local/test
  `POST /api/recommendations/{recommendation_id}/check`.
- Slice 6 owner-boundary tests cover compute-and-persist behavior.
- `RecommendationResultsRepository` can retrieve a result by
  `(recommendation_id, draw_id)`.
- Shared TypeScript types already include the current check response shape.
- `GET /api/recommendations/{recommendation_id}/result` is not implemented.

## Allowed Files

- `docs/goals/goal-002-recommendation-result-checking/slice-7-read-result-api-strategy-brief.md`
- `apps/api/tests/test_recommendation_result_checking_api.py`
- `apps/api/src/tjg_api/main.py`
- `apps/api/src/tjg_api/schemas.py`, only if request/query schema is needed.
- `packages/shared/src/api-schemas.ts` and `packages/shared/src/index.ts`, only
  if the API contract changes.
- `docs/api/recommendation-result-checking-api-contract.md`
- `docs/verification/goal-002-result-checking.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `docs/10-wbs.md`
- `docs/domain-result-checking.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-1-result-checking.md`

## Forbidden Files And Actions

- No `apps/web` changes.
- No ML, backtesting strategy, recommendation generation, data download, or
  scheduling changes.
- No Alembic migration unless a strict blocker is discovered and separately
  justified.
- No production environment, production database, deployment, active automation,
  external tools, external APIs, notifications, or unattended runner.
- No hard-coded unconfirmed prize-tier rules.
- No production auth hardening such as password reset, refresh/revocation,
  audit logging, rate limiting, or JWT secret gate.

## API Read Policy

- `GET /api/recommendations/{recommendation_id}/result` requires bearer auth.
- `drawId` or `drawNo` is required to avoid ambiguous reads.
- If both `drawId` and `drawNo` are supplied, they must identify the same draw.
- The route reads a persisted result only.
- The route must not compute, create, mutate, or notify.
- The response shape matches the existing
  `RecommendationResultCheckResponse` contract.

## Owner-Boundary Policy

- Resolve the current user through existing bearer-token auth.
- Allow only the same local role boundary as member recommendation records.
- Load recommendation by `(recommendation_id, current_user.id)` before reading
  any result.
- Cross-user direct-ID access returns generic `404 Recommendation not found.`
  without metadata leakage.
- Admin/service-account override behavior remains deferred.

## Idempotency / Duplicate-Result Policy

- `POST /check` remains non-idempotent.
- Duplicate `(recommendation_id, draw_id)` returns `409 Conflict`.
- Owner can call `GET /result` after a duplicate POST to retrieve the existing
  persisted result.
- Cross-user duplicate probing must not reveal another user's result or
  recommendation metadata.

## Tactical Phases

1. Add strategy brief and commit it.
2. Add GET /result owner-boundary and duplicate-policy tests; confirm red state
   for the missing route.
3. Implement the smallest FastAPI read route using existing repository and
   response mapper.
4. Run targeted tests, shared typecheck if needed, and full codex check.
5. Update API docs, verification evidence, WBS, project state, and memory.

## Validation Commands

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_result_checking_api.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_result_checking_service.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_results_persistence.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_result_checking.py -q
npm run typecheck:shared
.\scripts\codex-check.ps1 -SkipInstall
```

## Stop Conditions

- Tests show that the chosen duplicate policy conflicts with the current API
  contract.
- GET requires recomputation, mutation, notification, production auth changes,
  a migration, frontend code, batch behavior, or production DB access.
- Cross-user read behavior leaks recommendation id, game code, model version,
  numbers, score, timestamps, or result state.
- Full verification cannot run.

## Rollback Notes

Rollback consists of reverting the Slice 7 strategy brief, API tests, route
changes, docs/state/memory updates, and any shared TypeScript contract changes.
No migration or production data change is planned.

## Verification Evidence Plan

Record in `docs/verification/goal-002-result-checking.md`:

- Slice 7 files changed and commits.
- TDD red evidence.
- Targeted test results.
- Full `codex-check` result and coverage.
- Migration status: no new migration added in Slice 7.
- Shared TypeScript typecheck status.
- Owner-boundary, duplicate-policy, and side-effect conclusions.
- Residual risks and forbidden-scope confirmation.
