# Taiwan Jackpot Genius

Taiwan Jackpot Genius is a Taiwan lottery data analysis and AI-assisted number recommendation platform. The product focuses on historical draw data, statistical insight, transparent recommendation logic, backtesting, user recommendation records, and responsible gaming guidance.

The project does not sell lottery tickets, place bets, redeem prizes, or claim guaranteed winning predictions. All recommendations are for entertainment and data analysis reference only.

## Workspace

This repository is designed as a long-term AI-assisted software development workspace.

```text
taiwan-jackpot-genius/
  apps/web/                Next.js / React frontend
  apps/api/                FastAPI backend API
  packages/shared/         Shared schemas, constants, and generated clients
  packages/config/         Shared lint, TypeScript, test, and tool configuration
  ml/                      Feature engineering, recommendation, and backtesting code
  data/                    Local development data only; raw/processed files are ignored
  infra/                   Docker, deployment, and infrastructure notes
  scripts/                 Automation and maintenance scripts
  tests/                   Cross-service and integration tests
  docs/                    Product, architecture, compliance, and planning docs
```

## Initial Scope

MVP supports three Taiwan computer lottery games:

| Game | Rule model | Jackpot combinations |
| --- | --- | --- |
| Lotto 6/49 | Pick 6 from 1-49, plus special number | 13,983,816 |
| Super Lotto 6/38 | Area 1 pick 6 from 1-38, Area 2 pick 1 from 1-8 | 22,085,448 |
| Daily Cash 539 | Pick 5 from 1-39 | 575,757 |

Game rules must live in backend configuration and database seed data, not hard-coded in frontend components.

## Product Principles

- Historical data must be source-tracked, validated, and reproducible.
- Recommendation logic must be explainable and versioned.
- Backtesting must compare strategies against a uniform random baseline.
- Copy must avoid claims such as "guaranteed winning", "precise prediction", or "cracking the lottery".
- Responsible gaming reminders, age notice, privacy controls, and account deletion are product requirements, not optional footer text.

## Planned Stack

- Frontend: Next.js, React, TypeScript, Tailwind CSS, Recharts or ECharts, TanStack Query, Zod.
- Backend: FastAPI, Python, PostgreSQL, Redis, SQLAlchemy, Alembic, Celery or RQ.
- ML/Data: pandas, NumPy, scikit-learn, LightGBM, MLflow, Great Expectations.
- DevOps: Docker Compose, GitHub Actions, Sentry, managed PostgreSQL, Cloudflare.

## Current Status

This repository currently contains the project workspace foundation, planning documents extracted from the local `Taiwan Jackpot Genius 開發計畫 v1.0.pdf` plan, and the first FastAPI vertical slice for game rules and selection validation.

Run the API tests:

```powershell
.\.venv\Scripts\python -m pytest apps/api
```
