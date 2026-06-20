# Goal-005 Web App MVP Demo Verification

Status: Passed local validation
Date: 2026-06-20
Scope: Goal-005 Slice 1 - Web App MVP Demo Packaging and Presentation Readiness

## Summary

Goal-005 Slice 1 packages the existing Taiwan Jackpot Genius frontend into a
demoable public MVP experience. The slice improves the homepage narrative,
adds public demo navigation, adds static `/recommendations/today` and
`/pricing` routes, updates sitemap/robots route scope, extends Playwright smoke
coverage, and records demo scope documentation.

This is a presentation-readiness slice. It is not a production commercial
launch.

## Files And Routes

Primary frontend routes:

- `/`
- `/games/lotto649`
- `/games/super-lotto638`
- `/games/daily-cash`
- `/history`
- `/trends`
- `/recommendations/today`
- `/pricing`

Primary evidence files:

- `docs/goals/goal-005-web-app-mvp-demo/slice-1-demo-packaging-strategy-brief.md`
- `docs/product/web-app-mvp-demo-scope.md`
- `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- `apps/web/e2e/read-only-dashboard.spec.ts`
- `apps/web/app/sitemap.ts`
- `apps/web/app/robots.ts`

## Demo Data Policy

`/recommendations/today` uses deterministic static sample numbers for public
demo presentation only. It does not call `POST /api/recommendations`, does not
read or write member records, and does not call owner-scoped result-checking
APIs.

`/pricing` is a plan showcase only. It has no payment form, checkout,
subscription creation, card collection, billing API, or production payment
provider integration.

## Product Boundary Confirmation

Confirmed boundaries for this slice:

- no lottery ticket sales
- no purchase agency
- no betting
- no prize redemption
- no winning guarantee
- no investment-return promise
- no Taiwan Lottery affiliation claim
- no fake prediction accuracy claim

## Validation Commands

| Command | Status | Evidence |
| --- | --- | --- |
| `git diff --check` | Passed | Exit 0. Git reported the existing Windows LF-to-CRLF working-copy warning for `apps/web/app/globals.css`; no whitespace errors. |
| `npm run typecheck:shared` | Passed | Shared package `tsc -p tsconfig.json --noEmit` passed. |
| `npm run lint -w @taiwan-jackpot-genius/web` | Passed | Web ESLint passed after final E2E selector adjustments. |
| `npm run typecheck -w @taiwan-jackpot-genius/web` | Passed | Web TypeScript typecheck passed. |
| `npm run build -w @taiwan-jackpot-genius/web` | Passed | Next.js production build passed; `/pricing` and `/recommendations/today` were prerendered as static routes. |
| `npm run test:e2e -w @taiwan-jackpot-genius/web` | Passed | 26 Playwright tests passed in 58.9s. |
| `.\scripts\codex-check.ps1 -SkipInstall` | Passed | Ruff, frontend lint, mypy, TypeScript typecheck, 120 Python tests, 89% coverage, Alembic dry-run, Bandit, Python dependency scan, and npm audit ran. Existing moderate Next/PostCSS npm advisory remains a pre-production residual risk. |

## Playwright Coverage

Route smoke additions verified:

- homepage contains MVP demo narrative and links to `/recommendations/today`
  and `/pricing`
- `/recommendations/today` renders deterministic sample recommendations,
  disclaimer copy, public-demo boundary, and mobile-safe layout
- `/pricing` renders Free/Premium/future plan showcase, no checkout controls,
  no payment form, and mobile-safe layout
- sitemap includes `/recommendations/today` and `/pricing`
- robots allows the new public demo routes while keeping non-public
  recommendation/member/API paths disallowed

## Implementation Notes

- The first production build attempt exposed a Turbopack resolution issue when
  `/recommendations/today` imported runtime values from the shared package root.
  The page now imports the lottery game config from
  `@taiwan-jackpot-genius/shared/src/lottery-games`, keeping the fix scoped to
  the new demo page.
- The first Playwright run reached 26 tests but failed on selector ambiguity
  introduced by multiple same-route links and a partial `Free` heading match.
  Tests were tightened to target the intended accessible CTA / exact heading
  names; the final Playwright run passed 26/26.

## Residual Risks

- Goal-004 manual GitHub Actions first-run evidence remains blocked pending a
  human run because the local repository has no configured Git remote.
- Frontend unit/component tests remain deferred.
- Full WCAG audit and production canonical URL policy remain deferred.
- Real billing, member result UI, production auth hardening, ML Ranker,
  notifications, automation, production deployment, and production DB writes
  remain deferred.
- Existing npm advisory status remains governed by the current dependency
  review process.
