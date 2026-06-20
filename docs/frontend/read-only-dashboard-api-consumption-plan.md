# Read-only Dashboard API Consumption Plan

Status: Goal-003 Slice 9 implemented for public homepage, game detail data states, route smoke tests, draw-history controls, lightweight trend visualization, dedicated draw-history explorer route, dedicated trend/statistics explorer route, and SEO / metadata / sitemap / accessibility readiness polish
Date: 2026-06-19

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
| `GET /api/games` | Supported game list and rules. | `GameRuleResponse[]` | Route-level skeleton through `app/loading.tsx`. | Show API unavailable message and fallback game config without stale stats. | Show no supported games message if API returns empty. | Yes | Implemented in Slice 2 homepage. |
| `GET /api/games/{code}` | Dedicated game detail page. | `GameRuleResponse` | Route-level loading panel. | Fallback to shared game config for known route code; unknown route renders not-found. | Not applicable if game missing. | Yes | Implemented in Slice 3 game detail route. |
| `GET /api/games/{code}/draws?limit=...` | Latest and historical draw list. | `LotteryDrawResponse[]` | Route-level skeleton for homepage, game detail, and history explorer. | Draw-history unavailable message, or partial latest period/date from stats if available. | Show "尚無開獎資料" without fake numbers. | Yes | `limit=1` implemented in Slice 2 homepage; `limit=20` implemented in Slice 3 game detail route; validated `limit=10/20/50` display controls implemented in Slice 5 game detail route; dedicated `/history` explorer implemented in Slice 7 using allowlisted `game`, `limit`, `view`, and loaded-row `q` filter. |
| `GET /api/games/{code}/draws?drawNo=...` | Draw number lookup. | `LotteryDrawResponse[]` | Inline search pending state. | Invalid/missing draw safe message. | Show no matching draw state. | Yes | Candidate for later slice. |
| `GET /api/games/{code}/stats?limit=...&top=...` | Hot/cold numbers, frequencies, missing periods. | `GameStatsResponse` | Route-level skeleton through `app/loading.tsx` or route segment loading. | Per-game stats unavailable panel. | Show "等待統計資料" without stale rankings. | Yes | Implemented in Slice 2 homepage and Slice 3 game detail route; Slice 6 visualizes the game-detail aggregate stats with lightweight HTML/CSS components; Slice 8 adds dedicated `/trends` explorer using allowlisted `limit=30|60|100` and `top=6|8|10`. |

Slice 1 implementation consumed only:

- `GET /api/games`
- `GET /api/games/{code}/stats?limit=30&top=6`

Slice 2 homepage implementation consumes:

- `GET /api/games`
- `GET /api/games/{code}/stats?limit=30&top=6`
- `GET /api/games/{code}/draws?limit=1`

Slice 3 game detail implementation consumes:

- `GET /api/games/{code}`
- `GET /api/games/{code}/draws?limit=20`
- `GET /api/games/{code}/stats?limit=60&top=8`

Slice 4 adds frontend smoke / E2E route regression coverage for the same public
read-only API boundary. It does not add API calls or product UI scope.

Slice 5 keeps the same public read-only API boundary and adds only game-detail
display controls:

- validated URL query state: `drawLimit=10|20|50`, default `20`;
- validated URL query state: `historyView=detailed|compact`, default `detailed`;
- `drawLimit` is passed to `GET /api/games/{code}/draws?limit=...`;
- `historyView` changes only frontend presentation of the currently loaded
  draw rows;
- stats remain `GET /api/games/{code}/stats?limit=60&top=8`;
- draw-number lookup, date-range filtering, pagination, and dedicated trend
  exploration remain deferred.

Slice 6 keeps the same public read-only API boundary and adds only lightweight
game-detail trend visualization components:

- no backend route, schema, or shared API response shape changes;
- no new charting dependency;
- no fake or placeholder trend data;
- stats remain `GET /api/games/{code}/stats?limit=60&top=8`;
- the visualization renders the existing view-model fields for historical
  hot/cold groups, frequency ranking, missing-period observations, and the
  `最近 60 期` data-window label;
- dedicated trend/statistics exploration pages and chart-data APIs remain
  deferred.

Slice 7 keeps the public read-only API boundary and adds the dedicated
draw-history explorer route:

