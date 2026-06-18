# API Contract

Initial API paths are planned under `/api`.

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/api/games` | Get supported games and rule metadata. |
| `GET` | `/api/games/{code}/draws` | Query historical draws. |
| `GET` | `/api/games/{code}/stats` | Get statistical summaries. |
| `POST` | `/api/recommendations` | Generate recommendation numbers. |
| `GET` | `/api/recommendations/me` | Get my recommendation records. |
| `POST` | `/api/recommendations/{recommendation_id}/check` | Local/test owner-scoped recommendation result checking. |
| `GET` | `/api/recommendations/{recommendation_id}/result` | Local/test owner-scoped recommendation result read. |
| `GET` | `/api/backtests/{strategy}` | Get strategy backtest results. |
| `POST` | `/api/auth/register` | Register account. |
| `POST` | `/api/auth/login` | Log in. |
| `POST` | `/api/auth/logout` | Log out. |
| `GET` | `/api/me` | Get current user profile. |
| `DELETE` | `/api/me` | Delete account and personal data. |

## Auth

`POST /api/auth/register`

Rules:

- `email` is normalized to lowercase.
- `password` must be at least 8 characters.
- `ageConfirmed` must be `true`.
- `termsAccepted` must be `true`.
- Current default role is `member`.

```json
{
  "email": "member@example.com",
  "password": "correct-horse-battery",
  "displayName": "TJ 情報員",
  "ageConfirmed": true,
  "termsAccepted": true
}
```

Response:

```json
{
  "accessToken": "signed-bearer-token",
  "tokenType": "bearer",
  "expiresIn": 3600,
  "user": {
    "id": "uuid",
    "email": "member@example.com",
    "displayName": "TJ 情報員",
    "role": "member",
    "isEmailVerified": false,
    "createdAt": "2026-06-17T00:00:00+00:00"
  }
}
```

`POST /api/auth/login`

```json
{
  "email": "member@example.com",
  "password": "correct-horse-battery"
}
```

The login response uses the same shape as registration.

`GET /api/me`

Requires:

```text
Authorization: Bearer <accessToken>
```

Current implementation note:

```text
MVP auth uses PBKDF2-HMAC password hashes and signed bearer tokens. OAuth, email verification, refresh tokens, logout token revocation, password reset, account deletion/export, production rate limiting, and full consent history remain future work.
```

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
Recommendations are rule-based and deterministic. The balanced strategy mixes high-frequency and low-frequency numbers from the fixture-backed statistics endpoint and validates the final result through game-rule validation. Guest requests are not saved. Requests with a valid bearer token save one recommendation record per generated recommendation item.
```

## My Recommendation Records

`GET /api/recommendations/me`

Requires:

```text
Authorization: Bearer <accessToken>
```

Query parameters:

| Parameter | Type | Required | Notes |
| --- | --- | --- | --- |
| `limit` | number | No | Defaults to 20. Allowed range is 1-100. |

Response:

```json
[
  {
    "id": "uuid",
    "gameCode": "lotto649",
    "strategy": "balanced",
    "modelVersion": "rules-v0.1.0",
    "targetDrawNo": "113000003",
    "mainNumbers": [1, 2, 4, 5, 6, 18],
    "specialNumbers": null,
    "score": 0.25,
    "explanation": [
      "balanced 策略混合近期高頻與低頻號碼，資料基礎為 2 期開獎。"
    ],
    "disclaimer": "推薦號碼僅供娛樂與資料分析參考，不保證中獎。彩券開獎具有隨機性，請量力而為。",
    "disclaimerAccepted": true,
    "createdAt": "2026-06-17T00:00:00+00:00"
  }
]
```

## API Rules

- API responses must include game rule metadata when it helps clients render number ranges safely.
- Recommendation endpoints must reject requests without accepted disclaimer.
- Authenticated recommendation saves must include user id, game id, strategy, model version, numbers, explanation, feature snapshot, and created time.
- Recommendation record APIs must require bearer auth and must not expose password hashes, token secrets, or other members' records.
- Result checking must be deterministic and covered by tests for all supported games.

Current implementation note:

```text
The result-checking domain service exists and covers 大樂透, 威力彩, and 今彩 539 prize-tier matching. Local/test recommendation_results persistence and local/test check-and-persist orchestration exist behind backend services. `POST /api/recommendations/{recommendation_id}/check` is implemented as a local/test owner-scoped compute-and-persist slice with owner-boundary API tests. `GET /api/recommendations/{recommendation_id}/result` is implemented as a local/test owner-scoped read slice that reads existing persisted results only. Batch checking, member UI, notification workflow, production result-checking release, production auth hardening, rate limiting, audit logging, and frontend client consumption remain deferred.
```
