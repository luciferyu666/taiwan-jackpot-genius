# Verification Evidence: Official Import and Backtesting Slice

Date: 2026-06-17

## Scope

- Official-source registry and local CSV importer.
- Rejected-row reporting and duplicate detection.
- Optional local DB persistence via existing draw repository.
- Walk-forward backtesting with uniform-random baseline.
- CLI wrappers for import and backtest.

## Commands

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_official_import.py apps/api/tests/test_backtesting.py -q
.\scripts\import-official-draws.ps1 -Path apps\api\tests\fixtures\official-lottery-sample.csv
.\scripts\run-backtest.ps1 -GameCode lotto649
.\scripts\codex-check.ps1 -SkipInstall
```

## Results

- Targeted tests: 5 passed.
- Import CLI smoke: passed; sample fixture returned 3 accepted rows, 1 rejected row, and `persisted: false`.
- Backtest CLI smoke: passed; `lotto649` fixture returned 1 evaluation step with `uniform-random` baseline and recorded `trainingDrawNos`.
- Full Codex check: passed.
- Python tests: 61 passed, 1 Starlette/httpx deprecation warning.
- Coverage summary: 85% total coverage.
- Migration check: Alembic SQL dry-run passed through `20260617_0002`.
- Security scan: Bandit passed after documenting deterministic non-security RNG for backtesting baseline.
- Python dependency scan: no known vulnerabilities found.
- Node dependency scan: existing moderate Next/PostCSS advisory remains a tracked residual risk; `npm audit fix --force` suggests a breaking downgrade and was not applied.

## Residual Risks

- Remote official data download is not enabled.
- Production scheduled sync is not enabled.
- Import jobs, row-level audit tables, source checksums, model registry, and admin review UI remain future work.
- Backtesting is a local baseline only and does not imply guaranteed winning, prediction certainty, or investment return.
