# Read-only Dashboard API Consumption Plan

Status: Goal-003 Slice 1 plan; public shell implemented
Date: 2026-06-18

## Purpose

This plan defines which backend endpoints the public read-only dashboard can
consume now, which endpoints are candidates for later read-only pages, and
which endpoints must stay out of the public Goal-003 dashboard.

The public dashboard must show historical lottery data and statistics without
implying prediction certainty, ticket sales, official affiliation, or guaranteed
results.

## API Base URL

Frontend runtime uses:

```text
NEXT_PUBLIC_API_BASE_URL
```

Default local value:

```text
http://127.0.0.1:18080
```

No auth token is required for public read-only candidates in this plan.

## Public / Read-only Candidates

| Endpoint | Use | Expected response shape | Loading state | Error state | Empty state | Shared type | Frontend status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `GET /api/games` | Supported game list and rules. | `GameRuleResponse[]` | Show shell skeleton or fallback game config. | Show API unavailable message without stale stats. | Show no supported games message if empty. | Yes | Can use now. |
| `GET /api/games/{code}` | Dedicated game detail page. | `GameRuleResponse` | Page-level loading panel. | Safe not-found/API error message. | Not applicable if game missing. | Yes | Candidate for later slice. |
| `GET /api/games/{code}/draws?limit=...` | Latest and historical draw list. | `LotteryDrawResponse[]` | Table/list skeleton. | Draw-history unavailable message. | Show "尚無開獎資料" without fake numbers. | Yes | Candidate for later slice. |
| `GET /api/games/{code}/draws?drawNo=...` | Draw number lookup. | `LotteryDrawResponse[]` | Inline search pending state. | Invalid/missing draw safe message. | Show no matching draw state. | Yes | Candidate for later slice. |
| `GET /api/games/{code}/stats?limit=...&top=...` | Hot/cold numbers, frequencies, missing periods. | `GameStatsResponse` | Stat-card skeleton. | Show stats unavailable message. | Show "等待統計資料" without stale rankings. | Yes | Can use now. |

Slice 1 implementation consumes only:

- `GET /api/games`
- `GET /api/games/{code}/stats?limit=30&top=6`

The draw-history helper is present for the future read-only page but is not
called by the public app shell in Slice 1.

## Available Stats Fields

`GameStatsResponse` currently supports:

- `gameCode`
- `drawCount`
- `dateFrom`
- `dateTo`
- `latestDrawNo`
- `latestDrawDate`
- `pools`
- `disclaimer`

Each `NumberPoolStatsResponse` supports:

- `numberType`
- `name`
- `minValue`
- `maxValue`
- `hotNumbers`
- `coldNumbers`
- `frequencies`

Each `NumberFrequencyResponse` supports:

- `number`
- `hitCount`
- `hitRate`
- `missingPeriods`

This is enough for latest draw state, basic statistics, hot/cold numbers,
frequency display, and gap/missing-count placeholders.

## Needs API Confirmation

| Desired dashboard element | Status | Reason |
| --- | --- | --- |
| Odd-even distribution | Needs API confirmation | No dedicated response field exists yet. |
| Sum distribution | Needs API confirmation | No dedicated response field exists yet. |
| Per-period trend chart | Needs API confirmation | Current stats endpoint returns aggregate pool data, not per-draw time series. |
| Data source freshness / import job state | Needs API confirmation | Import job APIs are not public dashboard APIs yet. |

Do not call undocumented endpoints for these items. Use clearly labeled
placeholders until a later API contract slice exists.

## Not For Goal-003 Public Read-only Dashboard

| Endpoint / category | Reason |
| --- | --- |
| `POST /api/recommendations` | Mutating recommendation generation flow and disclaimer gate are separate work. |
| `GET /api/recommendations/me` | Owner-scoped member data. |
| `POST /api/recommendations/{id}/check` | Owner-scoped result-checking mutation; local/test only. |
| `GET /api/recommendations/{id}/result` | Owner-scoped result read; local/test only. |
| `/api/auth/*` | Auth/member flow is outside this slice. |
| Admin/import job APIs | Admin/data-review workflow is outside this slice. |
| Remote official download / scheduled import controls | Not implemented and outside public dashboard scope. |

## Frontend Error Handling Policy

Public read-only UI should handle:

- API unavailable,
- unsupported game code,
- empty game list,
- empty draw list,
- stats unavailable,
- malformed API response as a generic API error,
- no stale numbers when API fails.

Future member or owner-scoped UI must separately handle:

- `401`,
- `403`,
- generic cross-user `404`,
- result-not-found `404`,
- duplicate `409`,
- FastAPI validation `422`.

Those states are documented in Goal-002 Slice 8 but are not public-dashboard
flows in Goal-003 Slice 1.

## Read-only Client Boundary

Allowed frontend helper functions for this slice:

- `getReadOnlyGames`
- `getReadOnlyGameStats`
- future `getReadOnlyGameDraws`

Implemented helper file:

```text
apps/web/src/lib/read-only-api.ts
```

Forbidden in this slice:

- helpers that attach bearer tokens,
- helpers that call owner-scoped recommendation APIs,
- helpers that call result-checking endpoints,
- helpers that call mutation endpoints,
- helpers that call admin/import/scheduler endpoints.

## Copy And Compliance Requirements

Every dashboard page using lottery statistics should preserve:

```text
推薦與統計僅供資料分析與娛樂參考，不保證中獎。
```

Also preserve:

- lottery draws are random,
- historical statistics are not predictions,
- 18+ reminder,
- budget/responsible-gaming reminder,
- no ticket sale,
- no ticket agency,
- no official Taiwan Lottery affiliation.
