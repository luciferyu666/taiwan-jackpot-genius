# Goal-003 Frontend Read-only Dashboard Verification

Status: Slice 3 local verification passed
Date: 2026-06-18
Timezone: Asia/Taipei

## Scope

Goal-003 Slice 1 created the bounded public read-only dashboard app shell and
API consumption plan. Goal-003 Slice 2 wires that shell to public read-only API
data and adds explicit loading, error, empty, partial, and fallback states.
Goal-003 Slice 3 adds the first dedicated read-only game detail route with game
rules, latest draw, recent draw history, and basic trend/stat sections.

Included:

- Strategy brief for Slice 1.
- Existing frontend workspace assessment.
- Read-only dashboard API consumption plan.
- Public home app shell repositioned as read-only dashboard.
- Read-only API client wrapper for public Games/Stats/Draws candidates.
- API client error payload hardening for FastAPI validation responses.
- Dashboard data adapter at `apps/web/src/lib/dashboard-data.ts`.
- Game detail data adapter at `apps/web/src/lib/game-detail-data.ts`.
- Homepage overview stats, latest draw summaries, per-game data cards, and
  state panels backed by public read-only API responses.
- Homepage game cards link to read-only game detail routes.
- `/games/[code]` route renders known games and safe not-found for unknown
  codes.
- Game detail route consumes public game rule, draws, and stats endpoints only.
- Route-level loading copy aligned to the read-only dashboard.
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
| `fc13c53ad9f6b2dc915b5c80ef688d8049a755c5` | Slice 2 data-integration strategy brief. |
| `ae58189ab194d0f08ac8c70d3e986b05a5b496b2` | Read-only dashboard data adapter and UI states. |
| `76b9b4cd38ebd618db8f303efbe5274937ee379d` | Slice 3 game detail / draw-history strategy brief. |
| `7a951db5946e8421a05f1693737ee09fc1bb6d64` | Read-only game detail route, data adapter, homepage links, and route loading. |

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
| `npm run build -w @taiwan-jackpot-genius/web` | Passed; Next.js build produced `/`, `/dashboard/recommendations`, and dynamic `/games/[code]`. |
| `git diff --check` | Passed; only Git CRLF conversion warning for `apps/web/app/globals.css`. |
| `rg -n "必中|保證|精準預測|破解|穩賺|補償效應" apps/web -S` | Passed; matches are non-guarantee copy only (`不保證中獎`). |
| Browser CDP desktop/mobile verification | Passed for Slice 3; details below. |
| `.\scripts\codex-check.ps1 -SkipInstall` | Passed; Ruff, frontend lint, mypy, workspace TypeScript type check, 120 Python tests, 89% total coverage, Alembic dry-run through `20260618_0004_recommendation_results`, Bandit, pip-audit, and node audit high-severity gate completed. Existing npm moderate PostCSS advisory remains a tracked residual risk. |

## Slice 2 Dashboard Data Status

| Section | API data | State coverage | Slice 2 status |
| --- | --- | --- | --- |
| Supported games | `GET /api/games` | route loading, ready, empty, fallback/error | Implemented |
| Overview stats | games + per-game stats/draws view models | ready, partial, empty, fallback | Implemented |
| Latest draw summaries | `GET /api/games/{code}/draws?limit=1`, stats latest period/date as partial fallback | ready, partial, empty, error | Implemented on homepage |
| Basic stats | `GET /api/games/{code}/stats?limit=30&top=6` | ready, empty, per-card error/fallback | Implemented |
| Hot/cold numbers | `GameStatsResponse.pools` | ready, empty, per-card error/fallback | Implemented |
| Frequency | `NumberFrequencyResponse.hitRate/hitCount` | ready, empty, per-card error/fallback | Implemented |
| Missing periods | `NumberFrequencyResponse.missingPeriods` | ready, empty, per-card error/fallback | Implemented |
| Dedicated game/detail/history/trend pages | Existing public endpoints are candidates | Deferred | Not implemented |

## Slice 2 UI State Coverage

- Route-level loading state:
  `apps/web/app/loading.tsx`.
- API/network failure fallback:
  `loadHomeDashboardData()` falls back to shared game config and hides stale
  statistics.
- Empty games response:
  homepage renders a supported-games empty state rather than fake cards.
- Per-game stats failure:
  each card renders a state panel and does not display stale rankings.
- Latest draw missing/error:
  latest draw cards show only confirmed period/date from stats, or an explicit
  state message without fake numbers.
- Empty hot/cold/frequency/missing arrays:
  inline state messages render instead of empty visual components.

## Slice 3 Game Detail Route Status

