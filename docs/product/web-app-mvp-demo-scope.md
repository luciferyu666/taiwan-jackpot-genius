# Web App MVP Demo Scope

Status: Goal-005 Slice 1 scope
Date: 2026-06-20

## MVP Demo Goal

Taiwan Jackpot Genius Web App MVP Demo is a public, read-only presentation
package for showing the product concept quickly and safely.

The demo should help a viewer understand within one session:

- Taiwan Jackpot Genius is a 台灣彩券歷史資料分析與統計推薦平台.
- The app supports historical draw lookup.
- The app shows hot / cold number analysis and trend statistics.
- The app can present an AI-assisted recommendation concept.
- The app can later support result-tracking and premium planning workflows.
- The product does not sell tickets, place bets, redeem prizes, or guarantee
  results.

## Included Routes

Existing public read-only routes:

- `/`
- `/games/lotto649`
- `/games/super-lotto638`
- `/games/daily-cash`
- `/history`
- `/trends`

Goal-005 Slice 1 demo routes:

- `/recommendations/today`
- `/pricing`

## Demo-only Routes

### `/recommendations/today`

This route is a static demo concept page. It uses deterministic demo samples and
must label them as `Demo sample` / `展示資料`.

It does not:

- call member APIs;
- call owner-scoped recommendation result APIs;
- create recommendation records;
- check results;
- require login;
- claim live recommendation status;
- guarantee winning.

### `/pricing`

This route is a plan showcase only.

It does not:

- connect to a payment provider;
- show checkout;
- collect card details;
- create subscriptions;
- persist billing state.

## Data Source Status

Current stable public read-only data sources:

- `GET /api/games`
- `GET /api/games/{code}`
- `GET /api/games/{code}/draws`
- `GET /api/games/{code}/stats`

Current local/test owner-scoped result-checking APIs are not consumed by the
public demo routes.

Goal-001 official data import is a local audited vertical slice. Remote official
download and scheduled import are not enabled.

## Demo Data Policy

- Demo recommendation samples must be deterministic.
- Samples must fit each supported game's number ranges and pick counts.
- Samples must show `Demo Rules v0.1`.
- Samples must explain historical frequency, hot/cold reference, balanced
  odd/even, and range distribution.
- Samples must never be described as live, official, guaranteed, predictive
  certainty, or investment advice.

## Disclaimers

Required demo disclaimer:

```text
推薦結果僅供資料分析與娛樂參考，不保證中獎。
```

The demo must also make clear:

- 彩券開獎具有隨機性。
- 歷史統計只描述已匯入資料。
- 請年滿 18 歲並量力而為。
- 本服務不販售彩券、不代購、不投注、不兌獎。
- Taiwan Jackpot Genius 不代表台灣彩券官方。

## Non-goals

- Full commercial subscription billing.
- Payment integration.
- Member-only recommendation/result UI.
- Production auth hardening.
- Notifications.
- ML Ranker.
- Real scheduled import.
- Remote official download.
- Admin UI.
- Production deployment workflow.
- External automation or external services.

## Deferred Commercial Features

- Real subscription plans and billing.
- Member recommendation history.
- Result tracking UI.
- Notification preferences and delivery.
- Production auth/RBAC hardening.
- ML ranker and model registry.
- Scheduled official data import.
- Admin data-review workflow.
- Full WCAG audit.
- PR/push/default CI E2E promotion.

## Validation Checklist

- Homepage communicates product positioning and boundaries.
- Homepage links to game detail pages, history, trends, today's recommendation,
  and pricing.
- `/recommendations/today` labels demo data and shows the required disclaimer.
- `/pricing` shows Free, Premium, and future/VIP planning without payment UI.
- Sitemap includes only public routes.
- Robots allows public demo routes and excludes non-public routes.
- Playwright smoke covers the new demo routes.
- Frontend lint, typecheck, build, and E2E pass.
- `.\scripts\codex-check.ps1 -SkipInstall` passes or records limitation.
