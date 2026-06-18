# Data Model

This schema is the planning baseline. The first implemented persistence slice is
captured by Alembic revision `20260617_0001_initial_persistence` for
`lottery_games`, `lottery_draws`, and `draw_numbers`, and by revision
`20260617_0002_auth_recommendation_records` for `users` and
`recommendations`. Revision `20260618_0003_import_jobs` adds local official
import job metadata and row audits. Result checking, general audit logs, model
versions, and ML/backtesting tables remain future migrations. A first
result-checking domain service exists, but it does not persist
`recommendation_results` yet.

## `users`

```sql
CREATE TABLE users (
  id UUID PRIMARY KEY,
  email TEXT UNIQUE NOT NULL,
  password_hash TEXT NOT NULL,
  display_name TEXT,
  role TEXT NOT NULL DEFAULT 'member',
  is_email_verified BOOLEAN NOT NULL DEFAULT FALSE,
  is_active BOOLEAN NOT NULL DEFAULT TRUE,
  age_confirmed_at TIMESTAMPTZ NOT NULL,
  terms_accepted_at TIMESTAMPTZ NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

Implemented auth notes:

- Passwords are stored as PBKDF2-HMAC hashes with per-user salts.
- Registration requires `ageConfirmed: true` and `termsAccepted: true`.
- Current MVP roles start with `member`, `admin`, `operator`, and
  `content_reviewer`.
- Email verification, password reset, refresh tokens, account deletion,
  export, retention policy, and full consent history remain future work.

## `lottery_games`

```sql
CREATE TABLE lottery_games (
  id UUID PRIMARY KEY,
  code TEXT UNIQUE NOT NULL,
  name TEXT NOT NULL,
  main_number_type TEXT NOT NULL,
  main_name TEXT NOT NULL,
  main_min INT NOT NULL,
  main_max INT NOT NULL,
  main_pick_count INT NOT NULL,
  special_number_type TEXT,
  special_name TEXT,
  special_min INT,
  special_max INT,
  special_pick_count INT,
  special_is_player_selected BOOLEAN,
  special_allow_overlap_with_main BOOLEAN,
  jackpot_combinations INT NOT NULL,
  ticket_price INT,
  is_active BOOLEAN NOT NULL DEFAULT TRUE
);
```

## `lottery_draws`

```sql
CREATE TABLE lottery_draws (
  id UUID PRIMARY KEY,
  game_id UUID NOT NULL REFERENCES lottery_games(id),
  draw_no TEXT NOT NULL,
  draw_date DATE NOT NULL,
  sales_amount BIGINT,
  sales_count BIGINT,
  total_prize BIGINT,
  source TEXT NOT NULL,
  imported_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (game_id, draw_no)
);
```

## `draw_numbers`

```sql
CREATE TABLE draw_numbers (
  id UUID PRIMARY KEY,
  draw_id UUID NOT NULL REFERENCES lottery_draws(id),
  number_type TEXT NOT NULL,
  number_value INT NOT NULL,
  display_order INT,
  UNIQUE (draw_id, number_type, number_value)
);
```

`number_type` values should start with `main`, `special`, and `second_area`.

Implemented persistence notes:

- `lottery_games.code` is unique and seeded idempotently from shared game rules.
- `lottery_draws` has a unique `(game_id, draw_no)` constraint and an index on
  `(game_id, draw_date)`.
- `draw_numbers` has a unique `(draw_id, number_type, number_value)` constraint.
- Draw-history persistence validates rows with the same domain game-rule logic
  used by API selection and fixture import tests.

## `recommendations`

```sql
CREATE TABLE recommendations (
  id UUID PRIMARY KEY,
  user_id UUID NOT NULL REFERENCES users(id),
  game_id UUID NOT NULL REFERENCES lottery_games(id),
  target_draw_no TEXT,
  strategy TEXT NOT NULL,
  model_version TEXT NOT NULL,
  numbers JSONB NOT NULL,
  explanation JSONB NOT NULL,
  score FLOAT NOT NULL,
  feature_snapshot JSONB NOT NULL,
  disclaimer TEXT NOT NULL,
  disclaimer_accepted BOOLEAN NOT NULL DEFAULT TRUE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

Implemented recommendation persistence notes:

- Guest recommendation generation remains one-time and is not persisted.
- Authenticated recommendation generation stores one row per generated
  recommendation item.
- Persisted records preserve `strategy`, `model_version`, `numbers`, `score`,
  `explanation`, `feature_snapshot`, `disclaimer`, and `disclaimer_accepted`.
- Current migration uses portable SQLAlchemy JSON for local/test compatibility;
  PostgreSQL JSONB hardening can be revisited before production migration
  policy is finalized.

## `import_jobs`

```sql
CREATE TABLE import_jobs (
  id UUID PRIMARY KEY,
  source_id TEXT NOT NULL,
  format_version TEXT NOT NULL,
  mode TEXT NOT NULL,
  source_checksum TEXT NOT NULL,
  status TEXT NOT NULL,
  total_rows INT NOT NULL,
  accepted_rows INT NOT NULL,
  rejected_rows INT NOT NULL,
  started_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  finished_at TIMESTAMPTZ,
  summary JSONB NOT NULL
);
```

## `import_job_rows`

```sql
CREATE TABLE import_job_rows (
  id UUID PRIMARY KEY,
  import_job_id UUID NOT NULL REFERENCES import_jobs(id),
  row_number INT NOT NULL,
  status TEXT NOT NULL,
  game_code TEXT,
  draw_no TEXT,
  reason TEXT
);
```

Implemented import persistence notes:

- `mode` starts with `dry-run` and `persist`.
- `status` starts with `completed` and `failed`; the current CLI records
  completed jobs after successful local parsing and optional local persistence.
- `summary` currently stores duplicate-row count and deferred quality checks.
- Row audits store enough context to explain accepted/rejected rows without raw
  source row payloads.

## `recommendation_results`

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

Current implementation note:

- Prize-tier matching exists in `apps/api/src/tjg_api/domain/result_checking.py`.
- `recommendation_results` persistence, unique result storage, batch checking,
  and API exposure remain future WBS work.

Goal-002 schema assessment on 2026-06-18:

- Detailed assessment: `docs/domain/recommendation-results-schema-assessment.md`.
- The planning schema covers `recommendation_id`, `draw_id`,
  `main_hit_count`, `special_hit_count`, `prize_tier`, `checked_at`, and the
  uniqueness boundary for `(recommendation_id, draw_id)`.
- The planning schema is not sufficient for the future owner-scoped API slice
  because it does not explicitly preserve `game_code`, `is_winning`,
  `result_source`, matched-number snapshots, or model-version / audit context.
- Migration unchanged: no `recommendation_results` migration was applied in the
  Goal-002 domain-rule test expansion.
- Next migration plan should extend the table before opening a public
  `POST /api/recommendations/{id}/check` endpoint.

## Seed Data Requirements

Initial seed data must include:

- `lotto649`: main range 1-49, main pick count 6, special number supported.
- `super-lotto638`: main range 1-38, main pick count 6, second-area range 1-8, second-area pick count 1.
- `daily-cash`: main range 1-39, main pick count 5.
