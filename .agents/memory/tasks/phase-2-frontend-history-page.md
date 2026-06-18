# Task Memory: Phase 2 Frontend History Page

狀態：Active
最後更新：2026-06-18

## Scope

This memory covers Goal-003 Slice 7: the dedicated public read-only
draw-history explorer route at `/history`.

## Accepted Behavior

| id | memory | evidence |
| --- | --- | --- |
| `history-page-001` | `/history` is a public read-only Server Component route. It must not require auth, mutate data, or consume owner-scoped/member/admin/result-checking endpoints. | `apps/web/app/history/page.tsx`, `docs/goals/goal-003-frontend-read-only-dashboard/slice-7-draw-history-explorer-strategy-brief.md` |
| `history-page-002` | URL state is allowlisted: `game=lotto649|super-lotto638|daily-cash`, `limit=10|20|50`, `view=compact|detailed`, and sanitized `q`. Invalid `game`, `limit`, or `view` values fall back safely before API calls. | `apps/web/src/lib/draw-history-data.ts` |
| `history-page-003` | The only API call made by the history explorer is `GET /api/games/{code}/draws?limit=...`. The route does not use backend draw-number, date-range, pagination, or keyword search. | `apps/web/src/lib/draw-history-data.ts`, `docs/frontend/read-only-dashboard-api-consumption-plan.md` |
| `history-page-004` | `q` filters only currently loaded rows by draw number, date text, number text, and source text. The UI must keep `目前篩選的是已載入資料` visible. | `apps/web/src/lib/draw-history-data.ts`, `apps/web/src/components/draw-history/DrawHistoryControls.tsx` |
| `history-page-005` | Navigation entry points are homepage `/history` and game detail `/history?game=<code>` links. Do not add member/result/checking links from the public history route. | `apps/web/app/page.tsx`, `apps/web/app/games/[code]/page.tsx` |
| `history-page-006` | Playwright smoke coverage includes `/history`, invalid history query fallback, game/limit/view switches, loaded-row filtering, homepage and game-detail links, desktop/mobile no-overflow, compliance copy, forbidden wording absence, and stack-trace absence. | `apps/web/e2e/read-only-dashboard.spec.ts` |

## Known Pitfalls

| id | pitfall | mitigation |
| --- | --- | --- |
| `history-page-pitfall-001` | Calling backend search params from `/history` would silently expand the API contract beyond this slice. | Keep `q` local to `draw-history-data.ts`; do not pass `q`, `view`, date ranges, or unsupported game codes to the backend. |
| `history-page-pitfall-002` | Sequential Playwright clicks can race with App Router search-param navigation. | Wait for the visible `目前檢視：...` summary before clicking the next history control. |
| `history-page-pitfall-003` | Empty/fallback states can be misread as fake data gaps if the UI hides the source boundary. | Keep state panels and `目前篩選的是已載入資料` visible; never synthesize draw rows. |

## Deferred Work

- Draw-number backend lookup.
- Date-range filtering.
- Pagination.
- Full historical search across unloaded rows.
- Dedicated trend/statistics exploration page.
- Frontend unit/component tests.
- CI/browser provisioning for E2E.
- Adding E2E to `codex-check`.
