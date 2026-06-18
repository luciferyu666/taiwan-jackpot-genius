# Recommendation Results Schema Assessment

Status: Goal-002 Slice 3 local/test persistence implemented
Last updated: 2026-06-18

## Purpose

This assessment reviews whether the planned `recommendation_results` persistence schema can support future owner-scoped recommendation result checking.

Result checking remains historical reconciliation against imported draw data. It is not prediction, does not guarantee winning, does not redeem prizes, and does not imply Taiwan Lottery affiliation.

## Current Schema Status

`recommendation_results` is implemented for local/test persistence by Goal-002
Slice 3:

- Alembic revision:
  `apps/api/alembic/versions/20260618_0004_recommendation_results.py`
- ORM model: `RecommendationResultModel`
- Repository:
  `apps/api/src/tjg_api/persistence/recommendation_results.py`
- Tests:
  `apps/api/tests/test_recommendation_results_persistence.py`

This implementation does not expose a public API endpoint, does not connect to
member UI, does not send notifications, does not enable automation, and does not
authorize production database writes.

The implemented local/test schema is:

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
  checked_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (recommendation_id, draw_id)
);
```

The local/test repository prevents duplicate `(recommendation_id, draw_id)`
records before insert and the schema enforces the same uniqueness boundary.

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

| Required capability | Slice 3 local/test schema | Status |
| --- | --- | --- |
| Link recommendation | `recommendation_id` | Covered. |
| Link draw | `draw_id` | Covered. |
| Preserve game code | `game_code` | Covered for local/test persistence. |
| Main hit count | `main_hit_count` | Covered. |
| Special hit | `special_hit_count` and `special_hit` | Covered. |
| Second-area hit | `special_hit_count` and `second_area_hit` | Covered. |
| Prize tier | `prize_tier` | Covered. |
| Winning flag | `is_winning` | Covered. |
| Check timestamp | `checked_at` | Covered. |
| Result source | `result_source` | Covered. |
| Matched-number audit | `matched_main_numbers`, `matched_special_numbers` | Covered as JSON for local/test persistence. |
| Model/audit context | Recommendation join still preserves `model_version`; no copied result-row field yet | Deferred to owner-scoped orchestration/API slice. |

## Migration Status

Alembic migration added for local/test persistence only.

The migration is included in local dry-run verification. It was not applied to
production, staging, or any member-data database.

## Implemented Migration Shape

The local/test migration creates:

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
  checked_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (recommendation_id, draw_id)
);
```

Implemented indexes:

- `recommendation_id`.
- `draw_id`.
- `game_code`.
- `(is_winning, checked_at)`.

Implemented constraints:

- `main_hit_count >= 0`.
- `special_hit_count >= 0`.
- `result_source <> ''`.
- `game_code <> ''`.
- Unique `(recommendation_id, draw_id)`.

Application-level validation checks the referenced recommendation exists, the
referenced draw exists, the draw game matches the domain result, and the draw
number matches the domain result.

## Persistence Rules For Future Slice

- Persist only through local/test repository calls until the authenticated owner
  boundary is tested.
- Do not store unrelated user data in result rows.
- Do not store raw official source row payloads.
- Preserve enough snapshot fields to audit a result later.
- Keep result checking deterministic and replayable from imported draw data.
- Do not overwrite an existing `(recommendation_id, draw_id)` result silently without an explicit policy.

## Deferred Decisions

- Whether future production schema should keep JSON fields or normalize matched
  number snapshots into child rows.
- Whether future public API should copy `model_version` and `rule_version` into
  result rows or resolve them through immutable recommendation and rule-version
  joins.
- Whether to use PostgreSQL JSONB in production while preserving
  SQLite-compatible test behavior.
- Whether `rule_version` should come from game config version, import format
  version, or a dedicated rule registry.

## Security And Privacy Notes

- Future API must enforce own-user access to the recommendation before reading or writing result rows.
- Future batch jobs must not process production member records without explicit approval.
- Result rows must not log passwords, bearer tokens, full emails, browser cookies, or unrelated member data.
- Result-checking copy must continue to state that recommendations and historical checks do not guarantee winning.

## Conclusion

The original planning schema was insufficient for persistence. Goal-002 Slice 3
resolved the local/test persistence gap by adding a migration, ORM model,
repository, duplicate prevention, and tests.

Owner-scoped API, member UI, batch checking, notifications, production writes,
model-version copy policy, and production JSONB/normalization decisions remain
deferred.