Route-code mapping:

| Route | Game | Shared/API code | Status |
| --- | --- | --- | --- |
| `/games/lotto649` | 大樂透 | `lotto649` | Implemented and browser verified |
| `/games/super-lotto638` | 威力彩 | `super-lotto638` | Implemented and browser verified |
| `/games/daily-cash` | 今彩 539 | `daily-cash` | Implemented and browser verified |
| `/games/not-a-game` | unsupported | not applicable | Safe global not-found rendered and browser verified |

Slice 3 public API consumption:

- `GET /api/games/{code}`
- `GET /api/games/{code}/draws?limit=20`
- `GET /api/games/{code}/stats?limit=60&top=8`

Slice 3 changed frontend files:

- `apps/web/src/lib/read-only-api.ts`
- `apps/web/src/lib/game-detail-data.ts`
- `apps/web/app/games/[code]/page.tsx`
- `apps/web/app/games/[code]/loading.tsx`
- `apps/web/app/page.tsx`
- `apps/web/app/globals.css`

## Slice 3 UI State Coverage

- Route-level loading state:
  `apps/web/app/games/[code]/loading.tsx`.
- Unknown game code:
  `notFound()` renders the global safe 404 page.
- Game rule API failure:
  known route codes fall back only to shared game configuration and show
  `fallback` state.
- Latest draw:
  uses recent draw rows when available; otherwise uses stats latest
  period/date as `partial`, or explicit `empty` / `error` state.
- Recent draw history:
  renders a table when rows exist; otherwise renders `empty` or `error` state.
- Trend/stat section:
  renders draw count, date range, hot/cold numbers, frequency bars, and
  missing periods from stats; otherwise renders explicit `empty`, `partial`, or
  `error` state.
- No section displays fake draw rows, fake number balls, fake chart data, or
  stale values when the source data is unavailable.

## Browser Verification

Slice 1 verification used the already built frontend with `next start` on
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

### Slice 2 CDP Verification

Slice 2 used the production build served by `next start` on
`http://127.0.0.1:13992`. The local API at `http://127.0.0.1:18080/health`
responded with `{"status":"ok"}`, so the page verified API-backed data rather
than fallback-only rendering. The temporary `next start` and Chrome CDP
processes were stopped after verification.

| Metric | Desktop | Mobile |
| --- | --- | --- |
| Viewport | `1440 x 1200` | `390 x 1100` |
| `window.innerWidth` | `1440` | `390` |
| `documentElement.clientWidth` | `1440` | `390` |
| `documentElement.scrollWidth` | `1440` | `390` |
| `body.scrollWidth` | `1440` | `390` |
| Navigation display | `flex` | `grid` |
| Disclaimer visible | yes | yes |
| 18+ reminder visible | yes | yes |
| Responsible-gaming reminder visible | yes | yes |
| State pills | `8` | `8` |
| Latest draw cards | `3` | `3` |
| Game cards | `3` | `3` |
| Game names | `今彩 539, 大樂透, 威力彩` | `今彩 539, 大樂透, 威力彩` |
| Screenshot | `C:\Users\vince\Downloads\tjg-goal-003-slice-2-cdp-desktop.png` | `C:\Users\vince\Downloads\tjg-goal-003-slice-2-cdp-mobile.png` |

Result: desktop and mobile had no horizontal overflow, required sections were
present, compliance copy was visible, and unsafe copy patterns were absent.

### Slice 3 CDP Verification

Slice 3 used the production build served by `next start` on
`http://127.0.0.1:13993`. The local API at `http://127.0.0.1:18080/health`
responded with `{"status":"ok"}`, and `GET /api/games` returned the three
supported MVP games. The route verified API-backed data rather than
fallback-only rendering.

| Case | Route | Viewport | `body.scrollWidth / innerWidth` | Screenshot |
| --- | --- | --- | --- | --- |
| Homepage desktop | `/` | `1440 x 1100` | `1425 / 1440` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-home-desktop.png` |
| Homepage mobile | `/` | `390 x 1100` | `390 / 390` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-home-mobile.png` |
| 大樂透 desktop | `/games/lotto649` | `1440 x 1200` | `1425 / 1440` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-lotto649-desktop.png` |
| 大樂透 mobile | `/games/lotto649` | `390 x 1250` | `390 / 390` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-lotto649-mobile.png` |
| 威力彩 desktop | `/games/super-lotto638` | `1440 x 1200` | `1425 / 1440` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-super-lotto638-desktop.png` |
| 威力彩 mobile | `/games/super-lotto638` | `390 x 1250` | `390 / 390` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-super-lotto638-mobile.png` |
| 今彩 539 desktop | `/games/daily-cash` | `1440 x 1200` | `1425 / 1440` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-daily-cash-desktop.png` |
| 今彩 539 mobile | `/games/daily-cash` | `390 x 1250` | `390 / 390` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-daily-cash-mobile.png` |
| Unknown code mobile | `/games/not-a-game` | `390 x 900` | `390 / 390` | `C:\Users\vince\Downloads\tjg-goal-003-slice-3-unknown-mobile.png` |

