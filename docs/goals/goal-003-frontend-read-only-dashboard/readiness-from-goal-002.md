# Goal-003 Readiness Gate From Goal-002

Status: Planning gate only
Date: 2026-06-18
Source goal: Goal-002 Recommendation Result Checking Domain Service

## Purpose

This document records whether Goal-002 backend work is stable enough to inform
Goal-003 Frontend Read-only Dashboard planning.

This document does not start Goal-003 implementation. It does not authorize
frontend code, member UI, notification workflow, production result-checking
release, automation, external tools, or production database writes.

## Backend API Readiness

Available backend endpoints for read-only dashboard planning:

- `GET /api/games`
- `GET /api/games/{code}`
- `GET /api/games/{code}/draws`
- `GET /api/games/{code}/stats`
- `GET /api/recommendations/me`
- `GET /api/recommendations/{recommendation_id}/result`

Available backend endpoint that is not read-only:

- `POST /api/recommendations/{recommendation_id}/check`

Local/test only endpoints:

- `POST /api/recommendations/{recommendation_id}/check`
- `GET /api/recommendations/{recommendation_id}/result`

The recommendation result-checking API is stable enough for Goal-003 planning
because Slice 8 now has regression tests for:

- authentication failures,
- role denial,
- owner-boundary generic `404`,
- cross-user result-state non-enumeration,
- invalid recommendation id format,
- recommendation not found,
- draw not found,
- missing draw selector,
- conflicting `drawId` and `drawNo`,
- unsupported `gameCode`,
- wrong-game draw mismatch,
- duplicate `409 Conflict`,
- owner read before result exists,
- read-after-duplicate,
- read-only GET behavior,
- no production database dependency.

It is not yet approved for production release.

## Error States Future Frontend Must Handle

Goal-003 frontend code, if later approved, must handle:

- `401` missing, malformed, invalid, or expired bearer token.
- `403` authenticated role cannot access member result-checking behavior.
- `404 Recommendation not found.` for missing or cross-user recommendation ids.
- `404 Draw result not found.` for missing draw selectors.
- `404 Recommendation result not found.` when an owner asks for a result before
  one exists.
- `409 Conflict` when POST duplicate policy is encountered.
- `422` FastAPI/Pydantic validation details for invalid UUID path/query values.
- `422` safe mismatch messages for draw conflict, wrong-game draw, future draw,
  or uncheckable saved recommendation.

Shared TypeScript contracts now distinguish:

- `ApiErrorResponse` for project-raised `detail: string` errors.
- `ApiValidationErrorResponse` for FastAPI validation `detail: [...]` errors.

## Security Readiness

Covered:

- Owner-boundary tests exist for `POST /check`.
- Owner-boundary tests exist for `GET /result`.
- Cross-user direct-ID probing returns generic `404`.
- Cross-user result-state probing returns the same generic response whether a
  result exists or does not exist.
- Result responses do not include `userId`, email, password, token, score,
  feature snapshot, or other member metadata.

Deferred:

- Production auth hardening.
- JWT secret gate.
- Refresh/logout revocation.
- Password reset and email verification policy.
- Rate limiting.
- Audit logging.
- Account deletion/export.
- Browser/session hardening.
- Admin/service-account result-checking policy.

## Deferred Product And Engineering Items

- Member result UI.
- Notifications.
- Batch checking.
- ML Ranker.
- Remote official data download.
- Scheduled import.
- Production deployment.
- Production database writes.
- External tool execution.
- Frontend result-checking client helpers.

## Gate Verdict

Ready for Goal-003 read-only dashboard planning: **Yes, with conditions**.

Conditions before frontend implementation:

1. Keep Goal-003 limited to read-only dashboard scope unless a separate goal
   expands it.
2. Do not call `POST /check` from frontend unless a later approved slice
   explicitly adds user workflow, UX copy, and owner-boundary tests.
3. Treat result-checking endpoints as local/test only until production auth,
   rate limiting, audit logging, and deployment readiness are approved.
4. Display lottery-result and recommendation content with non-guarantee,
   historical-matching language only.
5. Handle the documented error states without leaking ids, model version,
   result existence, or member data across users.
6. Run frontend typecheck and browser/screenshot verification when Goal-003
   implementation actually starts.

Blockers to production frontend release:

- Production auth hardening remains incomplete.
- Member result UX is not designed or approved.
- Result-checking API is local/test only.
- Notifications and batch checking remain out of scope.
- No production deployment approval exists.
