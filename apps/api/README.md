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
- `POST /api/games/{code}/validate-selection`

`GET /api/games/{code}/draws` and `GET /api/games/{code}/stats` are currently
backed by the checked-in development fixture at
`apps/api/src/tjg_api/fixtures/draw-history.json`.

## Run Tests

```powershell
.\.venv\Scripts\python -m pytest apps/api
```
