# Architecture

Architecture baseline note: `docs/architecture/tjg-system-design-spec.md` is the proposed system design baseline for product boundaries, probability baseline, official data governance, recommendation integrity, Agent governance, security/privacy, and verification expectations. `ADR-System-001` keeps this baseline in `Proposed` status until the adoption gates are closed.

## Target Shape

```text
Frontend
  Next.js / React / TypeScript
  Tailwind CSS
  Recharts or ECharts
        |
Backend API
  FastAPI
        |
Application Services
  Auth Service
  Lottery Data Service
  Recommendation Service
  Backtesting Service
  Notification Service
        |
Data Layer
  PostgreSQL
  Redis
  Object Storage
        |
ML Layer
  Python
  pandas
  scikit-learn
  LightGBM
  MLflow
        |
Jobs
  Data Import Job
  Feature Build Job
  Model Training Job
  Draw Result Sync Job
```

## Key Design Decisions

- Use frontend/backend separation so data import, recommendation, and backtesting logic stay server-side.
- Keep lottery game rules in database seed/config and expose them through API.
- Use PostgreSQL as the source of truth for draws, numbers, recommendations, users, and result checks.
- Use Redis for cache, rate limiting, and background job state.
- Keep ML logic in Python so feature engineering and model evaluation can share the same data stack.
- Persist model version and feature snapshot for every recommendation.

## Data Flow

```text
Scheduled or manual import
  -> download or load official history
  -> validate columns, draw numbers, dates, and number ranges
  -> normalize game code
  -> write lottery_draws and draw_numbers
  -> rebuild statistical features
  -> update cache
  -> check existing recommendations against new draws
  -> notify users when enabled
```

## Validation Requirements

| Check | Example |
| --- | --- |
| Number range | 大樂透 main numbers cannot exceed 49. |
| Number count | 今彩 539 must have exactly five main numbers. |
| Duplicate numbers | A draw cannot repeat the same main number. |
| Draw uniqueness | Same game and draw number cannot be imported twice. |
| Date format | Taiwan calendar dates must be converted to Gregorian dates. |
| Missing draw detection | Yearly data should be checked for missing draw periods. |
| Source tracking | Import source and import timestamp must be saved. |