- route: `/history`;
- validated URL query state: `game=lotto649|super-lotto638|daily-cash`,
  default `lotto649`;
- validated URL query state: `limit=10|20|50`, default `20`;
- validated URL query state: `view=compact|detailed`, default `detailed`;
- optional `q` filter is sanitized and applies only to the currently loaded
  rows;
- the route sends only `limit` to `GET /api/games/{code}/draws?limit=...`;
- `game`, `view`, and `q` are frontend route state only and are not sent as
  unsupported backend search parameters;
- invalid query params fall back before the API call and render a safe state;
- homepage links to `/history`;
- game detail routes link to `/history?game=<code>`;
- draw-number backend lookup, date-range filtering, pagination, and full
  historical search remain deferred.

Slice 8 keeps the public read-only API boundary and adds the dedicated
trend/statistics explorer route:

- route: `/trends`;
- validated URL query state: `game=lotto649|super-lotto638|daily-cash`,
  default `lotto649`;
- validated URL query state: `limit=30|60|100`, default `60`;
- validated URL query state: `top=6|8|10`, default `8`;
- validated URL query state: `view=summary|detailed`, default `summary`;
- the route sends only `limit` and `top` to
  `GET /api/games/{code}/stats?limit=...&top=...`;
- `game` selects the allowlisted route code before the API call;
- `view` remains frontend presentation state only;
- invalid query params fall back before the API call and render a safe state;
- homepage links to `/trends`;
- game detail routes link to `/trends?game=<code>`;
- history explorer links to `/trends?game=<code>`;
- date-range filtering, cross-game comparison, chart-data APIs, and charting
  dependency evaluation remain deferred.

Slice 9 keeps the public read-only API boundary and adds only public readiness
metadata and crawler files:

- public route metadata for `/`, `/games/lotto649`,
  `/games/super-lotto638`, `/games/daily-cash`, `/history`, and `/trends`;
- sitemap route at `/sitemap.xml` with only public read-only routes;
- robots route at `/robots.txt` that allows public read-only routes and
  disallows dashboard, API, admin, member, and recommendation paths;
- Playwright smoke assertions for safe titles/descriptions, headings, main
  landmark, accessible primary navigation, compliance copy, forbidden wording
  absence, sitemap contents, robots contents, invalid query safety, and unknown
  route safety;
- no new API calls, backend routes, shared schemas, member UI, admin UI,
  result UI, analytics/telemetry, automation, or external tools.

## Web App MVP Demo Routes

Goal-005 Slice 1 packages the current public web app into an MVP demo without
changing backend APIs or production workflows.

Demo route matrix:

| Route | Data source | API boundary | Status |
| --- | --- | --- | --- |
| `/` | Existing public Games / Draws / Stats adapters plus demo navigation copy | Continues to use public read-only endpoints only | Demo landing narrative added |
| `/games/lotto649` | `GET /api/games/{code}`, draws, stats | Public read-only only | Existing route |
| `/games/super-lotto638` | `GET /api/games/{code}`, draws, stats | Public read-only only | Existing route |
| `/games/daily-cash` | `GET /api/games/{code}`, draws, stats | Public read-only only | Existing route |
| `/history` | `GET /api/games/{code}/draws?limit=...` | Public read-only only | Existing route |
| `/trends` | `GET /api/games/{code}/stats?limit=...&top=...` | Public read-only only | Existing route |
| `/recommendations/today` | Static deterministic demo samples | No member API, no owner-scoped result API, no mutation | Added in Goal-005 Slice 1 |
| `/pricing` | Static plan showcase | No payment provider, checkout, subscription persistence, or billing API | Added in Goal-005 Slice 1 |

`/recommendations/today` is a demo concept page. It labels content as
`Demo sample` / `展示資料`, uses `Demo Rules v0.1`, and preserves the required
non-guarantee disclaimer. It must not consume:

- `POST /api/recommendations`
- `GET /api/recommendations/me`
- `POST /api/recommendations/{id}/check`
- `GET /api/recommendations/{id}/result`

`/pricing` is a plan showcase only. It has no checkout, payment form, card
collection, subscription state, or billing backend.

Sitemap / robots status:

- `/recommendations/today` and `/pricing` are public demo routes.
- dashboard, API, admin, member, and owner-scoped recommendation paths remain
  out of public crawler scope.

