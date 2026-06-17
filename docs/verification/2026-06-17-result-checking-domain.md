# Verification Evidence: Result Checking Domain Slice

Date: 2026-06-17

## Scope

- Deterministic result-checking domain service.
- Prize-tier mapping for 大樂透, 威力彩, 今彩 539.
- Main-number and special/second-area hit counting.
- Validation for game mismatch and invalid selections.

## Commands

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_result_checking.py -q
.\.venv\Scripts\python -m ruff check apps/api/src apps/api/tests
.\.venv\Scripts\python -m mypy apps/api/src
.\scripts\codex-check.ps1 -SkipInstall
```

## Results

- Targeted result-checking tests: 5 passed.
- Full Codex check: passed.
- Python tests: 66 passed, 1 Starlette/httpx deprecation warning.
- Coverage summary: 86% total coverage.
- Result-checking domain coverage: 94%.
- Migration check: Alembic SQL dry-run passed through `20260617_0002`.
- Security scan: Bandit passed.
- Python dependency scan: no known vulnerabilities found.
- Node dependency scan: existing moderate Next/PostCSS advisory remains a tracked residual risk; `npm audit fix --force` suggests a breaking downgrade and was not applied.

## Residual Risks

- No public API endpoint yet.
- No persistence to `recommendation_results` yet.
- No batch member recommendation checking or notifications yet.
- Does not process promotional add-on prizes, 39/49 樂合彩, taxes, or redemption workflows.
- Actual winning and redemption must still follow official announcements.
