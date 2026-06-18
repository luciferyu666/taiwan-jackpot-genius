# Next Engineering Task Layers

Status: Active planning guide
Last updated: 2026-06-19
Sources:

- `https://app.notion.com/p/383baa9ca5ec800fa726ca5ee65c803f`
- `https://app.notion.com/p/383baa9ca5ec80ec8af8dc8aeed64f7b`
- `https://app.notion.com/p/383baa9ca5ec80788b78c18743db0888`

## Purpose

This document turns the latest Notion next-step recommendation into a repo-local engineering task routing guide.

Current premise:

- Goal-001 Official Data Import Pipeline is accepted for a local auditable vertical slice.
- Goal-001 is not accepted as production official sync.
- Implementation commit: `cd266c9 feat(data): add official import job audit pipeline`.
- Acceptance-state commit: `71deee4 docs(state): record goal 001 acceptance status`.
- Goal-002 Recommendation Result Checking Domain Service is complete through Slice 8.
- Goal-003 Slice 9 SEO / metadata / sitemap / accessibility readiness is complete.
- Do not start later Goal-003 draw-number/date backend lookup hardening, trend date-range/chart-data expansion, production SEO/a11y hardening, Goal-004, member result UI, notifications, ML ranker, remote download, scheduled import, automation, or production deployment without a new explicit slice request.
- Goal-002 Slice 1 is accepted as pure domain result checking only.
- Goal-002 Slice 2 records schema assessment and validation hardening.
- Goal-002 Slice 3 records local/test `recommendation_results` migration and repository persistence; API/member/batch owner-boundary work remains deferred until explicitly approved.
- Goal-002 Slice 4 records local/test check-and-persist orchestration; API/member/batch owner-boundary work remains deferred until explicitly approved.
- Goal-002 Slice 5 records draft-only API contract, owner-boundary test plan, and Auth/RBAC readiness assessment.
- Goal-002 Slice 6 records local/test owner-scoped `POST /api/recommendations/{recommendation_id}/check` implementation with owner-boundary API tests.
- Goal-002 Slice 7 records local/test owner-scoped `GET /api/recommendations/{recommendation_id}/result` implementation with read owner-boundary API tests; member UI, batch checking, notifications, production auth/RBAC hardening, frontend code, and production release remain deferred until explicitly approved.
- Goal-002 Slice 8 records API polish / error contract hardening / Goal-003 readiness gate.
- Goal-003 Slice 1 records strategy brief, app-shell assessment, read-only API plan, public read-only homepage shell, read-only API helper, browser verification, and project-state/memory sync.
- Goal-003 Slice 2 records strategy brief, dashboard data adapter, public Games/Stats/latest Draws consumption, route loading copy, ready/partial/empty/error/fallback states, browser verification, and project-state/memory sync.
- Goal-003 Slice 3 records strategy brief, game-detail data adapter, public `/games/{code}` route, homepage detail links, recent draw table, aggregate stats/trend section, unknown-code not-found behavior, browser verification, and project-state/memory sync.
- Goal-003 Slice 4 records strategy brief, frontend smoke test harness assessment, minimal Playwright route smoke coverage, explicit E2E command, and verification/project-state/memory sync. E2E is not yet part of CI or `codex-check`.
- Goal-003 Slice 5 records strategy brief, game detail draw-history controls,
  validated URL query state, compact/detailed display modes, historical-only
  trend labels, invalid-query fallback, mobile control usability, extended
  Playwright route smoke coverage, and verification/project-state/memory sync.
- Goal-003 Slice 6 records strategy brief, lightweight game detail trend stat
  components, historical summary cards, accessible data-window label, frequency
  ranking, missing-period observations, no charting dependency, extended
  Playwright route smoke coverage, and verification/project-state/memory sync.
- Goal-003 Slice 7 records strategy brief, dedicated `/history` route,
  draw-history adapter, game/limit/view query allowlists, loaded-row `q`
  filtering, homepage/game-detail navigation, extended Playwright route smoke
  coverage, and verification/project-state/memory sync.
- Goal-003 Slice 8 records strategy brief, dedicated `/trends` route, trend
  explorer adapter, game/limit/top/view query allowlists, homepage/game-detail/
  history navigation, extended Playwright route smoke coverage, and
  verification/project-state/memory sync.