Route-code mapping:

| Route | Game | Shared/API code |
| --- | --- | --- |
| `/games/lotto649` | 大樂透 | `lotto649` |
| `/games/super-lotto638` | 威力彩 | `super-lotto638` |
| `/games/daily-cash` | 今彩 539 | `daily-cash` |

Unknown codes such as `/games/not-a-game` render the global safe not-found
page. They do not call owner-scoped APIs or create member/session flows.

The draw-history helper is used for latest-draw summaries on the public
homepage, recent draw tables / compact lists on game detail routes, and the
dedicated `/history` explorer. Draw-number backend lookup, date-range
filtering, pagination, trend date-range filtering, and chart-data APIs remain
later Goal-003 slices.

## Slice 2 Dashboard Section Matrix

| Dashboard section | Endpoint used | Endpoint status | UI state support | Fallback behavior | Slice 2 status |
| --- | --- | --- | --- | --- | --- |
| Supported games | `GET /api/games` | Stable public read-only | route loading, ready, error/fallback, empty | fallback to shared game config only when API unavailable | Implemented |
| Overview stats | `GET /api/games`, per-game stats/draws | Stable public read-only | route loading, ready, partial, empty, fallback | show counts and latest date only from confirmed responses | Implemented |
| Latest draw summaries | `GET /api/games/{code}/draws?limit=1`; stats latest period/date as partial fallback | Stable for latest draw list; full list deferred | route loading, ready, partial, error, empty | show only confirmed period/date if draw numbers unavailable | Implemented for homepage summaries |
| Basic stats | `GET /api/games/{code}/stats?limit=30&top=6` | Stable public read-only | route loading, ready, error, empty, fallback | per-card state panel without stale rankings | Implemented |
| Hot/cold numbers | stats response `pools[].hotNumbers/coldNumbers` | Stable public read-only | ready, empty, error/fallback through card state | no number balls shown when arrays are empty/unavailable | Implemented |
| Frequency | stats response `pools[].frequencies` | Stable public read-only | ready, empty, error/fallback through card state | no bar chart shown when data is unavailable | Implemented |
| Missing periods | stats response `frequencies[].missingPeriods` | Stable public read-only | ready, empty, error/fallback through card state | no due-number implication; only historical missing periods | Implemented |
| Dedicated game detail page | `GET /api/games/{code}`, draws, stats | Stable public read-only | route loading, ready, partial, empty, error, fallback | fallback only for known-code game rule summary | Implemented in Slice 3 |
| Game detail draw-history display controls | `GET /api/games/{code}/draws?limit=10|20|50` | Stable public read-only | URL defaults, ready, error, empty | invalid params fall back to `20` and `detailed`; no fake rows | Implemented in Slice 5 |
| Dedicated draw-history explorer route | `GET /api/games/{code}/draws?limit=10|20|50` | Stable public read-only | URL defaults, ready, error, empty, fallback, loaded-row filter empty state | invalid `game`, `limit`, and `view` fall back safely; `q` filters currently loaded rows only | Implemented in Slice 7 |
| Dedicated trend/statistics page | `GET /api/games/{code}/stats?limit=30|60|100&top=6|8|10` | Stable public read-only | URL defaults, ready, partial, empty, error, fallback, summary/detailed modes | invalid `game`, `limit`, `top`, and `view` fall back safely; no fake rankings or chart data | Implemented in Slice 8 |
| Public SEO / metadata readiness | No API call | Frontend-only route metadata | title, description, main landmark, heading, accessible primary navigation, sitemap, robots | unsafe wording is rejected by route smoke tests; owner/member/admin paths excluded from sitemap | Implemented in Slice 9 |

## Slice 3 Game Detail / Draw History Matrix

