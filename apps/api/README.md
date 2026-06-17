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
- `GET /api/games`
- `GET /api/games/{code}`
- `GET /api/games/{code}/draws`
- `GET /api/games/{code}/stats`
- `POST /api/recommendations`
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
official-source import pipeline remains future work.

`POST /api/recommendations` currently supports the deterministic `balanced`
strategy with model version `rules-v0.1.0` and requires
`disclaimerAccepted: true`.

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
