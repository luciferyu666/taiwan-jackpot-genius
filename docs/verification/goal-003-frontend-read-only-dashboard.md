# Goal-003 Frontend Read-only Dashboard Verification

Status: Slice 1 local verification passed
Date: 2026-06-18
Timezone: Asia/Taipei

## Scope

Goal-003 Slice 1 created the bounded public read-only dashboard app shell and
API consumption plan.

Included:

- Strategy brief for Slice 1.
- Existing frontend workspace assessment.
- Read-only dashboard API consumption plan.
- Public home app shell repositioned as read-only dashboard.
- Read-only API client wrapper for public Games/Stats/Draws candidates.
- API client error payload hardening for FastAPI validation responses.
- Desktop and mobile browser verification.

Excluded:

- Member login/dashboard/result UI expansion.
- Recommendation save UI changes.
- Notifications.
- ML Ranker UI.
- Admin/import/scheduler UI.
- Backend result-checking behavior changes.
- Recommendation generator changes.
- Production deployment.
- Production DB writes.
- External tools or dependencies.

## Implementation Commits

| Commit | Purpose |
| --- | --- |
| `178e852b6e786832e4aab5e710bc494e5f0da298` | Slice 1 strategy brief. |
| `e422f69d3f57f6b04d3817acc01d1bf9b8e99f13` | Frontend app-shell assessment and API consumption plan. |
| `c5c69b06d37904a667711f6973d6aa1d88651b96` | Read-only dashboard app shell and read-only API helper. |
| `c85645271007d079c31063790ba4f2d126cbaa57` | Product-copy polish and mobile wrapping verification fix. |

## Runtime And Dependency Snapshot

| Item | Value |
| --- | --- |
| Node.js | `v22.22.3` |
| npm | `10.9.8` |
| Python | `3.12.10` |
| `package-lock.json` SHA-256 | `785C531F4DAC359EC68A20ED68AC05EF3D09F334EBC858C88F0E55041A4AFEF3` |
| `apps/api/pyproject.toml` SHA-256 | `EED27950B1F5DE41FA3420EE7ADF3E6AABFD891EDA932944AF13686A99861238` |

## Checks Run

| Command | Result |
| --- | --- |
| `npm run typecheck:shared` | Passed |
| `npm run lint -w @taiwan-jackpot-genius/web` | Passed |
| `npm run typecheck -w @taiwan-jackpot-genius/web` | Passed |
| `npm run build -w @taiwan-jackpot-genius/web` | Passed; Next.js build produced `/` and `/dashboard/recommendations`. |
| `git diff --check` | Passed; only Git CRLF conversion warning for `apps/web/app/globals.css`. |
| `rg -n "必中|保證|精準預測|破解|穩賺|補償效應" apps/web -S` | Passed; matches are non-guarantee copy only (`不保證中獎`). |
| `.\scripts\codex-check.ps1 -SkipInstall` | Passed; Ruff, frontend lint, mypy, workspace TypeScript type check, 120 Python tests, 89% total coverage, Alembic dry-run through `20260618_0004_recommendation_results`, Bandit, pip-audit, and node audit gate completed. |

## Browser Verification

Verification used the already built frontend with `next start` on
`http://127.0.0.1:13991` and a temporary Chrome DevTools Protocol session on
port `9225`. Both were stopped after verification.

The existing `http://127.0.0.1:13000` dev server was left running because it
pre-existed this task and was serving a stale dev bundle. It was not used as
final evidence.

### Desktop Viewport

| Metric | Value |
| --- | --- |
| URL | `http://127.0.0.1:13991` |
| Viewport | `1440 x 1200` |
| `window.innerWidth` | `1440` |
| `documentElement.clientWidth` | `1425` |
| `documentElement.scrollWidth` | `1425` |
| `body.scrollWidth` | `1425` |
| Navigation display | `flex` |
| Screenshot | `C:\Users\vince\Downloads\tjg-goal-003-slice-1-cdp-desktop.png` |

Result: no horizontal overflow; three game cards render in a desktop grid.

### Mobile Viewport

| Metric | Value |
| --- | --- |
| URL | `http://127.0.0.1:13991` |
| Viewport | `390 x 1000` |
| `window.innerWidth` | `390` |
| `documentElement.clientWidth` | `390` |
| `documentElement.scrollWidth` | `390` |
| `body.scrollWidth` | `390` |
| Navigation display | `grid` |
| Navigation columns | `181px 181px` |
| Screenshot | `C:\Users\vince\Downloads\tjg-goal-003-slice-1-cdp-mobile.png` |

Result: no horizontal overflow; navigation wraps into two columns; hero text,
status panel, and first card remain within viewport.

Note: local Chrome screenshots render in a dark/high-contrast environment on
this Windows host, but DOM metrics, text content, and responsive layout
assertions were the primary evidence. The repo CSS remains light-oriented and
`color-scheme: only light`.

## API Boundary Evidence

Allowed public read-only helpers:

- `getReadOnlyGames`
- `getReadOnlyGameStats`
- `getReadOnlyGameDraws`

The read-only helper removes any accidental `Authorization` header and uses the
existing GET-only JSON helper. It does not expose member, result-checking,
admin, import, scheduler, notification, or mutation endpoints.

## Product Boundary Evidence

Homepage copy now uses product-facing Traditional Chinese terms:

- `讀取型儀表板`
- `資料服務`
- `資料範圍`
- `資料服務已連線`

It avoids public UI wording such as:

- `GET /api/...`
- `mutation API`
- `owner-scoped`
- `API Base URL`

Required compliance concept is present:

```text
推薦與統計僅供資料分析與娛樂參考，不保證中獎。
```

The app shell also preserves random-draw, no investment return, no ticket sale,
no ticket agency, no Taiwan Lottery affiliation, 18+ and responsible-gaming
copy.

## Residual Risks

- No frontend unit test framework is configured yet.
- No Playwright or E2E test dependency was added in this slice.
- Dedicated game detail, draw-history, trend-analysis, and chart pages remain
  deferred to later Goal-003 slices.
- Existing member recommendation page still exists at
  `/dashboard/recommendations`, but the public app shell no longer promotes it.
- Existing npm moderate Next/PostCSS advisories remain pre-production review
  items under the current high-severity gate. The final `codex-check` run
  reported GHSA-qx2v-qp2m-jg93 for PostCSS through Next.js; the available
  `npm audit fix --force` path is breaking and was not applied in this slice.
