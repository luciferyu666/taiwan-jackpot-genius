# Backtesting Workspace

This directory is reserved for Taiwan Jackpot Genius backtesting notebooks,
reports, and future strategy-evaluation artifacts.

The first executable baseline lives in the backend domain layer so it can share
typed lottery rules and be covered by the existing Python checks:

- `apps/api/src/tjg_api/domain/backtesting.py`
- `scripts/run-backtest.ps1`
- `docs/ml/backtesting-discipline.md`

Do not commit large generated reports, raw official lottery dumps, notebooks
with credentials, or production data exports here.
