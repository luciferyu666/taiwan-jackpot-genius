# Recommendation Results Schema Assessment

Status: Goal-002 Slice 2 migration plan only
Last updated: 2026-06-18

## Purpose

This assessment reviews whether the planned `recommendation_results` persistence schema can support future owner-scoped recommendation result checking.

Result checking remains historical reconciliation against imported draw data. It is not prediction, does not guarantee winning, does not redeem prizes, and does not imply Taiwan Lottery affiliation.

## Current Schema Status

`recommendation_results` is not implemented yet.

The current data-model document contains a planning baseline only:

```sql
CREATE TABLE recommendation_results (
  id UUID PRIMARY KEY,
  recommendation_id UUID NOT NULL REFERENCES recommendations(id),
  draw_id UUID NOT NULL REFERENCES lottery_draws(id),
  main_hit_count INT NOT NULL DEFAULT 0,
  special_hit_count INT NOT NULL DEFAULT 0,
  prize_tier TEXT,
  checked_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (recommendation_id, draw_id)
);
```

No Alembic migration or repository exists for this table.

## Required Fields

| Field | Required | Reason |
| --- | --- | --- |
| `id` | Yes | Stable row identity. |
| `recommendation_id` | Yes | Link to the saved recommendation being checked. |
| `draw_id` | Yes | Link to the official imported draw used for checking. |
| `game_code` | Yes | Preserve the checked game snapshot and support audit without joining through mutable config only. |
| `main_hit_count` | Yes | Main-number match count. |
| `special_hit` | Yes for 大樂透 semantics | Boolean or count-compatible field for the special-number hit. |
| `second_area_hit` | Yes for 威力彩 semantics | Boolean or count-compatible field for second-area hit. |
| `special_hit_count` | Yes | Normalized count used by existing domain result. |
| `prize_tier` | Yes | Domain prize-tier code, nullable when no prize tier matches. |
| `is_winning` | Yes | Query-friendly result status derived from `prize_tier`. |
| `checked_at` | Yes | Audit timestamp for the check. |
| `result_source` | Yes | Identify source such as `manual`, `import-job`, or future batch job. |
| `matched_main_numbers` | Recommended | Audit snapshot of matched main numbers at check time. |
| `matched_special_numbers` | Recommended | Audit snapshot of matched special or second-area numbers at check time. |
| `model_version` | Recommended | Preserve recommendation audit context without relying only on the recommendation join. |
| `rule_version` | Recommended | Future-proof official rule changes or correction events. |

## Gap Analysis

| Required capability | Current planning schema | Gap |
| --- | --- | --- |
| Link recommendation | `recommendation_id` | Covered. |
| Link draw | `draw_id` | Covered. |
| Preserve game code | missing | Add `game_code TEXT NOT NULL`. |
| Main hit count | `main_hit_count` | Covered. |
| Special hit | `special_hit_count` | Covered as count, but add explicit semantic documentation. |
| Second-area hit | `special_hit_count` | Covered as count, but add explicit semantic documentation. |
| Prize tier | `prize_tier` | Covered. |
| Winning flag | missing | Add `is_winning BOOLEAN NOT NULL`. |
| Check timestamp | `checked_at` | Covered. |
| Result source | missing | Add `result_source TEXT NOT NULL`. |
| Matched-number audit | missing | Add JSON fields or normalized rows before public API. |
| Model/audit context | missing | Add `model_version` and optional `rule_version` or equivalent audit context. |

## Migration Need

A migration is needed before implementing `recommendation_results` persistence or opening a public result-checking API.

This slice records migration plan only; migration not applied.

## Proposed Migration Plan

Future migration should create `recommendation_results` with at least:

```sql
CREATE TABLE recommendation_results (
  id UUID PRIMARY KEY,
  recommendation_id UUID NOT NULL REFERENCES recommendations(id),
  draw_id UUID NOT NULL REFERENCES lottery_draws(id),
  game_code TEXT NOT NULL,
  main_hit_count INT NOT NULL DEFAULT 0,
  special_hit_count INT NOT NULL DEFAULT 0,
  special_hit BOOLEAN NOT NULL DEFAULT FALSE,
  second_area_hit BOOLEAN NOT NULL DEFAULT FALSE,
  prize_tier TEXT,
  is_winning BOOLEAN NOT NULL DEFAULT FALSE,
  matched_main_numbers JSON NOT NULL,
  matched_special_numbers JSON NOT NULL,
  result_source TEXT NOT NULL,
  model_version TEXT,
  rule_version TEXT,
  checked_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (recommendation_id, draw_id)
);
```

Suggested indexes:

- `(recommendation_id, draw_id)` unique index.
- `(game_code, checked_at)`.
- `(is_winning, checked_at)`.

Suggested constraints:

- `main_hit_count >= 0`.
- `special_hit_count >= 0`.
- `result_source <> ''`.
- `game_code` references supported game codes through application validation or a future FK/check constraint.

## Persistence Rules For Future Slice

- Persist only after the authenticated owner boundary is tested.
- Do not store unrelated user data in result rows.
- Do not store raw official source row payloads.
- Preserve enough snapshot fields to audit a result later.
- Keep result checking deterministic and replayable from imported draw data.
- Do not overwrite an existing `(recommendation_id, draw_id)` result silently without an explicit policy.

## Deferred Decisions

- Whether `matched_main_numbers` and `matched_special_numbers` should use JSON fields or normalized child rows.
- Whether `special_hit` and `second_area_hit` should be separate booleans or derived from `special_hit_count` and game code.
- Whether to use PostgreSQL JSONB in production while preserving SQLite-compatible test behavior.
- Whether `rule_version` should come from game config version, import format version, or a dedicated rule registry.

## Security And Privacy Notes

- Future API must enforce own-user access to the recommendation before reading or writing result rows.
- Future batch jobs must not process production member records without explicit approval.
- Result rows must not log passwords, bearer tokens, full emails, browser cookies, or unrelated member data.
- Result-checking copy must continue to state that recommendations and historical checks do not guarantee winning.

## Conclusion

The planning schema is insufficient for the future owner-scoped result-checking API.

Migration plan only; migration not applied.
