# Recommendation Result Checking API Contract

Status: Local/test API vertical slice implemented
Implementation: `POST /api/recommendations/{recommendation_id}/check` and `GET /api/recommendations/{recommendation_id}/result` implemented for local/test use
Owner-boundary tests: Implemented for `POST /check` and `GET /result`
Error contract tests: Hardened in Goal-002 Slice 8
Last updated: 2026-06-18

## Scope

This document defines the owner-scoped recommendation result-checking API
contract for Goal-002. Slice 5 drafted the contract and owner-boundary plan.
Slice 6 implemented the local/test `POST /check` vertical slice.
Slice 7 implemented the local/test `GET /result` read slice.
Slice 8 hardened the local/test response/error contract before Goal-003
frontend planning.

This document now describes two working local/test HTTP endpoints. It does not
connect to a member UI, does not send notifications, does not enable automation,
does not authorize production release, and does not authorize production
database writes.

## Contract Decisions

- Result checking is historical matching against an imported draw, not
  prediction.
- The check and read endpoints must require bearer authentication.
- The current user must own the recommendation before the application computes,
  reads, or persists any result.
- The endpoint must use the persisted recommendation record as the source of
  selected numbers. Clients must not submit replacement number payloads.
- `recommendation_results` ownership is inherited through
  `recommendation_results.recommendation_id -> recommendations.id ->
  recommendations.user_id`.
- No batch checking is part of this contract.
- No public unauthenticated endpoint is part of this contract.
- No external tool or external data download is part of this contract.

## Endpoint: Check Recommendation Result

```http
POST /api/recommendations/{recommendation_id}/check
Authorization: Bearer <accessToken>
Content-Type: application/json
```

Status: Implemented for local/test use in Goal-002 Slice 6.

### Path Parameters

| Parameter | Type | Required | Rules |
| --- | --- | --- | --- |
| `recommendation_id` | UUID | Yes | Must refer to a saved recommendation owned by the authenticated user. |

### Request Body

Request body is allowed, but only as a draw selector. Number payloads are not
allowed.

At least one of `drawId` or `drawNo` must be supplied unless a later approved
slice explicitly allows using `targetDrawNo` from the saved recommendation.

```json
{
  "drawId": "4f900db4-4cf7-4a1f-b961-2d2b9e86bb3a",
  "drawNo": "113000003",
  "gameCode": "lotto649"
}
```

| Field | Type | Required | Rules |
| --- | --- | --- | --- |
| `drawId` | UUID | Conditional | Preferred draw selector. Must point to an imported draw. |
| `drawNo` | string | Conditional | Alternate draw selector. Must be resolved within the recommendation game. |
| `gameCode` | string | Optional | If supplied, must match the saved recommendation game and selected draw game. Supported canonical values: `lotto649`, `super-lotto638`, `daily-cash`. |

Rejected request body fields:

- `mainNumbers`
- `specialNumbers`
- `secondAreaNumbers`
- `score`
- `strategy`
- `modelVersion`
- `userId`
- any field that attempts to override persisted recommendation content

### Request Validation

- `recommendation_id` must be a valid UUID.
- Bearer token must be present and valid.
- Caller must be active and authorized for member recommendation records.
- Recommendation must exist for the current user.
- Draw must exist and must match the recommendation game.
- Future draws must not be checkable.
- Unsupported `gameCode` must fail before result persistence.
- Cross-game checking must fail.
- Duplicate result for the same `(recommendation_id, draw_id)` must follow the
  duplicate policy below.

### Duplicate / Idempotency Policy

Current Slice 8 policy:

- `POST` is not idempotent by default.
- If a result already exists for `(recommendation_id, draw_id)`, return `409
  Conflict`.
- A future approved slice may change this to idempotent `200 OK` only if tests
  prove that the existing result belongs to the authenticated owner and matches
  the requested draw.

No `Idempotency-Key` header is required for Slice 8. If idempotent behavior is
adopted later, the API contract and tests must be updated first.

### Success Response

```http
201 Created
```

External JSON should use camelCase to match the existing API style. The table
maps required contract fields to response fields.