| Game detail section | Endpoint used | Endpoint status | UI state support | Fallback behavior | Slice 3 status |
| --- | --- | --- | --- | --- | --- |
| Game rule summary | `GET /api/games/{code}` | Stable public read-only | route loading, ready, fallback, not-found for unknown route code | known codes fall back to shared game config only for rule summary | Implemented |
| Latest draw summary | `GET /api/games/{code}/draws?limit=20`; stats latest period/date as partial fallback | Stable public read-only | route loading, ready, partial, error, empty | show only confirmed period/date if draw numbers are unavailable | Implemented |
| Recent draw history | `GET /api/games/{code}/draws?limit=20` | Stable public read-only | route loading, ready, error, empty | no fake rows; table hidden when rows are unavailable | Implemented |
| Trend/stat summary | `GET /api/games/{code}/stats?limit=60&top=8` | Stable public read-only | route loading, ready, partial, error, empty | no fake bars or ranks; state panel explains unavailable data | Implemented |
| Route navigation | homepage game card links | Stable route mapping | desktop/mobile browser verified | unknown route uses not-found | Implemented |
| Draw-number lookup | `GET /api/games/{code}/draws?drawNo=...` | Stable public read-only but no search UI yet | Deferred | Not applicable | Deferred |
| Dedicated chart page | future chart contract | Needs page design and chart evaluation | Deferred | Not applicable | Deferred |

## Slice 5 Draw History Controls / Trend Refinement Matrix

| Game detail refinement | Endpoint used | Endpoint status | UI state support | Fallback behavior | Slice 5 status |
| --- | --- | --- | --- | --- | --- |
| Draw count control | `GET /api/games/{code}/draws?limit=10|20|50` | Stable public read-only | default, ready, error, empty | invalid `drawLimit` falls back to `20` | Implemented |
| Draw history display mode | Same loaded rows from draw history endpoint | Frontend-only presentation | detailed, compact | invalid `historyView` falls back to `detailed` | Implemented |
| Recent draw history table/list | Same loaded rows from draw history endpoint | Stable public read-only | ready, error, empty | no fake rows; same state panel as Slice 3 | Implemented |
| Trend/stat wording | `GET /api/games/{code}/stats?limit=60&top=8` | Stable public read-only | ready, partial, error, empty | no fake bars, ranks, or chart data | Implemented |
| Draw-number/date search | Existing backend supports fields, but product query UI is not in this slice | Deferred UI scope | Deferred | Not applicable | Deferred |

## Slice 6 Lightweight Trend Visualization Matrix

| Game detail visualization | Endpoint used | Endpoint status | UI state support | Fallback behavior | Slice 6 status |
| --- | --- | --- | --- | --- | --- |
| Historical summary cards | `GET /api/games/{code}/stats?limit=60&top=8` | Stable public read-only | ready, partial, empty, error, fallback | state message remains visible; no fake values | Implemented |
| Historical hot/cold number groups | Same stats response `pools[].hotNumbers/coldNumbers` | Stable public read-only | ready, empty, error/fallback through view model state | render explicit empty/error message instead of number balls | Implemented |
| Historical frequency ranking | Same stats response `pools[].frequencies` | Stable public read-only | ready, empty, error/fallback through view model state | render explicit state message instead of bars | Implemented |
| Missing-period observations | Same stats response `frequencies[].missingPeriods` | Stable public read-only | ready, empty, error/fallback through view model state | render explicit state message instead of due-number implication | Implemented |
| Charting dependency | Not applicable | Not added | Not applicable | Use HTML/CSS lists, labels, and meters only | Implemented as no-dependency |
| Dedicated trend exploration page | Future stats/chart contract | Deferred | Deferred | Not applicable | Deferred |

## Slice 7 Draw History Explorer Matrix

| History explorer behavior | Endpoint used | Endpoint status | UI state support | Fallback behavior | Slice 7 status |
| --- | --- | --- | --- | --- | --- |
| Dedicated route | `GET /api/games/{code}/draws?limit=...` | Stable public read-only | route loading through App Router, ready, empty, error, fallback | route renders state panel instead of fake rows | Implemented |
| Game selector | Same endpoint after safe game allowlist | Stable public read-only | `lotto649`, `super-lotto638`, `daily-cash` | invalid `game` falls back to `lotto649` before the API call | Implemented |
| Limit selector | `limit=10|20|50` | Stable public read-only | validated URL state | invalid `limit` falls back to `20` | Implemented |
| Display mode selector | Same loaded rows | Frontend-only presentation | `detailed`, `compact` | invalid `view` falls back to `detailed` | Implemented |
| Keyword filter | Same loaded rows | Frontend-only filter | filters draw number, date text, number text, and source label | no-match state says the filter only applies to loaded rows | Implemented |
| Backend draw-number/date search | Not called | Deferred API/UI scope | Deferred | Not applicable | Deferred |

