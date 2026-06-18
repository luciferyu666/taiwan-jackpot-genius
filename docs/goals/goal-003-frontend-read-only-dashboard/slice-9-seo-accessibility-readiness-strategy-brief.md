# Goal-003 Slice 9 Strategy Brief: SEO / Metadata / Sitemap / Accessibility Readiness

Date: 2026-06-19
Timezone: Asia/Taipei
Status: Planned

## Mission

Make the existing public read-only frontend routes more production-ready by
adding safe route metadata, minimal sitemap / robots readiness, and stronger
accessibility / metadata smoke regression coverage.

This is a frontend-only public read-only readiness slice. It does not add new
product features.

## Non-goals

- Do not add member login UI, member dashboard, recommendation saving UI, or
  recommendation result UI.
- Do not consume owner-scoped APIs, including
  `POST /api/recommendations/{id}/check` or
  `GET /api/recommendations/{id}/result`.
- Do not add notifications, ML Ranker UI, admin UI, batch checking UI, remote
  official download UI, or scheduled import UI.
- Do not modify backend behavior, backend routes, shared API response shapes,
  database migrations, production DB state, deployment config, automation, or
  external tools.
- Do not add analytics/telemetry providers, large accessibility packages, fake
  chart data, or unsupported future routes.

## Allowed Files

- `apps/web/app/layout.tsx`
- `apps/web/app/page.tsx`
- `apps/web/app/games/[code]/page.tsx`
- `apps/web/app/history/page.tsx`
- `apps/web/app/trends/page.tsx`
- `apps/web/app/sitemap.ts`
- `apps/web/app/robots.ts`
- `apps/web/e2e/read-only-dashboard.spec.ts`
- Goal-003 docs, frontend docs, verification docs, WBS/project-state docs, and
  repo-local memory files required to record Slice 9 evidence.

## Forbidden Files

- `apps/api/**`
- `apps/api/alembic/**`
- `packages/shared/src/api-schemas.ts`
- Production deployment config, CI deployment config, secrets, `.env`, raw data,
  and generated build/test output.

## Metadata Policy

- Metadata must use safe product positioning:
  - `Taiwan Jackpot Genius`
  - `台灣彩券歷史資料分析`
  - `統計趨勢`
  - `歷史開獎資料`
  - `理性投注提醒`
  - `不保證中獎`
- Metadata must not contain hype, official-affiliation claims, prediction
  certainty, or investment-return wording.
- Dynamic game metadata may use the existing supported game mapping only; it
  must not fetch owner-scoped, member, admin, result-checking, or mutation data.
- Forbidden wording in metadata and UI:
  - `必中`
  - `保證`
  - `精準預測`
  - `破解`
  - `穩賺`
  - `補償效應`

## Sitemap / Robots Policy

- Sitemap should include only existing public read-only routes:
  - `/`
  - `/games/lotto649`
  - `/games/super-lotto638`
  - `/games/daily-cash`
  - `/history`
  - `/trends`
- Sitemap must not include member routes, owner-scoped result routes, admin
  routes, API routes, or future routes that do not exist.
- Robots should be conservative and disallow non-public areas such as
  `/dashboard/`, `/api/`, `/admin/`, `/member/`, and owner/result paths.
- This slice does not authorize production deployment or deployment
  environment configuration.

## Accessibility Smoke Policy

- Strengthen existing Playwright smoke coverage around perceivable, operable,
  understandable, and robust basics.
- Assert meaningful `document.title`, meta description, primary heading,
  visible `main`, navigation accessible names, disclaimer, 18+ reminder,
  responsible-gaming reminder, safe unknown route, invalid query fallbacks, and
  desktop/mobile no-horizontal-overflow.
- Do not claim full WCAG 2.2 certification.
- Avoid brittle tests based on exact live API numeric values.

## Responsible-Gaming Copy Policy

- Required user-facing compliance concepts must remain visible on public
  read-only routes:
  - recommendations/statistics are for data analysis and entertainment
    reference;
  - lottery draws are random;
  - no result is guaranteed;
  - 18+;
  - participate rationally and within budget;
  - no ticket sale, no ticket agency, no Taiwan Lottery affiliation.

## Read-only Route Readiness Policy

- Public read-only routes for this slice are:
  - `/`
  - `/games/lotto649`
  - `/games/super-lotto638`
  - `/games/daily-cash`
  - `/history`
  - `/trends`
- No member UI, owner-scoped result UI, notifications, ML Ranker, admin/import
  UI, backend route, migration, automation, production deployment, or external
  tool may be added.

## Testing Policy

Run:

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
git diff --check
```

## Stop Conditions

- Stop if metadata or copy needs legal/privacy/responsible-gaming policy
  changes beyond existing approved concepts.
- Stop if implementation requires backend changes, API contract changes,
  migrations, deployment config, analytics providers, external tools, or
  package installation.
- Stop if tests show route accessibility regressions, unsafe wording, stack
  traces, or member/admin/owner-scoped route exposure in sitemap/robots.
- Stop if full `codex-check` cannot run.

## Human Approval Gates

Explicit approval is required before:

- production deployment;
- adding analytics/telemetry;
- adding or changing legal/privacy/responsible-gaming policy;
- adding dependencies;
- including member/admin/API/result routes in sitemap;
- changing backend behavior or migrations;
- enabling automation or external publishing.

## Rollback Notes

Rollback can remove the Slice 9 metadata changes, `sitemap.ts`, `robots.ts`,
and related Playwright assertions without affecting backend APIs or persisted
data. No migration rollback is needed because this slice must not add a
migration.

## Verification Evidence Plan

- Record implementation commits.
- Record metadata status for `/`, `/games/[code]`, `/history`, and `/trends`.
- Record sitemap / robots status and excluded routes.
- Record Playwright accessibility/metadata smoke coverage count.
- Record frontend lint/typecheck/build, Playwright E2E, full `codex-check`,
  and `git diff --check` results.
- Update `docs/verification/goal-003-frontend-read-only-dashboard.md`,
  frontend docs, WBS/project state, roadmap, and memory.

## Goal Prompt Summary

Goal: complete SEO / metadata / sitemap / accessibility readiness for public
read-only frontend routes.

Scope: frontend App Router metadata files, E2E smoke assertions, and traceable
documentation.

Rubric: `docs/agent/rubrics/frontend-ui-rubric.md`; pass requires compliance
copy and verification scores of at least 4, with no critical failure.
