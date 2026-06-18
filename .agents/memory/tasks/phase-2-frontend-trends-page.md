# Task Memory: Phase 2 Frontend Trends Page

狀態：Active
最後更新：2026-06-19

## Scope

This memory covers Goal-003 Slice 8: the dedicated public read-only
trend/statistics explorer route at `/trends`.

## Accepted Behavior

| id | memory | evidence |
| --- | --- | --- |
| `trends-page-001` | `/trends` is a public read-only Server Component route. It must not require auth, mutate data, or consume owner-scoped/member/admin/result-checking endpoints. | `apps/web/app/trends/page.tsx`, `docs/goals/goal-003-frontend-read-only-dashboard/slice-8-trend-statistics-explorer-strategy-brief.md` |
| `trends-page-002` | URL state is allowlisted: `game=lotto649|super-lotto638|daily-cash`, `limit=30|60|100`, `top=6|8|10`, and `view=summary|detailed`. Invalid values fall back safely before API calls. | `apps/web/src/lib/trend-explorer-data.ts` |
| `trends-page-003` | The only API call made by the trend explorer is `GET /api/games/{code}/stats?limit=...&top=...`. The route does not use backend date-range, chart-data, prediction, or search params. | `apps/web/src/lib/trend-explorer-data.ts`, `docs/frontend/read-only-dashboard-api-consumption-plan.md` |
| `trends-page-004` | `view` is frontend presentation state only. Summary and detailed modes render from the same loaded stats response and must not request additional backend data. | `apps/web/src/lib/trend-explorer-data.ts`, `apps/web/src/components/trends/TrendExplorerSections.tsx` |
| `trends-page-005` | Navigation entry points are homepage `/trends`, game detail `/trends?game=<code>`, and history `/trends?game=<code>` links. Do not add member/result/checking links from the public trends route. | `apps/web/app/page.tsx`, `apps/web/app/games/[code]/page.tsx`, `apps/web/app/history/page.tsx` |
| `trends-page-006` | Playwright smoke coverage includes `/trends`, invalid trend query fallback, game/limit/top/view switches, homepage/game-detail/history links, desktop/mobile no-overflow, compliance copy, forbidden wording absence, and stack-trace absence. | `apps/web/e2e/read-only-dashboard.spec.ts` |

## Known Pitfalls

| id | pitfall | mitigation |
| --- | --- | --- |
| `trends-page-pitfall-001` | Passing future date-range or chart params from `/trends` would expand the API contract beyond Slice 8. | Keep `limit` and `top` as the only stats endpoint params until a new API contract slice is approved. |
| `trends-page-pitfall-002` | Sequential Playwright clicks can race with App Router search-param navigation. | Wait for the visible `目前檢視：...` summary before clicking the next trend control. |
| `trends-page-pitfall-003` | New `/trends` links can make broad link-text selectors ambiguous across homepage, game detail, and history routes. | Use exact accessible names or href selectors for route-link assertions. |
| `trends-page-pitfall-004` | Detailed trend tables can look predictive if copy is too strong. | Keep labels historical-only: `歷史頻率統計`, `歷史高頻號`, `歷史低頻號`, `遺漏期數觀察`, and the selected data window. |

## Deferred Work

- Trend date-range filtering.
- Chart-data API contract.
- Heavy charting dependency evaluation.
- Draw-number/date backend lookup.
- Pagination.
- Full historical search across unloaded rows.
- Frontend unit/component tests.
- CI/browser provisioning for E2E.
- Adding E2E to `codex-check`.
