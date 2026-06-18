# Recommendation Result Owner-Boundary Test Plan

Status: Required before API implementation
Goal: Goal-002 Slice 5
Last updated: 2026-06-18

## Scope

This plan defines the tests that must exist before implementing the future
owner-scoped recommendation result-checking API.

Covered draft endpoints:

- `POST /api/recommendations/{recommendation_id}/check`
- `GET /api/recommendations/{recommendation_id}/result`

This plan does not implement the endpoints, member UI, notifications, batch
checking, Auth/RBAC changes, automation, external tool calls, or production DB
writes.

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

Required before API implementation:

| Test | Expected result |
| --- | --- |
| Unauthenticated `POST /check` is rejected. | `401`; no result row is created. |
| Unauthenticated `GET /result` is rejected. | `401`; no result data is returned. |
| Malformed bearer token is rejected. | `401`; no current-user fallback. |
| Expired or invalid bearer token is rejected. | `401`; no current-user fallback. |
| Authenticated member can check only their own recommendation. | Success only for own recommendation. |
| Authenticated member can read only their own result. | Success only for own recommendation result. |

## Authorization Tests

Required before API implementation:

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

Required before API implementation:

| Test | Expected result |
| --- | --- |
| Recommendation cannot be checked against a wrong-game draw. | `422`; no result row is created. |
| Recommendation cannot be checked against a future draw. | `422`; no result row is created. |
| Unsupported `gameCode` is rejected. | `400` or `422` per final contract; no result row is created. |
| Supplied `gameCode` must match recommendation and draw. | Mismatch returns `422`; no result row is created. |
| Request body cannot override `mainNumbers`. | `400`; no submitted numbers are echoed. |
| Request body cannot override `specialNumbers` or second-area numbers. | `400`; no submitted numbers are echoed. |
| Draw selector must resolve to one draw. | `404` for missing draw, `422` for ambiguous selector if applicable. |
| Duplicate result for same recommendation/draw follows final policy. | Draft default `409`; no overwrite. |
| Existing result cannot be overwritten without explicit policy. | No update to existing row. |
| Result source is controlled by server-side import/checking policy. | Client cannot choose an arbitrary `resultSource`. |

## Privacy Tests

Required before API implementation:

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

Before implementation, choose and test one final cross-user response policy:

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

Suggested future test files:

- `apps/api/tests/test_recommendation_result_checking_api.py`
- `apps/api/tests/test_recommendation_result_owner_boundary.py`

Do not add these files until the API implementation slice begins, unless a
future contract-first TDD slice explicitly asks for failing tests.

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