## Slice 8 Trend / Statistics Explorer Matrix

| Trend explorer behavior | Endpoint used | Endpoint status | UI state support | Fallback behavior | Slice 8 status |
| --- | --- | --- | --- | --- | --- |
| Dedicated route | `GET /api/games/{code}/stats?limit=...&top=...` | Stable public read-only | route loading through App Router, ready, partial, empty, error, fallback | route renders state panels instead of fake charts or fake rankings | Implemented |
| Game selector | Same endpoint after safe game allowlist | Stable public read-only | `lotto649`, `super-lotto638`, `daily-cash` | invalid `game` falls back to `lotto649` before the API call | Implemented |
| Statistics window selector | `limit=30|60|100` | Stable public read-only | validated URL state | invalid `limit` falls back to `60` | Implemented |
| Top count selector | `top=6|8|10` | Stable public read-only | validated URL state | invalid `top` falls back to `8` | Implemented |
| Display mode selector | Same stats response | Frontend-only presentation | `summary`, `detailed` | invalid `view` falls back to `summary` | Implemented |
| Date-range filtering | Not called | Deferred API/UI scope | Deferred | Not applicable | Deferred |
| Chart-data API | Not called | Deferred API/UI scope | Deferred | Not applicable | Deferred |

## Slice 9 SEO / Metadata / Sitemap / Accessibility Readiness Matrix

| Readiness behavior | API used | Route/file | State support | Fallback behavior | Slice 9 status |
| --- | --- | --- | --- | --- | --- |
| Root metadata | None | `/` via `apps/web/app/page.tsx` | Safe title and description | Metadata avoids prediction, guarantee, ticket sale, or official-affiliation wording. | Implemented |
| Game detail metadata | None | `/games/[code]` via `generateMetadata` | Known-code titles/descriptions; safe unsupported-code metadata | Unknown game route still renders safe not-found. | Implemented |
| History metadata | None | `/history` | Safe title and description | Invalid query still falls back before unsupported API params. | Implemented |
| Trends metadata | None | `/trends` | Safe title and description | Invalid query still falls back before unsupported API params. | Implemented |
| Sitemap | None | `apps/web/app/sitemap.ts` | Includes `/`, three game routes, `/history`, and `/trends` only | Member, admin, API, result, check, and future owner-scoped paths are excluded. | Implemented |
| Robots | None | `apps/web/app/robots.ts` | Allows public read-only scope; disallows non-public paths | Conservative defaults until production URL / deployment policy is finalized. | Implemented |
| Accessibility smoke | None | `apps/web/e2e/read-only-dashboard.spec.ts` | Title, description, heading, main landmark, primary nav, compliance copy, overflow checks | Explicit Playwright route smoke; not a full WCAG audit. | Implemented |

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
frequency display, and gap/missing-count display on the homepage.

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
flows in Goal-003.

## Read-only Client Boundary

Allowed frontend helper functions for the public dashboard and game detail pages:

- `getReadOnlyGames`
- `getReadOnlyGame`
- `getReadOnlyGameStats`
- `getReadOnlyGameDraws`

Implemented helper file:

```text
apps/web/src/lib/read-only-api.ts
```

Slice 2 adapter file:

```text
apps/web/src/lib/dashboard-data.ts
```

Slice 3 adapter file:

```text
apps/web/src/lib/game-detail-data.ts
```

Slice 7 adapter file:

```text
apps/web/src/lib/draw-history-data.ts
```

Slice 8 adapter file:

```text
apps/web/src/lib/trend-explorer-data.ts
```

Slice 9 metadata and crawler files:

```text
apps/web/app/layout.tsx
apps/web/app/sitemap.ts
apps/web/app/robots.ts
```

These adapters map API responses into UI-facing view models and catch API /
network failures before they reach React components. The Slice 7 adapter also
parses allowlisted URL state, falls back before unsupported game codes reach the
API, and filters only currently loaded rows for the optional `q` value. The
Slice 8 adapter validates `game`, `limit`, `top`, and `view`, calls only the
public stats endpoint with `limit` and `top`, and keeps display mode as frontend
presentation state. Slice 9 does not add an adapter or any API calls; metadata,
sitemap, and robots are App Router public-readiness files only.

