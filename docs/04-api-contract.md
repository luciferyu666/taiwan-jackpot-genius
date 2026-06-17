# API Contract

Initial API paths are planned under `/api`.

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/api/games` | Get supported games and rule metadata. |
| `GET` | `/api/games/{code}/draws` | Query historical draws. |
| `GET` | `/api/games/{code}/stats` | Get statistical summaries. |
| `POST` | `/api/recommendations` | Generate recommendation numbers. |
| `GET` | `/api/recommendations/me` | Get my recommendation records. |
| `POST` | `/api/recommendations/{id}/check` | Check a recommendation against a draw. |
| `GET` | `/api/backtests/{strategy}` | Get strategy backtest results. |
| `POST` | `/api/auth/register` | Register account. |
| `POST` | `/api/auth/login` | Log in. |
| `POST` | `/api/auth/logout` | Log out. |
| `GET` | `/api/me` | Get current user profile. |
| `DELETE` | `/api/me` | Delete account and personal data. |

## Draw History Query

`GET /api/games/{code}/draws`

Query parameters:

| Parameter | Type | Required | Notes |
| --- | --- | --- | --- |
| `drawNo` | string | No | Exact draw number match. |
| `dateFrom` | ISO date | No | Inclusive lower bound. |
| `dateTo` | ISO date | No | Inclusive upper bound. |
| `limit` | number | No | Defaults to 20. Allowed range is 1-100. |

Response:

```json
[
  {
    "gameCode": "lotto649",
    "drawNo": "113000002",
    "drawDate": "2024-01-05",
    "mainNumbers": [1, 6, 18, 29, 33, 47],
    "specialNumbers": [12],
    "source": "development-fixture"
  }
]
```

Current implementation note:

```text
The default vertical slice is fixture-backed and uses apps/api/src/tjg_api/fixtures/draw-history.json.
An opt-in database-backed repository exists behind TJG_DRAW_HISTORY_BACKEND=database and uses the Alembic-backed lottery_games, lottery_draws, and draw_numbers schema.
Production official data import, source licensing review, scheduled sync, and admin import monitoring remain future work.
```

## Draw Statistics Query

`GET /api/games/{code}/stats`

Query parameters:

| Parameter | Type | Required | Notes |
| --- | --- | --- | --- |
| `dateFrom` | ISO date | No | Inclusive lower bound. |
| `dateTo` | ISO date | No | Inclusive upper bound. |
| `limit` | number | No | Defaults to 100. Allowed range is 1-100. |
| `top` | number | No | Defaults to 10. Allowed range is 1-20. |

Response:

```json
{
  "gameCode": "lotto649",
  "drawCount": 2,
  "dateFrom": "2024-01-02",
  "dateTo": "2024-01-05",
  "latestDrawNo": "113000002",
  "latestDrawDate": "2024-01-05",
  "pools": [
    {
      "numberType": "main",
      "name": "主號",
      "minValue": 1,
      "maxValue": 49,
      "hotNumbers": [
        {
          "number": 1,
          "hitCount": 1,
          "hitRate": 0.5,
          "missingPeriods": 0
        }
      ],
      "coldNumbers": [
        {
          "number": 2,
          "hitCount": 0,
          "hitRate": 0.0,
          "missingPeriods": 2
        }
      ],
      "frequencies": [
        {
          "number": 1,
          "hitCount": 1,
          "hitRate": 0.5,
          "missingPeriods": 0
        }
      ]
    }
  ],
  "disclaimer": "Historical frequency and missing-period statistics are for data analysis only. They do not predict or guarantee future draw results."
}
```

Statistics currently use the same checked-in development fixture as the draw-history endpoint by default. When `TJG_DRAW_HISTORY_BACKEND=database` is enabled, statistics use the database-backed draw repository. `hotNumbers` and `coldNumbers` are deterministic rankings derived from the selected draw set; they are not predictions.

## Recommendation Request

`POST /api/recommendations`

Rules:

- `disclaimerAccepted` must be `true`.
- `count` must be between 1 and 10.
- Current supported strategy is `balanced`.
- Current model version is `rules-v0.1.0`.

```json
{
  "gameCode": "lotto649",
  "strategy": "balanced",
  "count": 2,
  "targetDrawNo": "113000003",
  "disclaimerAccepted": true
}
```

## Recommendation Response

```json
{
  "gameCode": "lotto649",
  "strategy": "balanced",
  "modelVersion": "rules-v0.1.0",
  "targetDrawNo": "113000003",
  "recommendations": [
    {
      "mainNumbers": [1, 2, 4, 5, 6, 18],
      "specialNumbers": null,
      "score": 0.25,
      "explanation": [
        "balanced 策略混合近期高頻與低頻號碼，資料基礎為 2 期開獎。",
        "最新參考期別為 113000002，日期 2024-01-05。",
        "號碼已依 大樂透 遊戲規則驗證。"
      ]
    }
  ],
  "disclaimer": "推薦號碼僅供娛樂與資料分析參考，不保證中獎。彩券開獎具有隨機性，請量力而為。"
}
```

Current implementation note:

```text
Recommendations are rule-based and deterministic. The balanced strategy mixes high-frequency and low-frequency numbers from the fixture-backed statistics endpoint, validates the final result through game-rule validation, and does not save guest results.
```

## API Rules

- API responses must include game rule metadata when it helps clients render number ranges safely.
- Recommendation endpoints must reject requests without accepted disclaimer.
- Authenticated recommendation saves must include user id, game id, strategy, model version, numbers, explanation, feature snapshot, and created time.
- Result checking must be deterministic and covered by tests for all supported games.
