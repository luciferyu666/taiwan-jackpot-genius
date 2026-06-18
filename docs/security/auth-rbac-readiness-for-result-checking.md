# Auth / RBAC Readiness For Recommendation Result Checking

Status: Assessment plus Slice 6/7 local/test implementation note
Goal: Goal-002 Slice 5 planning, Slice 6 and Slice 7 implementation
Last updated: 2026-06-18

## Scope

This assessment reviews whether the current authentication, user identity,
recommendation ownership, and result persistence model is ready for
owner-scoped recommendation result-checking API work.

Slice 6 implemented the local/test `POST /api/recommendations/{id}/check`
route without changing Auth/RBAC. Slice 7 implemented the local/test
`GET /api/recommendations/{id}/result` route with the same owner boundary.
This document still does not implement
migrations, frontend code, notifications, automation, external tools,
production release, or production database writes.

## Current Auth Layer Status

Current implemented auth capabilities:

- `POST /api/auth/register`
- `POST /api/auth/login`
- `GET /api/me`
- Authenticated save behavior in `POST /api/recommendations`
- `GET /api/recommendations/me`
- PBKDF2-HMAC password hashes with per-user salts.
- HMAC signed bearer tokens with user id, role, issue time, expiration, and
  nonce.
- Active-user lookup through `get_user_by_id`.
- Role validation for `member`, `admin`, `operator`, and `content_reviewer`.

Current auth limitations:

- Local development fallback secret still exists when `JWT_SECRET` is not set.
- No refresh tokens.
- No logout token revocation.
- No password reset.
- No email verification delivery.
- No production rate limiting.
- No dedicated audit log for member-sensitive result-checking actions.
- No account deletion/export/retention policy implementation.
- No production cookie/CSRF strategy for browser usage.

Readiness conclusion:

- The current auth layer is sufficient to design and locally test an
  owner-scoped API contract.
- The current auth layer is sufficient for the Slice 6/7 local/test
  owner-scoped `POST /check` and `GET /result` endpoints when combined with
  route-level owner lookup by `(recommendation_id, current_user.id)`.
- It is not production-ready for a public member result-checking release without
  auth hardening.

## Current User Identity Model Status

`users` currently includes:

- `id`
- `email`
- `password_hash`
- `display_name`
- `role`
- `is_email_verified`
- `is_active`
- age confirmation timestamp
- terms acceptance timestamp
- created/updated timestamps

API-facing user schema excludes password hashes and token secrets.

Readiness conclusion:

- A stable `users.id` exists and can be used as the owner identity.
- Future result-checking routes must resolve current user from bearer token and
  use `users.id` for all recommendation ownership checks.

## Recommendation Ownership Status

`recommendations` currently includes:

- `id`
- `user_id`
- `game_id`
- `target_draw_no`
- `strategy`
- `model_version`
- `numbers`
- `explanation`
- `score`
- `feature_snapshot`
- `disclaimer`
- `disclaimer_accepted`
- `created_at`

Existing member recommendation list behavior filters by:

```text
recommendations.user_id == current_user.id
```

Readiness conclusion:

- Saved recommendation records have an owner field.
- Future result-checking API can enforce owner boundary before invoking
  `RecommendationResultCheckingService`.
- The API must use the saved recommendation numbers, not client-submitted
  numbers.

## Recommendation Result Ownership Status

`recommendation_results` currently includes:

- `recommendation_id`
- `draw_id`
- `game_code`
- hit counts and special/second-area flags
- `prize_tier`
- `is_winning`
- matched-number snapshots
- `result_source`
- `checked_at`
- `created_at`

`recommendation_results` does not store `user_id` directly.

Ownership inheritance:

```text
recommendation_results.recommendation_id
  -> recommendations.id
  -> recommendations.user_id
```

Readiness conclusion:

- Result ownership can be inherited through the recommendation relation.
- Future repository/API queries must join or first resolve the owned
  recommendation before reading or creating result rows.
- Do not add direct `user_id` to `recommendation_results` without a separate
  schema strategy because it would duplicate ownership and introduce
  consistency risk.

## Service Boundary Status

Current services:

- `ResultCheckingService` performs pure deterministic result checking.
- `RecommendationResultsRepository` persists result-checking outputs.
- `RecommendationResultCheckingService` coordinates local check-and-persist
  behavior.

Current gap:

- `RecommendationResultCheckingService` accepts `recommendation_id` and draw
  inputs but does not perform owner checks.
- `RecommendationResultsRepository` validates referenced recommendation/draw
  existence and duplicate result policy but does not enforce user ownership.

Readiness conclusion:

- Owner checking belongs at the future application/API boundary before calling
  the orchestration service.
- Do not add direct persistence coupling to `ResultCheckingService`.
- Future implementation should add an owner-aware application function or route
  helper that loads the recommendation by `(recommendation_id, current_user.id)`.

## Slice 6 And Slice 7 Local/Test API Boundary

Slice 6 and Slice 7 use the existing bearer token and active-user lookup. The
routes allow members and admins through the same local role gate used elsewhere,
but they do not grant an admin owner bypass; the recommendation is still loaded
by current user id. Operator and content-reviewer roles are rejected for member
result checking.

Owner boundary remains an API/application concern:

- Load saved recommendation by `(recommendation_id, current_user.id)`.
- Resolve draw only after ownership is confirmed.
- Use saved recommendation numbers only.
- Persist through `RecommendationResultCheckingService`.
- Read existing persisted results through `RecommendationResultsRepository`.
- Return generic `404` for direct-ID cross-user access.

## Remaining Prerequisites For Production Owner-Scoped API

Required before production release or broader API expansion can be accepted:

- API tests for malformed token and expired/invalid token requests beyond the
  current unauthenticated coverage, if production auth behavior changes.
- API tests for future endpoint or policy expansion.
- Admin/service-account policy if either role should read or check member
  results.
- Safe error-message policy that avoids user enumeration.
- Log-safety check or explicit no-sensitive-logging review.
- Rate-limit residual risk note or implementation plan.

Production prerequisites:

- JWT secret gate; no production fallback secret.
- Refresh/logout revocation or reviewed auth provider.
- Password reset and email verification policy.
- Rate limiting.
- Audit logging for result-checking and denied owner-boundary attempts.
- Account deletion/export/retention design.
- Browser storage, CSRF, and XSS hardening if exposed through frontend.

## Implementation Recommendation

Slice 6 implemented the first local/test owner-scoped `POST /check` route and
Slice 7 implemented the local/test owner-scoped `GET /result` route after
locking:

- Authentication behavior: bearer token required.
- Owner-boundary behavior: lookup by current user's recommendation only.
- Cross-user response status: generic `404`.
- Duplicate result policy: `409 Conflict`.
- Draw selector policy: `drawId` or `drawNo`, with mismatch rejection.
- Future-draw policy: reject before persistence.
- Read policy: `GET /result` requires `drawId` or `drawNo`, reads only persisted
  results, and does not recompute, create, mutate, notify, or call external
  tools.

Production release should remain deferred until auth hardening and abuse
controls are completed.

## Explicit Non-Authorizations

This assessment does not authorize:

- Production release of result-checking APIs.
- Auth/RBAC implementation changes.
- Production database writes.
- Direct `user_id` denormalization into `recommendation_results`.
- Admin override behavior.
- Service account behavior.
- Member UI.
- Notifications.
- Batch checking.
- External tools or remote data downloads.