```json
{
  "id": "fb0ca03a-5ad0-4dbe-af4e-24e8e0eaa001",
  "recommendationId": "f88a36b0-9a53-4f71-85fe-4de76f49d302",
  "drawId": "4f900db4-4cf7-4a1f-b961-2d2b9e86bb3a",
  "gameCode": "lotto649",
  "mainHitCount": 3,
  "specialHit": false,
  "secondAreaHit": false,
  "specialHitCount": 0,
  "prizeTier": "lotto649_ordinary",
  "isWinning": true,
  "matchedMainNumbers": [1, 6, 18],
  "matchedSpecialNumbers": [],
  "resultSource": "official-import-v1",
  "modelVersion": "rules-v0.1.0",
  "checkedAt": "2026-06-18T12:00:00+00:00",
  "createdAt": "2026-06-18T12:00:00+00:00",
  "validationWarnings": []
}
```

| Required contract field | Response field | Source |
| --- | --- | --- |
| `recommendation_id` | `recommendationId` | `recommendations.id` |
| `draw_id` | `drawId` | `lottery_draws.id` |
| `game_code` | `gameCode` | `recommendation_results.game_code` |
| `main_hit_count` | `mainHitCount` | `ResultCheck.main_hit_count` |
| `special_hit` | `specialHit` | `recommendation_results.special_hit` |
| `second_area_hit` | `secondAreaHit` | `recommendation_results.second_area_hit` |
| `prize_tier` | `prizeTier` | `ResultCheck.prize_tier.code` |
| `is_winning` | `isWinning` | `ResultCheck.is_winning` |
| `result_source` | `resultSource` | result import/source policy |
| `checked_at` | `checkedAt` | `recommendation_results.checked_at` |
| `created_at` | `createdAt` | `recommendation_results.created_at` |
| `validation_warnings` | `validationWarnings` | `ResultCheck.validation_warnings` |

Additional audit fields:

- `id`: recommendation result id.
- `specialHitCount`: preserved for games with selected special/second-area
  numbers.
- `matchedMainNumbers`: matched-number audit snapshot.
- `matchedSpecialNumbers`: matched special/second-area audit snapshot.
- `modelVersion`: inherited from the saved recommendation record. This keeps
  result responses traceable even though the local/test result row currently
  inherits model version through the recommendation join.

### Error Response Shape

Project-raised errors use the existing FastAPI `HTTPException` JSON shape:

```json
{
  "detail": "Recommendation not found."
}
```

FastAPI/Pydantic validation errors, such as an invalid UUID in the path or
query string, use the framework validation shape:

```json
{
  "detail": [
    {
      "type": "uuid_parsing",
      "loc": ["path", "recommendation_id"],
      "msg": "Input should be a valid UUID",
      "input": "not-a-uuid"
    }
  ]
}
```

Slice 8 does not add a global error-handler rewrite. Future frontend code must
handle both `detail: string` and `detail: [...]` responses. Shared TypeScript
contracts model both shapes as `ApiErrorResponse` and
`ApiValidationErrorResponse`.

### Error Responses

| Status | Case | External detail policy |
| --- | --- | --- |
| `400` | `drawId` and `drawNo` both missing | `drawId or drawNo is required.` |
| `400` | Unsupported `gameCode` in request body | Safe unsupported-game message from game-rule validation. |
| `400` | Invalid number payload or attempt to override recommendation numbers | Safe field-specific message; do not echo submitted numbers. |
| `401` | Missing, malformed, invalid, or expired bearer token | Generic authentication message. |
| `403` | Authenticated role is not allowed to use member result checking, or a future approved policy chooses explicit owner-denied semantics | Do not include target recommendation metadata. |
| `404` | Recommendation not found for current user | Preferred response for direct-ID cross-user access to reduce enumeration risk. |
| `404` | Draw result not found | Do not expose private recommendation metadata. |
| `404` | Read result does not exist for the current user's recommendation/draw | `Recommendation result not found.` |
| `409` | Result already exists for this recommendation/draw under current duplicate policy | Include no other user's data. |
| `422` | Invalid UUID path/query value | FastAPI/Pydantic validation detail list. |
| `422` | `drawId` and `drawNo` point to different draws | `drawNo does not match drawId.` |
| `422` | Rule mismatch, wrong game draw, future draw, or uncheckable recommendation | Safe reason only; do not expose other-user data. |
| `500` | Unexpected server error | Generic internal error. |

Owner-boundary note:

- Direct-ID cross-user access returns a generic `404` in the current local/test
  implementation for both check and read paths, even though the internal
  classification is an authorization failure. A `403` response for
  "recommendation not owned" may be used only if the project later accepts the
  enumeration tradeoff and adds explicit tests.

