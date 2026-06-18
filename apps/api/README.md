# Taiwan Jackpot Genius API

FastAPI service for lottery game rules, historical draw APIs, recommendation APIs, and future backtesting endpoints.

## Local Setup

From the repository root:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python -m pip install --upgrade pip
.\.venv\Scripts\python -m pip install -e "apps/api[dev]"
```

## Run API

```powershell
.\.venv\Scripts\python -m uvicorn tjg_api.main:app --reload --app-dir apps/api/src
```

The initial endpoints are:

- `GET /health`
- `POST /api/auth/register`
- `POST /api/auth/login`
- `GET /api/me`
- `GET /api/games`
- `GET /api/games/{code}`
- `GET /api/games/{code}/draws`
- `GET /api/games/{code}/stats`
- `POST /api/recommendations`
- `GET /api/recommendations/me`
- `POST /api/games/{code}/validate-selection`

`GET /api/games/{code}/draws` and `GET /api/games/{code}/stats` are currently
backed by the checked-in development fixture at
`apps/api/src/tjg_api/fixtures/draw-history.json` by default.

To use the database-backed draw repository locally:

```powershell
$env:TJG_DRAW_HISTORY_BACKEND = "database"
$env:DATABASE_URL = "postgresql+psycopg://postgres:postgres@localhost:15432/taiwan_jackpot_genius"
.\.venv\Scripts\python -m alembic -c apps/api/alembic.ini upgrade head
```

The current DB vertical slice includes SQLAlchemy models, an Alembic initial
migration, idempotent game seeding, idempotent draw-history persistence, and
database-backed reads for the draw-history and draw-statistics API paths. The
official-source import pipeline now supports a reviewed local CSV dry-run and
optional local DB persist path; remote automatic download remains future work.

Run a local official CSV dry-run:

```powershell
.\scripts\import-official-draws.ps1 -Path C:\path\to\official.csv
```

Run a walk-forward backtest with the uniform-random baseline:

```powershell
.\scripts\run-backtest.ps1 -GameCode lotto649
```

The first result-checking domain service is implemented in
`tjg_api.domain.result_checking`. It exposes `ResultCheckingService` and the
existing `check_selection_against_draw` helper. It supports deterministic
prize-tier matching for 大樂透, 威力彩, and 今彩 539, including zero-hit/no-prize,
order-invariance, duplicate rejection, range rejection, and cross-game
rejection. The public result-checking API endpoint and `recommendation_results`
persistence remain future work.

`POST /api/recommendations` currently supports the deterministic `balanced`
strategy with model version `rules-v0.1.0` and requires
`disclaimerAccepted: true`.

Guest recommendation requests are not saved. If the request includes a valid
`Authorization: Bearer <token>` header from the auth endpoints, the API saves
one recommendation record per generated recommendation item and exposes those
records through `GET /api/recommendations/me`.

MVP auth uses PBKDF2-HMAC password hashes and signed bearer tokens. It is enough
for the first local vertical slice, but OAuth, email verification, refresh-token
rotation, password reset, logout revocation, production rate limiting, account
deletion/export, and full consent history remain future work.

## Run Tests

```powershell
.\.venv\Scripts\python -m pytest apps/api
```

## Migration Dry Run

```powershell
.\scripts\migration-dry-run.ps1
```

This runs Alembic SQL generation against `apps/api/alembic.ini` without applying
changes to a live database.
