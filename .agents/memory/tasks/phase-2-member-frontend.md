# Task Memory: Phase 2 Member Frontend

狀態：Active
最後更新：2026-06-17

## Scope

This memory covers the first frontend slice for member login, saved
recommendation generation, and current-user recommendation record viewing.

## What Worked

| id | memory | evidence |
| --- | --- | --- |
| `member-frontend-001` | Use `/dashboard/recommendations` as the canonical route for member recommendation records, matching the information architecture and core user-flow docs. | `apps/web/app/dashboard/recommendations/page.tsx`, `docs/core-user-flows.md` |
| `member-frontend-002` | Keep the frontend MVP client-side and use the existing FastAPI bearer endpoints directly; do not introduce Next.js API proxy routes before production auth strategy is decided. | `apps/web/app/dashboard/recommendations/member-recommendations-client.tsx` |
| `member-frontend-003` | Store the MVP bearer token in `sessionStorage` instead of `localStorage` so the token is not persisted across browser restarts. | `apps/web/app/dashboard/recommendations/member-recommendations-client.tsx` |
| `member-frontend-004` | Keep recommendation disclaimer acceptance visible before saving member records. | `apps/web/app/dashboard/recommendations/member-recommendations-client.tsx` |

## Known Pitfalls

| id | pitfall | mitigation |
| --- | --- | --- |
| `member-frontend-pitfall-001` | Browser token storage is MVP-only and vulnerable to XSS if the app later renders unsafe content. | Harden auth before production: HttpOnly cookie or reviewed auth provider, CSP, token revocation, and XSS review. |
| `member-frontend-pitfall-002` | The page depends on the backend API and migrated database for full login/save/list behavior. | Browser verification may validate layout without API unless local infra/API/migrations are running. |
| `member-frontend-pitfall-003` | There is no frontend unit/E2E test framework yet. | Use lint, TypeScript, full Codex checks, and browser verification until WBS-14 adds frontend/E2E tests. |

## Task Exit State

- `/dashboard/recommendations` exists.
- `/member/recommendations` redirects to `/dashboard/recommendations`.
- The page supports login, registration with age/terms confirmation, saved recommendation generation, and current-user record listing.
- The homepage navigation includes a member entry.
- Production auth hardening, password reset, refresh/logout revocation, email verification, account deletion/export, result checking, and frontend E2E tests remain future work.