## Endpoint: Read Recommendation Result

```http
GET /api/recommendations/{recommendation_id}/result?drawId=<uuid>
Authorization: Bearer <accessToken>
```

Status: Implemented for local/test use in Goal-002 Slice 7.

Purpose:

- Read an existing checked result for the current user's recommendation.
- Avoid recomputing or creating a result.

Query parameters:

| Parameter | Type | Required | Rules |
| --- | --- | --- | --- |
| `drawId` | UUID | Conditional | Preferred draw selector. Must point to an imported draw. |
| `drawNo` | string | Conditional | Alternate selector. Must resolve within the recommendation game. |

At least one of `drawId` or `drawNo` is required.

If both are supplied, they must identify the same draw. This avoids ambiguous
latest-result reads and keeps the first read slice deterministic.

Response shape:

- Same JSON shape as the `POST` success response.
- `200 OK` for an existing result.
- `404` if the recommendation/result is not found for the current user.

GET side-effect policy:

- Must not recompute result checking.
- Must not create a result.
- Must not mutate an existing result.
- Must not send notifications.
- Must not call external tools.

## Security Requirements

- No unauthenticated access.
- No cross-user result checking.
- No owner bypass through `drawId`, `drawNo`, or `gameCode`.
- No batch checking in this slice.
- No public unauthenticated endpoint.
- No external tool calls.
- No production data mutation.
- No response should expose another user's recommendation metadata, draw choice,
  score, model version, feature snapshot, or result state.
- Logs must not include tokens, full emails, submitted payloads, or other
  sensitive member identifiers.

## Slice 6 To Slice 8 Implementation Status

Implemented:

1. `POST /api/recommendations/{recommendation_id}/check` requires bearer
   authentication.
2. The route resolves the saved recommendation by
   `(recommendation_id, current_user.id)` before draw lookup, result checking,
   or result persistence.
3. Direct-ID cross-user access returns generic `404` with no other-user
   recommendation metadata.
4. Duplicate `(recommendation_id, draw_id)` returns `409 Conflict`.
5. Request body fields that attempt to override persisted recommendation
   content are rejected and not echoed.
6. `drawId` and `drawNo` are both supported as selectors; if both are supplied,
   they must refer to the same draw.
7. Future draws and wrong-game draws are rejected before persistence.
8. Response JSON uses camelCase and includes `modelVersion` inherited from the
   saved recommendation record.
9. `GET /api/recommendations/{recommendation_id}/result` requires bearer
   authentication.
10. The read route resolves the saved recommendation by
   `(recommendation_id, current_user.id)` before draw lookup or result read.
11. Direct-ID cross-user read access returns generic `404` with no other-user
   result metadata.
12. `GET /result` requires `drawId` or `drawNo`; if both are supplied, they must
   refer to the same draw.
13. `GET /result` returns the persisted result only and does not recompute,
   create, mutate, notify, or call external tools.
14. Owner can use `GET /result` after duplicate `POST /check` returns `409` to
   retrieve the existing result.
15. Slice 8 regression tests cover invalid recommendation id format,
   recommendation not found, draw not found, missing draw selector,
   `drawId`/`drawNo` conflict, unsupported game code, wrong-game draw mismatch,
   duplicate `409`, owner read before result exists, read-after-duplicate, role
   denial, and cross-user non-enumeration.
16. Shared TypeScript contract includes both project-raised string-detail
   errors and FastAPI validation-detail list errors.

Still deferred:

1. Production release of result checking.
2. Admin/service-account access policies.
3. Batch checking.
4. Member UI and notifications.
5. Production auth/RBAC hardening, rate limiting, and audit logging.
6. Frontend client consumption for these endpoints.

Before production release or frontend consumption:

1. Add or extend owner-boundary API tests for any new behavior.
2. Confirm auth/RBAC readiness again.
3. Future frontend code must handle `401`, `403`, generic `404`,
   draw-not-found `404`, result-not-found `404`, duplicate `409`, and
   validation `422` states.
4. Add frontend client helpers only if the frontend consumes the endpoints.
5. Run the full project check script before claiming implementation complete.

## Out Of Scope

- Member UI.
- Notifications.
- Batch checking.
- Admin review UI.
- Production DB write or production release.
- Remote official data download.
- Scheduled import.
- ML Ranker.
- Recommendation generation changes.
- Auth/RBAC implementation changes.
- Frontend code.
