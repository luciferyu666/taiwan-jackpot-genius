# Recommendation Result Owner-Boundary Test Plan

Status: Implemented for Slice 6 `POST /check` and Slice 7 `GET /result`; still required for future batch/production changes
Goal: Goal-002 Slice 5 planning, Slice 6 and Slice 7 implementation
Last updated: 2026-06-18

## Scope

This plan defines the owner-boundary tests for the owner-scoped recommendation
result-checking API. Slice 6 implemented the local/test `POST /check` endpoint
and its first executable coverage. Slice 7 implemented the local/test
`GET /result` read endpoint and owner-boundary coverage.

Covered draft endpoints:

- `POST /api/recommendations/{recommendation_id}/check`
- `GET /api/recommendations/{recommendation_id}/result`

This plan does not authorize member UI, notifications, batch checking,
Auth/RBAC changes, automation, external tool calls, production release, or
production DB writes.

## Slice 6 Coverage

Implemented test file:

- `apps/api/tests/test_recommendation_result_checking_api.py`

Implemented owner-boundary/API cases:

- Unauthenticated `POST /check` returns `401`.
- Authenticated member can check their own recommendation.
- User A cannot check User B's recommendation; the response is generic `404`
  and no result row is created.
- Operator role cannot use member result checking.
- Wrong-game draw is rejected before persistence.
- Unsupported `gameCode` is rejected before persistence.
- Number override payloads are rejected without echoing submitted numbers.
- Future draw is rejected before persistence.
- Duplicate recommendation/draw result returns `409`.
- Batch checking endpoint remains unavailable.
- Tests use a provided local test session and do not depend on production
  database state.

## Slice 7 Coverage

Implemented read-result owner-boundary/API cases:

- Authenticated member can read their own persisted recommendation result.
- Unauthenticated `GET /result` is rejected.
- User A cannot read User B's result; the response is generic `404` and does
  not leak other-user metadata.
- Result not found returns `404` for the owner.
- Recommendation not found returns generic `404`.
- `GET /result` does not create a result.
- `GET /result` does not recompute result checking.
- `GET /result` does not mutate an existing result.
- Duplicate `POST /check` remains `409`, and the owner can retrieve the
  existing result with `GET /result`.
- Cross-user duplicate probing cannot read another user's existing result.
- Tests use a provided local test session and do not depend on production
  database state.

## Test Fixtures

Future API tests should create:

- User A with role `member`.
- User B with role `member`.
- Optional admin user only if admin behavior is explicitly approved.
- One saved recommendation owned by User A.
- One saved recommendation owned by User B.
- At least one imported draw for the same game as User A's recommendation.
- At least one imported draw for a different game.
- At least one future-dated draw fixture for rejection behavior, if future-draw
  rejection is implemented in the route.
- One existing `recommendation_results` row for duplicate-result behavior.

Tests must use local test database fixtures only. They must not use production
database connections or raw official data dumps.

## Authentication Tests

Implemented for Slice 6 `POST /check` and Slice 7 `GET /result`; extend before
production changes:

| Test | Expected result |
| --- | --- |
| Unauthenticated `POST /check` is rejected. | `401`; no result row is created. |
| Unauthenticated `GET /result` is rejected. | `401`; no result data is returned. |
| Malformed bearer token is rejected. | `401`; no current-user fallback. |
| Expired or invalid bearer token is rejected. | `401`; no current-user fallback. |
| Authenticated member can check only their own recommendation. | Success only for own recommendation. |
| Authenticated member can read only their own result. | Success only for own recommendation result. |

## Authorization Tests

Implemented for Slice 6 `POST /check` and Slice 7 `GET /result`; extend before
admin/service-account policy changes:

| Test | Expected result |
| --- | --- |
| User A cannot check User B's recommendation. | Privacy-first generic `404`, or `403` only if explicitly approved. No result row is created. |
| User A cannot read User B's recommendation result. | Privacy-first generic `404`, or `403` only if explicitly approved. No result data is returned. |
| User A cannot infer whether User B's recommendation exists from response body. | Error detail is generic. |
| Role not allowed for member recommendation results is rejected. | `403`; no result row is created. |
| Admin behavior is not implicitly allowed. | Admin access is deferred until a separate policy and tests exist. |
| Service account behavior is not implicitly allowed. | Service account access is deferred until a separate policy and tests exist. |

