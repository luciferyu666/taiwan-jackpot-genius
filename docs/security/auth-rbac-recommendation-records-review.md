# Auth / RBAC / Recommendation Records Security Review

狀態：Active review note
日期：2026-06-17

## Scope

This review covers the first backend vertical slice for:

- `POST /api/auth/register`
- `POST /api/auth/login`
- `GET /api/me`
- authenticated save behavior in `POST /api/recommendations`
- `GET /api/recommendations/me`

## Security Decisions

- Passwords are stored as PBKDF2-HMAC hashes with per-user salts.
- API responses never expose password hashes.
- Bearer tokens are HMAC signed, include user id, role, issue time, expiration,
  and nonce, and require `JWT_SECRET`.
- Registration requires `ageConfirmed: true` and `termsAccepted: true`.
- Guest recommendation generation remains unsaved.
- Authenticated recommendation generation saves records only after bearer token
  verification.
- Invalid bearer tokens return 401 and are not silently downgraded to guest mode.
- `GET /api/recommendations/me` lists only records for the current authenticated
  user.

## Current RBAC Boundary

The first implemented roles are:

- `member`
- `admin`
- `operator`
- `content_reviewer`

Current member endpoints allow `member` and `admin` roles only. No admin
management endpoint is implemented in this slice.

## Residual Risks

- No OAuth / SSO.
- No email verification delivery.
- No refresh tokens or logout token revocation.
- No password reset flow.
- No production rate limiting or abuse throttling.
- No account deletion, data export, retention policy, or full consent history.
- No dedicated secrets scan beyond current repository checks.
- Frontend member UX is now MVP-only and stores bearer tokens in browser
  `sessionStorage`; no production cookie/CSRF strategy, token revocation, CSP
  hardening, or frontend E2E security coverage exists yet.

## Required Follow-Up Before Production

- Add production-grade secrets scan.
- Add rate limiting for register/login/recommendation endpoints.
- Add refresh/logout revocation or adopt a reviewed auth provider.
- Add email verification and password reset.
- Add account deletion/export and retention rules.
- Add audit logging for admin/member-sensitive actions.
- Replace or harden frontend auth storage and complete CSRF/XSS review before
  browser release.