- Goal-003 Slice 9 records strategy brief, public route metadata, sitemap,
  robots, metadata/accessibility route smoke coverage, and
  verification/project-state/memory sync.

## Layer 1: Execute Immediately

No exclusive immediate mainline is currently active after Goal-003 Slice 9.

Next implementation must be selected explicitly from:

- Later Goal-003 slice: draw-number/date backend lookup hardening, trend
  date-range filtering, chart-data API planning, production SEO/a11y hardening,
  or frontend quality-gate work.
- Goal-004 Quality Gate Expansion.
- A separately approved hardening slice from Layer 2.

Current repo note:

- The pure result-checking domain baseline already exists in `apps/api/src/tjg_api/domain/result_checking.py`.
- Domain tests already exist in `apps/api/tests/test_result_checking.py`.
- Goal-002 should not recreate this baseline. The current domain-rule expansion added `ResultCheckingService`, `validation_warnings`, 0-hit/no-prize coverage, order-invariance coverage, Daily Cash 0/1-hit no-prize coverage, out-of-range rejection coverage, unsupported-game rejection, duplicate draw-number rejection, invalid special-number rejection, invalid second-area rejection, local/test recommendation-result persistence, local/test check-and-persist orchestration, draft-only API/owner-boundary planning, local/test owner-scoped `POST /check`, and local/test owner-scoped `GET /result` API behavior.

Created planning files:

- `docs/goals/goal-002-recommendation-result-checking/strategy-brief.md`
- `docs/domain/result-checking-rules.md`

Goal-002 mission status:

- Complete through Slice 8. It advanced recommendation result checking from
  the deterministic domain baseline to local/test owner-scoped `POST /check`
  and `GET /result`, plus API error-contract hardening and Goal-003 readiness.

Goal-002 non-goals:

- Do not build member UI.
- Do not build notification flows.
- Do not write to production databases.
- Do not modify the recommendation generator.
- Do not introduce an ML ranker.
- Do not enable unattended automation.
- Do not start remote official data download.

Goal-002 acceptance criteria:

- 大樂透, 威力彩, and 今彩539 can calculate match results.
- Main hit count is calculated.
- Lotto 6/49 special-number hit status is calculated.
- Super Lotto 6/38 second-area hit status is calculated.
- Prize tier is returned according to project-documented rules.
- Illegal recommendation numbers are rejected.
- Duplicate recommendation numbers are rejected.
- Number order does not change the result.
- The behavior is covered by local pytest tests.

Goal-002 suggested issue split:

1. Goal-002 Strategy Brief: done; maintain only if scope changes.
2. Prize Tier Rule Spec: done for MVP rules; unconfirmed rules remain out of scope.
3. Result Checking Domain Tests: done for the current confirmed gaps.
4. Result Checking Service: done for the current pure domain shape.
5. Result Checking Persistence Planning: schema assessment exists at `docs/domain/recommendation-results-schema-assessment.md`.
6. Local/test Result Checking Persistence: done by Slice 3; migration/repository/test evidence is recorded at `docs/verification/goal-002-result-checking.md`.
7. Local/test Check-And-Persist Orchestration: done by Slice 4; service/test evidence is recorded at `docs/verification/goal-002-result-checking.md`.
8. Owner-scoped API Planning: done by Slice 5.
9. Owner-scoped API Tests + Route Implementation: done for local/test `POST /check` by Slice 6.
10. Owner-scoped Read API Tests + Route Implementation: done for local/test `GET /result` by Slice 7.
11. Verification Evidence: done for domain-rule expansion, validation hardening, local/test persistence, local/test orchestration, Slice 5 contract planning, Slice 6 local/test POST API implementation, and Slice 7 local/test read API implementation at `docs/verification/goal-002-result-checking.md`.
12. Deferred API/Product Expansion: member result UI, batch checking, notifications, production auth/RBAC hardening, production frontend member integration, and production release require a new approved slice.

Goal-003 Slice 1 completed:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-1-app-shell-strategy-brief.md`
- Frontend assessment:
  `docs/frontend/frontend-app-shell-assessment.md`
- API consumption plan:
  `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- Verification:
  `docs/verification/goal-003-frontend-read-only-dashboard.md`

