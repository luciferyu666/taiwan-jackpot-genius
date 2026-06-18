# Goal-002 Slice 8 Strategy Brief: API Polish And Goal-003 Readiness

Status: Active strategy for Slice 8
Date: 2026-06-18

## Mission

Harden the local/test recommendation result-checking API contract before any
Goal-003 frontend work begins.

This slice is backend API polish and readiness only:

- Stabilize successful response and error contracts for
  `POST /api/recommendations/{recommendation_id}/check`.
- Stabilize successful response and error contracts for
  `GET /api/recommendations/{recommendation_id}/result`.
- Add regression coverage for authentication, owner-boundary, lookup,
  validation, duplicate, and read-only side-effect behavior.
- Keep shared TypeScript API types synchronized with the backend contract.
- Create a Goal-003 readiness gate that states whether the backend is stable
  enough for read-only dashboard planning.

This does not authorize production release, member UI, notifications,
automation, external tools, or production database writes.

## Goal Prompt

Goal:

- Complete Goal-002 Slice 8 by hardening local/test result-checking API error
  contracts and documenting the Goal-003 readiness gate.

Non-goals:

- Do not start Goal-003 frontend implementation.
- Do not start Goal-004 quality-gate expansion.
- Do not add member UI, notifications, ML Ranker, batch checking, remote
  official download, scheduled import, Codex automation, production DB writes,
  external tools, recommendation generation changes, production auth hardening,
  or unconfirmed prize rules.
- Do not change duplicate `409 Conflict` policy unless a contract conflict is
  discovered and documented.

Scope:

- Backend API tests and minimal FastAPI error handling if tests expose a
  contract gap.
- Existing Pydantic schemas only if the response contract requires it.
- Shared TypeScript API schema only if the backend response shape changes.
- API contract docs, Goal-003 readiness gate, verification evidence, project
  state, WBS, and memory.

Verification:

- Targeted API, orchestration, persistence, and domain tests.
- `npm run typecheck:shared`.
- Full `.\scripts\codex-check.ps1 -SkipInstall`.

Rubric:

- `docs/agent/rubrics/backend-feature-rubric.md`
- `docs/agent/rubrics/security-review-rubric.md`

Stop conditions:

- Stop if the slice requires frontend code, production auth hardening,
  migration, production DB access, batch checking, notifications, external
  tools, or recommendation generation changes.
- Stop if tests reveal owner-boundary leakage or an API contract conflict that
  requires product/security approval.

Human gates:

- Production release, production DB writes, frontend implementation, batch
  checking, notifications, auth/RBAC hardening, external tool execution,
  dependency changes, migration changes, or duplicate-policy change.

## Current State

- Slice 6 implemented local/test owner-scoped `POST /check`.
- Slice 7 implemented local/test owner-scoped `GET /result`.
- Duplicate `POST /check` returns `409 Conflict`.
- Cross-user direct-ID probing returns generic `404`.
- Existing shared TypeScript response type covers the current
  `RecommendationResultCheckResponse`.
- No member result UI, notification workflow, batch checking, automation,
  production result-checking release, or external tool execution exists.

## Allowed Files

- `docs/goals/goal-002-recommendation-result-checking/slice-8-api-polish-readiness-strategy-brief.md`
- `apps/api/tests/test_recommendation_result_checking_api.py`
- `apps/api/src/tjg_api/main.py`, only for minimal API/error contract fixes.
- `apps/api/src/tjg_api/schemas.py`, only if the API response contract changes.
- `packages/shared/src/api-schemas.ts`, only if backend response shape requires
  a shared type update.
