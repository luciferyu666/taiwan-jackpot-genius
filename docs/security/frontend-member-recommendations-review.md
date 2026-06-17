# Frontend Member Recommendations Security Review

狀態：Active review note
日期：2026-06-17

## Scope

This review covers the first browser-facing member recommendation records page:

- `/dashboard/recommendations`
- `/member/recommendations` redirect
- login / registration form
- authenticated saved recommendation generation
- current-user recommendation record listing

## Security Decisions

- The frontend uses existing FastAPI bearer auth endpoints and does not add a
  new Next.js API proxy or session system.
- The MVP token is stored in `sessionStorage`, not `localStorage`, so it is
  cleared when the browser tab/session is closed.
- Invalid or expired tokens are cleared from browser session state after a 401
  response from the API.
- Registration keeps age confirmation and terms / non-guarantee acknowledgement
  visible in the UI.
- Recommendation generation requires explicit disclaimer acceptance before the
  authenticated request can save records.
- The recommendation records page calls only `GET /api/recommendations/me`,
  preserving the backend owner-scoped boundary.

## Privacy Decisions

- The page displays only the signed-in user's email, display name, role, and own
  recommendation records.
- The frontend does not log passwords, bearer tokens, emails, or recommendation
  records.
- No export, delete, notification, or admin/member cross-user access is
  implemented in this slice.

## Residual Risks

- Browser bearer-token storage is MVP-only and should not be treated as
  production-ready.
- No refresh token, logout revocation, password reset, email verification, rate
  limiting, account deletion/export, retention policy, or consent-history UI is
  implemented.
- No CSP, anti-XSS hardening policy, or frontend E2E security test exists yet.
- No HttpOnly cookie session or CSRF strategy exists yet.
- Browser verification can validate layout without backend persistence, but full
  login/save/list behavior requires local infrastructure, migrations, and API
  startup.

## Required Follow-Up Before Production

- Decide whether production auth uses a reviewed provider or first-party
  HttpOnly-cookie session architecture.
- Add refresh/logout revocation, password reset, email verification, and rate
  limiting.
- Add account deletion/export and consent-history UI.
- Add CSP and XSS review before rendering user-generated or external content.
- Add frontend/E2E tests for registration, login, save recommendation, list
  records, expired token, and unauthorized access states.
