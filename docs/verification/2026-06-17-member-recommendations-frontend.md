# Verification Evidence: Member Recommendation Records Frontend

日期：2026-06-17
狀態：Local verification

## Scope

This verification covers the first member recommendation records frontend slice:

- `/dashboard/recommendations`
- `/member/recommendations` redirect
- login / registration UI
- authenticated saved recommendation generation UI
- current-user recommendation records UI
- frontend API JSON helper updates
- responsive layout and non-guarantee copy visibility

## Traceability

| Field | Value |
| --- | --- |
| Source commit before this slice | `ea6ca654bec8c9d228b8fc1c30861671f17ca0a5` |
| Branch | `main` |
| CI run URL | Not available; local-only verification |
| Worktree status during verification | Dirty with WBS-06 member frontend changes |

## Runtime Versions

| Runtime | Version |
| --- | --- |
| Node.js | `v22.22.3` |
| npm | `10.9.8` |
| Python | `3.12.10` |

## Dependency Hashes

| File | SHA-256 |
| --- | --- |
| `package-lock.json` | `785C531F4DAC359EC68A20ED68AC05EF3D09F334EBC858C88F0E55041A4AFEF3` |
| `apps/api/pyproject.toml` | `EED27950B1F5DE41FA3420EE7ADF3E6AABFD891EDA932944AF13686A99861238` |

## Commands Run

| Command | Result |
| --- | --- |
| `npm run typecheck -w @taiwan-jackpot-genius/web` | Passed |
| `npm run lint -w @taiwan-jackpot-genius/web` | Passed |
| `npm run build -w @taiwan-jackpot-genius/web` | Passed; `/dashboard/recommendations` prerendered |
| `.\scripts\codex-check.ps1 -SkipInstall` | Passed; 56 backend tests, 91% total coverage, Alembic dry-run passed |

## Browser Verification

Production frontend server:

```text
http://127.0.0.1:13001
```

Validated:

- Desktop viewport `1280x720`:
  - `/dashboard/recommendations` loaded.
  - H1 `會員推薦紀錄` visible.
  - Login, registration, generate recommendation, and records sections visible.
  - `不保證中獎` copy visible.
  - No horizontal overflow.
- Mobile viewport `390x844`:
  - H1 `會員推薦紀錄` visible.
  - Generate recommendation and records sections visible.
  - `不保證中獎` copy visible.
  - No horizontal overflow.
- Redirect:
  - `GET /member/recommendations` returned `308`.
  - `Location: /dashboard/recommendations`.

## Verification Limits

- Docker Desktop engine was not running:

```text
open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

- Because local PostgreSQL/API could not be started through Docker Compose, a full
  browser E2E flow for register -> login -> save recommendation -> list records
  was not executed in the browser.
- Backend auth/save/list behavior remains covered by `apps/api/tests/test_auth_recommendations.py`.
- Frontend unit/E2E tests are not available yet and remain WBS-14 deferred work.

## Security / Privacy Notes

- Browser bearer-token storage is MVP-only and uses `sessionStorage`.
- No HttpOnly-cookie session, CSRF strategy, CSP hardening, refresh/logout
  revocation, password reset, email verification, or rate limiting exists yet.
- The page calls only current-user endpoints and does not expose cross-user
  recommendation records.

## Residual Risk

- npm audit still reports 2 moderate Next/PostCSS advisories; the high-severity
  gate passes and the suggested automatic fix is not appropriate without
  dependency review.
- Production auth hardening remains required before browser release.
