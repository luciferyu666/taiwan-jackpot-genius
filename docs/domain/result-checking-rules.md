# Result Checking Rules

Status: Active MVP rule spec
Last updated: 2026-06-18
Sources:

- `https://app.notion.com/p/383baa9ca5ec80ec8af8dc8aeed64f7b`
- `https://app.notion.com/p/383baa9ca5ec80788b78c18743db0888`

## Purpose

This document defines the MVP result-checking rules for Taiwan Jackpot Genius. It supports Goal-002 and keeps prize-tier logic, validation rules, and product boundaries explicit before any API, member UI, batch, notification, or production expansion.

Result checking means comparing a saved recommendation or selected numbers against an official draw result that has already been imported. It is historical matching, not prediction.

## Product Boundary

- Result checking does not guarantee winning.
- Result checking does not replace official Taiwan Lottery announcements.
- Result checking does not redeem prizes, calculate tax, handle payout claims, or imply official affiliation.
- Recommendation results must not be described as predictive certainty, investment return, or strategy advantage.

## Current Implementation

Executable domain baseline:

```text
apps/api/src/tjg_api/domain/result_checking.py
```

Current test coverage:

```text
apps/api/tests/test_result_checking.py
```

Current documentation:

```text
docs/domain-result-checking.md
```

Local/test persistence:

```text
apps/api/src/tjg_api/persistence/recommendation_results.py
apps/api/alembic/versions/20260618_0004_recommendation_results.py
```

## Common Validation Rules

All games must validate:

- `game_code` is supported.
- recommendation numbers match the requested game.
- draw result numbers match the requested game.
- cross-game checking is rejected.
- main number count is correct.
- main numbers are inside the legal range.
- main numbers are unique.
- special number or second-area number is valid when the game requires it.
- number order must not affect matching.

Invalid input cases must raise a domain validation error before returning a result.

## Output Contract

The domain result should support:

- `game_code`
- `draw_no`
- `is_winning`
- `main_hit_count`
- `special_hit_count`
- matched main numbers
- matched special or second-area numbers
- `prize_tier`
- `validation_warnings`
- disclaimer / non-guarantee wording

Future API or persistence layers may map these fields into snake_case or camelCase response schemas, but public contract changes must update API docs, shared TypeScript contracts when relevant, and tests.

## 大樂透 `lotto649`

Selection:

- Player selects 6 main numbers from 1 to 49.
- The official draw has 6 main numbers and 1 special number.
- The special number is not a separate player-selected number.
- `special_hit_count` is 1 when the selected 6 main numbers include the draw special number.

Prize tiers:

| Code | 獎等 | Condition | Fixed prize |
| --- | --- | --- | --- |
| `lotto649-1` | 頭獎 | 6 main hits | pool |
| `lotto649-2` | 貳獎 | 5 main hits + special hit | pool |
| `lotto649-3` | 參獎 | 5 main hits | pool |
| `lotto649-4` | 肆獎 | 4 main hits + special hit | pool |
| `lotto649-5` | 伍獎 | 4 main hits | 2,000 |
| `lotto649-6` | 陸獎 | 3 main hits + special hit | 1,000 |
| `lotto649-7` | 柒獎 | 2 main hits + special hit | 400 |
| `lotto649-general` | 普獎 | 3 main hits | 400 |

Out of scope / needs confirmation before implementation:

- promotional add-on prizes;
- 樂合彩;
- actual payout distribution;
- tax;
- redemption deadline or location.

## 威力彩 `super-lotto638`

Selection:

- Player selects 6 first-area numbers from 1 to 38.
- Player selects 1 second-area number from 1 to 8.
- The official draw has 6 first-area numbers and 1 second-area number.
- `special_hit_count` means second-area hit count for this game.

Prize tiers:

| Code | 獎等 | Condition | Fixed prize |
| --- | --- | --- | --- |
| `super-lotto638-1` | 頭獎 | 6 first-area hits + second-area hit | pool |
| `super-lotto638-2` | 貳獎 | 6 first-area hits | pool |
| `super-lotto638-3` | 參獎 | 5 first-area hits + second-area hit | 150,000 |
| `super-lotto638-4` | 肆獎 | 5 first-area hits | 20,000 |
| `super-lotto638-5` | 伍獎 | 4 first-area hits + second-area hit | 4,000 |
| `super-lotto638-6` | 陸獎 | 4 first-area hits | 800 |
| `super-lotto638-7` | 柒獎 | 3 first-area hits + second-area hit | 400 |
| `super-lotto638-8` | 捌獎 | 2 first-area hits + second-area hit | 200 |
| `super-lotto638-9` | 玖獎 | 3 first-area hits | 100 |
| `super-lotto638-general` | 普獎 | 1 first-area hit + second-area hit | 100 |

Out of scope / needs confirmation before implementation:

- promotional add-on prizes;
- actual payout distribution for pool prizes;
- tax;
- redemption deadline or location.

## 今彩539 `daily-cash`

Selection:

- Player selects 5 main numbers from 1 to 39.
- There is no special number or second-area number.

Prize tiers:

| Code | 獎等 | Condition | Fixed prize |
| --- | --- | --- | --- |
| `daily-cash-1` | 頭獎 | 5 main hits | 8,000,000 |
| `daily-cash-2` | 貳獎 | 4 main hits | 20,000 |
| `daily-cash-3` | 參獎 | 3 main hits | 300 |
| `daily-cash-4` | 肆獎 | 2 main hits | 50 |

Out of scope / needs confirmation before implementation:

- actual payout changes from official rule updates;
- tax;
- redemption deadline or location.

## Persistence Assessment Checklist

Before adding or changing `recommendation_results`, confirm whether the schema can store:

- recommendation id;
- draw id;
- game code;
- main hit count;
- special hit;
- second-area hit;
- prize tier;
- checked timestamp;
- result source;
- model version or audit context where relevant.

If the schema is insufficient, create a migration plan first and do not apply it unless the active Goal-002 scope allows schema changes.

Current Slice 3 status:

- `docs/domain/recommendation-results-schema-assessment.md`
- Status: local/test migration and repository implemented; public API, member UI, batch checking, notifications, automation, and production DB writes remain deferred.

## API Readiness Checklist

Before opening a public endpoint, confirm:

- authenticated owner boundary;
- cross-user recommendation access rejection;
- invalid draw reference handling;
- game mismatch rejection;
- consistent error response shape;
- no password, token, full email, or unrelated member-data leakage;
- API docs and shared contracts updated when response shape changes.