Goal-003 Slice 2 completed:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-2-data-integration-strategy-brief.md`
- Dashboard data adapter:
  `apps/web/src/lib/dashboard-data.ts`
- Homepage data-state implementation:
  `apps/web/app/page.tsx`, `apps/web/app/loading.tsx`, `apps/web/app/globals.css`
- API consumption plan:
  `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- Verification:
  `docs/verification/goal-003-frontend-read-only-dashboard.md`

Goal-003 Slice 3 completed:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-3-game-detail-draw-history-strategy-brief.md`
- Game detail data adapter:
  `apps/web/src/lib/game-detail-data.ts`
- Read-only game detail route:
  `apps/web/app/games/[code]/page.tsx`
- Route loading:
  `apps/web/app/games/[code]/loading.tsx`
- Homepage links:
  `apps/web/app/page.tsx`
- API consumption plan:
  `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- Verification:
  `docs/verification/goal-003-frontend-read-only-dashboard.md`

Goal-003 Slice 4 completed:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-4-frontend-smoke-e2e-strategy-brief.md`
- Frontend smoke test harness assessment:
  `docs/frontend/frontend-smoke-test-harness-assessment.md`
- Playwright route smoke coverage:
  `apps/web/playwright.config.ts`
  `apps/web/e2e/read-only-dashboard.spec.ts`
- Explicit E2E command:
  `npm run test:e2e -w @taiwan-jackpot-genius/web`
- Verification:
  `docs/verification/goal-003-frontend-read-only-dashboard.md`

Goal-003 Slice 5 completed:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-5-draw-history-trend-refinement-strategy-brief.md`
- Game detail data adapter:
  `apps/web/src/lib/game-detail-data.ts`
- Read-only game detail route controls:
  `apps/web/app/games/[code]/page.tsx`
- Styles:
  `apps/web/app/globals.css`
- Extended Playwright route smoke coverage:
  `apps/web/e2e/read-only-dashboard.spec.ts`
- API consumption plan:
  `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- Verification:
  `docs/verification/goal-003-frontend-read-only-dashboard.md`

Goal-003 Slice 6 completed:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-6-trend-visualization-strategy-brief.md`
- Lightweight trend components:
  `apps/web/src/components/game-detail/TrendSummaryCards.tsx`
  `apps/web/src/components/game-detail/StatWindowLabel.tsx`
  `apps/web/src/components/game-detail/HistoricalNumberBadge.tsx`
  `apps/web/src/components/game-detail/FrequencyRanking.tsx`
  `apps/web/src/components/game-detail/GapObservationList.tsx`
- Read-only game detail route integration:
  `apps/web/app/games/[code]/page.tsx`
- Styles:
  `apps/web/app/globals.css`
- Extended Playwright route smoke coverage:
  `apps/web/e2e/read-only-dashboard.spec.ts`
- API consumption plan:
  `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- Verification:
  `docs/verification/goal-003-frontend-read-only-dashboard.md`

Goal-003 Slice 7 completed:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-7-draw-history-explorer-strategy-brief.md`
- Dedicated history adapter:
  `apps/web/src/lib/draw-history-data.ts`
- Dedicated route:
  `apps/web/app/history/page.tsx`
- Draw-history components:
  `apps/web/src/components/draw-history`
- Extended Playwright route smoke coverage:
  `apps/web/e2e/read-only-dashboard.spec.ts`
- API consumption plan:
  `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- Verification:
  `docs/verification/goal-003-frontend-read-only-dashboard.md`

Goal-003 Slice 8 completed:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-8-trend-statistics-explorer-strategy-brief.md`
- Dedicated trend adapter:
  `apps/web/src/lib/trend-explorer-data.ts`
- Dedicated route:
  `apps/web/app/trends/page.tsx`
- Trend explorer components:
  `apps/web/src/components/trends`
- Extended Playwright route smoke coverage:
  `apps/web/e2e/read-only-dashboard.spec.ts`