- `packages/shared/src/index.ts`, only if shared exports require sync.
- `docs/api/recommendation-result-checking-api-contract.md`
- `docs/goals/goal-003-frontend-read-only-dashboard/readiness-from-goal-002.md`
- `docs/verification/goal-002-result-checking.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `docs/10-wbs.md`
- `docs/goals/README.md`
- `docs/goals/goal-002-recommendation-result-checking-domain-service.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-1-result-checking.md`

## Forbidden Files

- `apps/web/**`
- `ml/**`
- Remote download, scheduled import, automation, deployment, notification, or
  external tool configuration files.
- Alembic migrations unless a critical bug makes one unavoidable and the
  migration is explicitly justified before implementation.

## API Polish Policy

- Preserve existing endpoint URLs, methods, and successful response shape.
- Preserve camelCase JSON fields.
- Preserve `modelVersion` on result responses.
- Do not expose `userId`, email, feature snapshots, score, tokens, internal SQL
  state, or unrelated member metadata.
- Use existing FastAPI/Pydantic error shape unless a narrow route-level fix is
  required. Do not introduce a broad global error-handler rewrite.

## Error Contract Policy

Document and test the current shape:

- Error responses use FastAPI's existing JSON shape:
  `{"detail": "<safe message>"}` for project-raised `HTTPException`.
- Invalid UUID path/query values may use FastAPI/Pydantic validation details.
- Missing or malformed bearer token returns `401`.
- Disallowed role returns `403`.
- Cross-user recommendation probing returns generic `404 Recommendation not
  found.`
- Missing recommendation returns generic `404 Recommendation not found.`
- Missing draw returns `404 Draw result not found.`
- Missing `drawId` and `drawNo` returns `400`.
- Conflicting `drawId` and `drawNo` returns `422`.
- Wrong-game recommendation/draw mismatch returns `422`.
- Unsupported request `gameCode` returns `400`.
- Duplicate POST result returns `409 Conflict`.
- Owner GET before a result exists returns `404 Recommendation result not
  found.`

## Owner-Boundary Regression Policy

- Resolve the current user before loading recommendation data.
- Load recommendation by `(recommendation_id, current_user.id)` before draw
  lookup, result checking, persistence, or result read.
- Assert cross-user POST and GET return generic `404`.
- Assert cross-user duplicate/result probing does not leak result id, draw
  source, model version, game code, recommendation id, email, or result state.
- Admin/service-account override remains deferred.

## Shared TypeScript Contract Policy

- `RecommendationResultCheckResponse` must match the backend response used by
  both POST and GET.
- `ApiErrorResponse` should document the current project-raised error shape.
- If no shared type changes are needed, record that in verification evidence.
- Do not add frontend code in this slice.

## Goal-003 Readiness Policy

The readiness gate must answer:

- Which backend endpoints are available for read-only dashboard planning.
- Which endpoints remain local/test only.
- Which error states future frontend code must handle.
- Which security boundaries are covered by tests.
- Which production hardening and UX items remain deferred.
- Whether Goal-003 read-only dashboard planning can proceed without starting
  implementation in this slice.

## Tactical Phases

1. Add this strategy brief and commit it.
2. Add API error contract regression tests and confirm failures only when the
   current implementation violates the intended contract.
3. Apply the smallest API/schema/type change needed, if any.
4. Update API contract docs and create the Goal-003 readiness gate.
5. Run targeted tests, shared typecheck, full `codex-check`, and update
   verification/state/memory.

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

- Owner-boundary tests reveal cross-user data leakage.
- API contract needs a breaking response shape change.
- Full verification cannot run.
- Any required work touches forbidden files or requires production DB,
  production auth hardening, frontend code, notification side effects, external
  tools, batch checking, or a new migration.

## Human Approval Gates

- Production deployment or production DB access.
- Migration changes.
- Duplicate policy change from `409 Conflict`.
- New frontend implementation or API client consumption.
- Notifications or external communication.
- Batch checking over member records.
- Auth/RBAC production hardening.
- External tools, third-party skills, plugins, APIs, or dependency changes.

## Rollback Notes

Rollback consists of reverting the Slice 8 strategy brief, API tests, any
minimal route/schema/type changes, API contract/readiness docs, verification
evidence, project state, WBS, and memory updates. No migration or production
data change is planned.

## Verification Evidence Plan

Record in `docs/verification/goal-002-result-checking.md`:

- Slice 8 files changed and commits.
- Error contract regression test status.
- Owner-boundary regression status.
- Shared TypeScript typecheck status.
- API contract status.
- Goal-003 readiness verdict.
- Targeted test results.
- Full `codex-check` result and coverage.
- Migration status: no new migration added in Slice 8.
- Residual risks and forbidden-scope confirmation.
- Rubric Judge verdict.
