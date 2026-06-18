# Verification Evidence: Goal-002 Result Checking Domain Rule Expansion

Date: 2026-06-18

## Scope

- Goal-002 remained the only immediate engineering mainline.
- Expanded result-checking domain tests for confirmed gaps from the Notion Goal-002 confirmation page.
- Added explicit `ResultCheckingService` wrapper while preserving the existing pure function.
- Added `ResultCheck.validation_warnings` for the future API/persistence mapping surface.
- Assessed the planned `recommendation_results` schema and did not apply a migration.

## Traceability

| Field | Value |
| --- | --- |
| Verified base commit | `780ffcac259f31128b9d7018fe0dd6d141132e71` |
| Implementation commit | `7d7bbdfd2075e2c7b8a9d88511ec9ccf1ba8438c` |
| CI run URL | Not available / local verification only |
| Notion Goal-002 mainline source | `https://app.notion.com/p/383baa9ca5ec80ec8af8dc8aeed64f7b` |
| Notion Goal-002 confirmation source | `https://app.notion.com/p/383baa9ca5ec80788b78c18743db0888` |
| Python version | `Python 3.12.10` |
| Node version | `v22.22.3` |
| npm version | `10.9.8` |
| `package-lock.json` SHA-256 | `785C531F4DAC359EC68A20ED68AC05EF3D09F334EBC858C88F0E55041A4AFEF3` |
| `apps/api/pyproject.toml` SHA-256 | `EED27950B1F5DE41FA3420EE7ADF3E6AABFD891EDA932944AF13686A99861238` |

## Commands

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_result_checking.py -q
.\scripts\codex-check.ps1 -SkipInstall
```

## Results

| Check | Result |
| --- | --- |
| Targeted result-checking tests | Passed; 8 tests |
| Lint | Passed; Ruff all checks passed |
| Frontend lint | Passed |
| Python type check | Passed; mypy no issues in 22 source files |
| TypeScript type check | Passed for web and shared workspaces |
| Unit tests with coverage | Passed; 74 Python tests, 1 Starlette/httpx deprecation warning |
| Coverage summary | Total 88%; 1,554 statements, 130 missed, 292 branches, 70 partial branches |
| Result-checking domain coverage | 95% |
| Migration check | Passed; Alembic SQL dry-run through `20260618_0003_import_jobs` |
| Security scan | Passed; Bandit gate completed |
| Python dependency scan | Passed; no known vulnerabilities found |
| Node dependency scan | Gate completed with existing moderate Next/PostCSS advisory |

## Schema Assessment

`recommendation_results` persistence schema was assessed and migration was not applied.

Current planning schema covers:

- `recommendation_id`
- `draw_id`
- `main_hit_count`
- `special_hit_count`
- `prize_tier`
- `checked_at`
- unique `(recommendation_id, draw_id)`

Current planning schema is insufficient for a future owner-scoped result-checking API because it does not explicitly preserve:

- `game_code`
- `is_winning`
- `result_source`
- matched-number snapshots
- model-version or audit context

## Residual Risks

- No public `POST /api/recommendations/{id}/check` endpoint yet.
- No `recommendation_results` migration or repository yet.
- No batch member recommendation result-checking job yet.
- No member result-checking UI or notification flow yet.
- Promotional add-on prizes, 樂合彩, tax, redemption, payout distribution, and official rule-change handling remain out of scope.
- Existing moderate Next/PostCSS advisory remains a tracked pre-production dependency risk; `npm audit fix --force` suggests a breaking downgrade and was not applied.

## Rubric Judge Verdict

Pass for Goal-002 domain-rule expansion.

The change stayed inside the active Goal-002 domain-rule scope, preserved non-goals, kept API/persistence/member UI/notification/automation work deferred, and produced targeted plus full verification evidence.