- API consumption plan:
  `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- Verification:
  `docs/verification/goal-003-frontend-read-only-dashboard.md`

Goal-003 Slice 9 completed:

- Strategy brief:
  `docs/goals/goal-003-frontend-read-only-dashboard/slice-9-seo-accessibility-readiness-strategy-brief.md`
- Public route metadata:
  `apps/web/app/layout.tsx`
  `apps/web/app/page.tsx`
  `apps/web/app/games/[code]/page.tsx`
  `apps/web/app/history/page.tsx`
  `apps/web/app/trends/page.tsx`
- Sitemap and robots:
  `apps/web/app/sitemap.ts`
  `apps/web/app/robots.ts`
- Extended Playwright route smoke coverage:
  `apps/web/e2e/read-only-dashboard.spec.ts`
- API consumption plan and smoke assessment:
  `docs/frontend/read-only-dashboard-api-consumption-plan.md`
  `docs/frontend/frontend-smoke-test-harness-assessment.md`
- Verification:
  `docs/verification/goal-003-frontend-read-only-dashboard.md`

## Layer 2: Parallel Hardening

These tasks can be prepared in parallel, but should not interrupt the selected
next mainline unless they are prerequisites.

### Goal-001 Production-Hardening Backlog

- Add or update `docs/data/official-data-import-spec.md`.
- Add or update `docs/data/canonical-draw-schema.md`.
- Document raw source file, staging rows, canonical draw records, and import job audit metadata.
- Design missing-period, future-date, yearly completeness, and suspicious-gap checks.
- Keep these checks in quality reports; do not auto-correct official data.
- Plan `OfficialDrawParser`, `CsvOfficialDrawParser`, and `XlsxOfficialDrawParser` interfaces.
- Keep remote official download and scheduled import as deferred work.

Possible future Goal splits:

- Goal-001A Data Quality Checks.
- Goal-001B Remote Official Download PoC.
- Goal-001C Scheduled Import Review Flow.

### Database And Migration Quality

- Review `import_jobs` and `import_job_rows` indexes.
- Preserve the no-raw-row-payload design with tests.
- Keep row-level reason useful for debugging without storing unnecessary raw source data.
- Split import job tests, draw persistence tests, and audit trail tests when the file grows.
- Add migration upgrade/downgrade dry-run policy before production migration planning.

### Security And Agent Boundary

- Keep Goal-001 and Goal-002 free of external automation.
- Do not enable production DB writes, remote official download, schedules, or external action providers.
- Add a result-checking security checklist covering oversized payloads, invalid game codes, duplicate numbers, cross-game checking, future data leakage, and repeated result overwrites.
- `tjg-lottery-domain` now includes result-checking gate guidance; keep it synchronized if persistence/API behavior is added.

### Quality Gate Preparation

- Consider adding Goal-001 import tests and CLI smoke to a future Quality Gate Expansion.
- Consider adding `apps/api/tests/test_result_checking.py` to a future Quality Gate Expansion smoke set.
- Consider whether Goal-003 Playwright smoke/E2E should be promoted into CI or
  `codex-check` after browser provisioning is documented.
- Decide production canonical URL / metadataBase policy before production SEO
  sign-off.
- Plan a separate full accessibility audit; current coverage is route smoke
  only, not WCAG certification.
- Keep existing npm moderate Next/PostCSS advisories on the pre-production review list.

## Layer 3: Start Later

These tasks should wait until a separate Goal Contract or slice is approved.

- Goal-003 draw-number/date backend lookup hardening, trend date-range
  filtering, chart-data API planning, production SEO/a11y hardening, or heavier
  charting evaluation.
- Goal-004 Quality Gate Expansion, including possible CI/browser provisioning
  for the new frontend smoke/E2E harness.
- Remote official download.
- Monthly scheduled official import.
- Member result-checking UI.
- Notifications.
- ML ranker.
- Unattended automations.
- Production deployment or production database writes.

## Do Not Do In The Current Cycle

- Do not create more confirmation-only commits for Goal Contracts unless there is new implementation or governance state to record.
- Do not expand Goal-001 into production sync.
- Do not start remote official download.
- Do not start member-system expansion before result-checking domain behavior is stable.
- Do not introduce ML ranker work before import, result checking, and backtesting are stable.
- Do not enable unattended automation without a separate safety-reviewed Goal Contract.

## Shortest Executable Path

1. Pick the next approved slice: a later Goal-003 draw-number/date backend lookup hardening, trend date-range/chart-data expansion, production SEO/a11y hardening, or Goal-004.
2. Start with strategy brief and the smallest relevant skill gates.
3. Implement only the approved frontend or quality-gate scope.
4. Run targeted checks and `.\scripts\codex-check.ps1 -SkipInstall`.
5. Update verification evidence, Project State, WBS, and memory.

Target MVP progression:

```text
Goal-001 data import
-> Goal-002 result checking
-> Goal-003 read-only frontend display
-> Goal-004 quality gate expansion
```