Assertions passed:

- homepage game cards link to `/games/lotto649`,
  `/games/super-lotto638`, and `/games/daily-cash`;
- known game detail pages show game name, rule summary, latest draw, recent
  draw history, and stats/trend sections;
- unknown game route renders a safe not-found page;
- desktop and mobile cases have no horizontal overflow;
- non-guarantee disclaimer, 18+ reminder, and responsible-gaming reminder are
  visible on homepage and known game detail pages;
- unsafe wording patterns `必中`, `精準預測`, `破解`, `穩賺`, and `補償效應` are absent.

## API Boundary Evidence

Allowed public read-only helpers:

- `getReadOnlyGames`
- `getReadOnlyGame`
- `getReadOnlyGameStats`
- `getReadOnlyGameDraws`

The read-only helper removes any accidental `Authorization` header and uses the
existing GET-only JSON helper. It does not expose member, result-checking,
admin, import, scheduler, notification, or mutation endpoints.

Slice 2 adds `apps/web/src/lib/dashboard-data.ts` as the adapter layer between
read-only API responses and UI view models. API and network errors are caught in
that adapter before rendering; raw API exceptions are not thrown into React UI
components.

Slice 3 adds `apps/web/src/lib/game-detail-data.ts` as the adapter layer for
game detail routes. It catches each public API call independently so a rules,
draws, or stats failure renders a section state instead of crashing the whole
page.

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

## Rubric Judge

Rubric used: `docs/agent/rubrics/frontend-ui-rubric.md`.

Evidence reviewed:

- Goal-003 Slice 3 strategy brief.
- `apps/web/src/lib/dashboard-data.ts`.
- `apps/web/src/lib/game-detail-data.ts`.
- `apps/web/app/page.tsx`.
- `apps/web/app/games/[code]/page.tsx`.
- `apps/web/app/games/[code]/loading.tsx`.
- `apps/web/app/globals.css`.
- `apps/web/src/lib/read-only-api.ts`.
- API consumption plan update.
- Goal contract, WBS, roadmap, project-state, and memory updates.
- Frontend lint/typecheck/build results.
- Browser CDP homepage, game detail, and unknown route metrics.
- Full `.\scripts\codex-check.ps1 -SkipInstall` output.

Scores:

| Dimension | Score | Note |
| --- | --- | --- |
| Page job and workflow | 5 | Homepage links to the supported game detail routes; each known route shows rules, latest draw, recent history, and stats/trend sections with explicit states. |
| Design quality | 4 | Trustworthy data-product style and clear hierarchy; route uses restrained panels, tables, number balls, and section states. Local Windows screenshots can render high-contrast, so DOM/source CSS remains primary evidence. |
| Compliance copy | 5 | Non-guarantee, random-draw, no-ticket-sale/agency, no official affiliation, 18+, and budget reminder are visible on homepage and known game detail routes. |
| Responsiveness / accessibility | 5 | CDP desktop/mobile checks for homepage and all game routes show no horizontal overflow; unknown route is safe. |
| Verification | 5 | Shared typecheck, frontend lint/typecheck/build, browser CDP, forbidden-copy search, and full codex-check passed. |

Critical failures: none.

Decision: Pass.

Required revisions: none for Slice 3.

Residual risks:

- Frontend unit/E2E tests are still absent.
- Draw-history query/search and richer trend/statistics pages remain future
  slices.
- Existing npm moderate Next/PostCSS advisory remains a pre-production review
  item under the current high-severity gate.

## Residual Risks

- No frontend unit test framework is configured yet.
- No Playwright or E2E test dependency was added in this slice.
- Draw-history query/search, richer trend-analysis, and chart pages remain
  deferred to later Goal-003 slices.
- Existing member recommendation page still exists at
  `/dashboard/recommendations`, but the public app shell no longer promotes it.
- Existing npm moderate Next/PostCSS advisories remain pre-production review
  items under the current high-severity gate. The final `codex-check` run
  reported GHSA-qx2v-qp2m-jg93 for PostCSS through Next.js; the available
  `npm audit fix --force` path is breaking and was not applied in this slice.
