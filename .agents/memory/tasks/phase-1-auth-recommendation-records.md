# Task Memory: Phase 1 Auth Recommendation Records

狀態：Active
最後更新：2026-06-17

## Scope

This memory covers the first WBS-07 / WBS-08 / WBS-11 backend slice for
registration, login, bearer auth, current-user profile, and personalized
recommendation record save/list.

## What Worked

| id | memory | evidence |
| --- | --- | --- |
| `auth-records-001` | Keep guest recommendation generation unchanged and only save records when a valid bearer token is provided. | `apps/api/src/tjg_api/main.py`, `apps/api/tests/test_auth_recommendations.py` |
| `auth-records-002` | Invalid bearer tokens should fail with 401 instead of silently downgrading the request to guest mode. | `apps/api/tests/test_auth_recommendations.py` |
| `auth-records-003` | Store one recommendation row per generated recommendation item, preserving model version, disclaimer, score, explanation, and feature snapshot. | `apps/api/src/tjg_api/persistence/member_repository.py` |
| `auth-records-004` | Require `ageConfirmed` and `termsAccepted` at registration to keep responsible-gaming and terms acceptance visible from the first member slice. | `apps/api/tests/test_auth_recommendations.py` |

## Known Pitfalls

| id | pitfall | mitigation |
| --- | --- | --- |
| `auth-records-pitfall-001` | MVP bearer tokens are signed and expiring but not refreshable or revocable. | Do not call this production-ready auth; add refresh/logout revocation before production. |
| `auth-records-pitfall-002` | The current slice has no email verification, password reset, or production rate limiting. | Keep WBS-07 / WBS-08 auth-hardening work active. |
| `auth-records-pitfall-003` | Same-batch recommendation records can have nondeterministic ordering when timestamps are equal. | Tests should verify saved content, not assume stable order inside one generated batch. |
| `auth-records-pitfall-004` | Recommendation records contain member data and must remain owner-scoped. | Keep `/api/recommendations/me` authenticated and never expose another user's records without an explicit admin/RBAC slice. |

## Task Exit State

- `POST /api/auth/register` exists.
- `POST /api/auth/login` exists.
- `GET /api/me` exists.
- `POST /api/recommendations` saves authenticated member records and leaves guest requests unsaved.
- `GET /api/recommendations/me` lists current member records.
- Password hashes use PBKDF2-HMAC with per-user salts.
- Bearer tokens are HMAC signed with expiration.
- OAuth/SSO, email verification, refresh/logout revocation, password reset, rate limiting, deletion/export, consent history, frontend member pages, and admin RBAC screens are not implemented.

## Next Useful Task Memories

- `phase-1-result-checking.md` after recommendation result checking is implemented.
- `phase-2-member-frontend.md` after member login and recommendation history UI exists.
- `phase-1-auth-hardening.md` after refresh/logout, rate limiting, email verification, and password reset are implemented.