Forbidden in this slice:

- helpers that attach bearer tokens,
- helpers that call owner-scoped recommendation APIs,
- helpers that call result-checking endpoints,
- helpers that call mutation endpoints,
- helpers that call admin/import/scheduler endpoints.

## Frontend Regression Coverage

Goal-003 Slice 4 added a minimal Playwright smoke suite. Slice 5 extends it for
draw-history controls, Slice 6 extends it for lightweight trend visualization,
Slice 7 extends it for the dedicated history explorer route, Slice 8 extends it
for the dedicated trend/statistics explorer route, and Slice 9 extends it for
public route metadata, sitemap, robots, and basic accessibility readiness:

```text
apps/web/e2e/read-only-dashboard.spec.ts
```

Explicit command:

```powershell
npm run test:e2e -w @taiwan-jackpot-genius/web
```

Coverage:

- homepage renders as a public read-only dashboard;
- game cards link to `/games/lotto649`, `/games/super-lotto638`, and
  `/games/daily-cash`;
- game detail routes render game rules, latest draw, recent history, and
  stats/trend sections or their safe fallback states;
- game detail routes render draw-history controls for 10 / 20 / 50 rows and
  detailed / compact display modes;
- changing count and display mode preserves a safe page state;
- invalid `drawLimit` / `historyView` values fall back to safe defaults;
- trend labels show historical-only language including `歷史頻率統計`,
  `遺漏期數觀察`, `歷史高頻號`, `歷史低頻號`, and `最近 60 期`;
- trend visualization labels show `資料視窗`, the accessible
  `資料視窗：最近 60 期` label, `出現次數`, and `出現率` without asserting live
  numeric values;
- lightweight trend components render visible state copy for ready, empty,
  error, or partial stats conditions;
- `/history` renders as a public read-only history explorer;
- `/history` defaults safely to `大樂透`, `20 期`, and `詳細模式`;
- `/history` game selector switches the supported games;
- `/history` limit selector supports `10`, `20`, and `50`;
- `/history` display mode selector switches `detailed` and `compact`;
- invalid history query params fall back safely without stack traces;
- `q` filtering is visibly limited to currently loaded rows;
- homepage links to `/history`;
- game detail pages link to `/history?game=<code>`;
- `/trends` renders as a public read-only trend/statistics explorer;
- `/trends` defaults safely to `大樂透`, `60 期`, `Top 8`, and `摘要模式`;
- `/trends` game selector switches the supported games;
- `/trends` statistics window selector supports `30`, `60`, and `100`;
- `/trends` top count selector supports `Top 6`, `Top 8`, and `Top 10`;
- `/trends` display mode selector switches `summary` and `detailed`;
- invalid trends query params fall back safely without stack traces;
- trend explorer frequency, gap, hot/cold, historical-only wording, disclaimer,
  18+, and responsible-gaming copy are asserted;
- homepage links to `/trends`;
- game detail and history pages link to `/trends?game=<code>`;
- public routes expose safe titles and meta descriptions;
- public routes contain at least one heading, a visible `main` landmark, and
  accessible primary navigation;
- `/sitemap.xml` includes only `/`, the three public game routes, `/history`,
  and `/trends`;
- `/robots.txt` allows public read-only routes and excludes dashboard, API,
  admin, member, and recommendation paths;
- metadata and rendered text avoid prediction, guarantee, investment-return,
  ticket-sale, agency, and official-affiliation wording;
- `/games/not-a-game` renders the safe not-found page;
- desktop and mobile viewports have no horizontal overflow;
- non-guarantee disclaimer, 18+ reminder, and budget/responsible-gaming copy
  are visible on public known routes;
- forbidden wording is absent except explicit non-guarantee phrasing;
- top-level heading, `main` landmark, accessible route links, visible state
  text, and stack-trace absence are asserted.

E2E remains explicit-only and is not part of `codex-check` or CI in this slice.

Current Slice 9 local result:

```text
22 passed
```

Remaining gaps:

- draw-number/date backend lookup inside the history explorer;
- date-range filtering and chart-data API for trend exploration;
- production canonical URL / metadataBase policy;
- full accessibility audit beyond smoke checks;
- frontend unit tests;
- E2E browser provisioning in CI;
- production accessibility review.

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