Admin policy:

- Deferred. Do not grant admin read/check access in the first implementation
  without a separate admin audit policy.

Service account policy:

- Deferred. Do not add service-account behavior in the first implementation.

## Data Integrity Tests

Implemented for Slice 6 `POST /check` and Slice 7 `GET /result` where
applicable; extend before future batch or production changes:

| Test | Expected result |
| --- | --- |
| Recommendation cannot be checked against a wrong-game draw. | `422`; no result row is created. |
| Recommendation cannot be checked against a future draw. | `422`; no result row is created. |
| Unsupported `gameCode` is rejected. | `400` or `422` per final contract; no result row is created. |
| Supplied `gameCode` must match recommendation and draw. | Mismatch returns `422`; no result row is created. |
| Request body cannot override `mainNumbers`. | `400`; no submitted numbers are echoed. |
| Request body cannot override `specialNumbers` or second-area numbers. | `400`; no submitted numbers are echoed. |
| Draw selector must resolve to one draw. | `404` for missing draw, `422` for ambiguous selector if applicable. |
| Duplicate result for same recommendation/draw follows current policy. | Slice 7 policy remains `409`; no overwrite. |
| Existing result cannot be overwritten without explicit policy. | No update to existing row. |
| Result source is controlled by server-side import/checking policy. | Client cannot choose an arbitrary `resultSource`. |

## Privacy Tests

Covered for the Slice 6 `POST /check` and Slice 7 `GET /result` boundaries
where applicable; extend before future batch, logging, or production changes:

| Test | Expected result |
| --- | --- |
| Cross-user error response does not expose recommendation metadata. | No game, numbers, target draw, score, model version, or timestamps from another user. |
| Cross-user error response does not reveal whether another user's recommendation exists. | Generic message. |
| Result response includes only the current user's recommendation/result. | No `userId`, email, password hash, token data, or other-user fields. |
| Logs do not include bearer token, password, full email, request payload numbers, or other sensitive identifiers. | Captured logs are clean or no sensitive logging is present. |
| Validation errors do not echo submitted number arrays. | Safe field-level message only. |

## Abuse Prevention Tests

Required before production release, and recommended before first API slice where
practical:

| Test | Expected result |
| --- | --- |
| Rapid repeated check requests are rate limited or documented as pre-production risk. | Rate limit behavior or residual risk is recorded. |
| Duplicate `POST /check` cannot create repeated rows. | Unique result policy holds. |
| Batch checking is not exposed through the endpoint. | No bulk request shape accepted. |
| Endpoint produces no notification side effect. | No email, webhook, push, or external call. |
| Endpoint does not trigger remote official-data download. | Only local/imported draw records are used. |

Rate limit policy proposal:

- Minimum pre-production policy: document residual risk if no rate limiter exists.
- Production policy: per-user and per-IP limits for result-checking requests,
  lower limits for failed authentication, and audit visibility for repeated
  cross-user attempts.

## Error-Response Policy Tests

Slice 6 selected and tested one cross-user response policy for `POST /check`;
Slice 7 uses the same policy for `GET /result`:

Preferred policy:

- Return generic `404` for direct-ID cross-user recommendation/result access to
  reduce enumeration risk.

Alternative policy:

- Return `403` for recommendation-not-owned only after explicitly accepting the
  enumeration tradeoff and documenting why.

Tests must assert:

- Status code.
- Generic response body.
- No DB writes for denied requests.
- No sensitive log output.

## Required Test Files

Current implemented test file:

- `apps/api/tests/test_recommendation_result_checking_api.py`

Optional future split if the surface grows:

- `apps/api/tests/test_recommendation_result_owner_boundary.py`

## Pass Criteria For Future API Implementation

The implementation slice cannot pass unless:

- Authentication tests pass.
- Cross-user owner-boundary tests pass.
- Wrong-game and future-draw tests pass.
- Duplicate-result policy tests pass.
- Privacy tests show no other-user metadata exposure.
- Logs do not contain secrets or sensitive member identifiers.
- Full `.\scripts\codex-check.ps1 -SkipInstall` passes or any skipped check has
  a documented reason.
