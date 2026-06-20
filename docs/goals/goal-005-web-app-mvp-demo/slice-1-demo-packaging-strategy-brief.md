# Goal-005 Slice 1 Strategy Brief: Web App MVP Demo Packaging

Status: In progress
Date: 2026-06-20
Related Goal: Goal-005 Web App MVP Demo
Related WBS: WBS-06.01, WBS-06.03, WBS-06.05, WBS-06.07, WBS-10.03, WBS-13.01, WBS-14.03, WBS-14.04, WBS-16.04

## Mission

Package the current Taiwan Jackpot Genius web app into an immediately demoable
MVP that communicates the product value within the first screen and gives
clients, investors, partners, or users a clear navigation path through the
public read-only experience.

This slice should show the product concept:

- 台灣彩券歷史資料分析與統計推薦平台
- historical draw lookup
- hot / cold number analysis
- trend statistics
- AI-assisted recommendation concept
- result-tracking concept
- Free / Premium plan showcase
- clear non-guarantee and responsible-gaming boundaries

## Non-goals

- Do not build the full commercial platform.
- Do not add real payment, checkout, billing, subscription persistence, or a
  payment provider.
- Do not add production auth hardening.
- Do not add member-only UI beyond existing safe routes.
- Do not call owner-scoped recommendation or result APIs.
- Do not add notification, admin, ML Ranker, remote official download, daily
  scheduled import, automation, deployment, external tools, or external
  services.
- Do not add backend routes, migrations, dependency changes, production DB
  writes, or production workflow changes.
- Do not use copy that implies guaranteed winning, predictive certainty,
  official endorsement, ticket sales, ticket agency, betting, redemption, or
  investment return.

## Allowed Files

- `apps/web/app/page.tsx`
- `apps/web/app/components/site-header.tsx`
- `apps/web/app/recommendations/today/page.tsx`
- `apps/web/app/pricing/page.tsx`
- `apps/web/app/sitemap.ts`
- `apps/web/app/robots.ts`
- `apps/web/app/globals.css`
- `apps/web/e2e/read-only-dashboard.spec.ts`
- `docs/goals/goal-005-web-app-mvp-demo/`
- `docs/product/web-app-mvp-demo-scope.md`
- `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- `docs/verification/goal-005-web-app-mvp-demo.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `docs/roadmap/tjg-detailed-engineering-implementation-blueprint.md`
- `.agents/memory/project.md`

## Forbidden Files

- Backend application code under `apps/api`.
- Alembic migrations or database models.
- Production deployment and CI workflow files.
- Dependency manifests unless a separate dependency decision is approved.
- Secrets, `.env`, production data, raw official lottery data dumps, or member
  data.

## MVP Demo Route Policy

Public demo routes are allowed only when they are static or public read-only:

- `/`
- `/games/lotto649`
- `/games/super-lotto638`
- `/games/daily-cash`
- `/history`
- `/trends`
- `/recommendations/today`
- `/pricing`

`/recommendations/today` must be a demo concept page unless a later slice wires
it to a stable public recommendation contract. It must not call member,
owner-scoped, result-checking, or mutating APIs.

`/pricing` must be a plan showcase only. It must not collect payment details,
start checkout, create subscriptions, or imply that commercial billing exists.

## Demo Data Policy

- Deterministic demo recommendation samples are allowed when clearly labeled as
  `Demo sample` / `展示資料`.
- Demo samples must respect the supported game number ranges and pick counts.
- Demo recommendations must include the strategy/model label `Demo Rules v0.1`.
- Demo copy must state that recommendations are based on historical frequency,
  balanced odd/even, range distribution, and hot/cold references.
- Demo data must not be described as live, official, predictive, or guaranteed.

## Copy And Compliance Policy

Use Traditional Chinese for product-facing copy.

Required product boundary:

- 不販售彩券
- 不代購
- 不投注
- 不兌獎
- 不保證中獎
- 不代表台灣彩券官方

Recommendation-facing copy must preserve:

```text
推薦結果僅供資料分析與娛樂參考，不保證中獎。
```

Forbidden wording:

- `必中`
- `保證`
- `精準預測`
- `破解`
- `穩賺`
- `補償效應`

The exception is explicit non-guarantee wording such as `不保證中獎`.

## Responsive UI Policy

- Preserve the existing trustworthy data-product visual system.
- Reuse existing number-ball, card, disclaimer, and dashboard patterns.
- Avoid casino styling, hype, decorative gradients, and one-note AI dashboard
  aesthetics.
- Keep mobile and desktop layouts navigable without horizontal overflow.
- Keep text readable and prevent copy from overflowing buttons/cards.

## Validation Commands

Run:

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

Optionally run:

```powershell
.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E
```

## Stop Conditions

Stop and revise if:

- a payment, auth, backend, migration, dependency, workflow, or automation
  change becomes necessary;
- any copy implies winning certainty, prediction certainty, ticket sales,
  official affiliation, betting, prize redemption, or investment return;
- demo recommendation samples fail game range/count constraints;
- Playwright smoke cannot verify the new demo routes;
- mobile routes show horizontal overflow or overlapping content;
- validation commands fail without a documented fix or explicit limitation.

## Human Approval Gates

Human approval is required before:

- adding dependencies;
- adding payment, auth, checkout, member data, notifications, admin, or
  production deployment;
- connecting demo pages to backend recommendation APIs;
- promoting demo copy to production marketing claims;
- changing CI, branch protection, external services, or automation.

## Rollback Notes

This slice is reversible by removing the two demo routes, homepage demo
navigation copy, sitemap/robots route entries, related CSS, docs, and E2E
assertions. No data migration, dependency rollback, or production workflow
rollback should be required.

## Verification Evidence Plan

Record in `docs/verification/goal-005-web-app-mvp-demo.md`:

- routes added and changed;
- demo data policy;
- copy/compliance review;
- metadata, sitemap, and robots status;
- frontend commands and results;
- Playwright desktop/mobile smoke status;
- residual risks and deferred commercial features;
- Rubric Judge verdict;
- confirmation that no backend API, migration, dependency, payment, member UI,
  automation, production workflow, external tool, or production DB behavior
  changed.
