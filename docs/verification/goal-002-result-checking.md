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
| Slice 2 base commit | `db022df6d4db7faddfe3b1103d19884396e2e971` |
| Slice 2 schema commit | `93c495480c89a4d1d260fe75069b1a75a55a4db2` |
| Slice 2 implementation commit | `f37ae5d1bc483fa175b131d8e3a27250177551d0` |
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

## Slice 2: Schema Assessment And Validation Hardening

Date: 2026-06-18

### Scope

- Recorded Goal-002 Slice 1 acceptance as pure domain result-checking only.
- Created Slice 2 strategy brief.
- Created detailed `recommendation_results` schema assessment.
- Expanded result-checking edge-case tests.
- Hardened unsupported game-code handling to return `ResultCheckingValidationError`.
- Updated `tjg-lottery-domain` result-checking gate.
- Kept migration, API, member UI, notifications, ML Ranker, remote download, scheduled import, automation, and production DB writes out of scope.

### Commands

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_result_checking.py -q
.\scripts\codex-check.ps1 -SkipInstall
```

### Results

| Check | Result |
| --- | --- |
| Targeted result-checking tests | Passed; 12 tests |
| Lint | Passed; Ruff all checks passed |
| Frontend lint | Passed |
| Python type check | Passed; mypy no issues in 22 source files |
| TypeScript type check | Passed for web and shared workspaces |
| Unit tests with coverage | Passed; 78 Python tests, 1 Starlette/httpx deprecation warning |
| Coverage summary | Total 88%; 1,557 statements, 130 missed, 292 branches, 70 partial branches |
| Result-checking domain coverage | 95% |
| Migration check | Passed; Alembic SQL dry-run through `20260618_0003_import_jobs` |
| Security scan | Passed; Bandit gate completed |
| Python dependency scan | Passed; no known vulnerabilities found |
| Node dependency scan | Gate completed with existing moderate Next/PostCSS advisory |

### Migration Status

Migration plan only; migration not applied.

No Alembic revision was added. No production database was accessed or written.

### Schema Gaps

Resolved in this slice:

- Detailed schema assessment exists at `docs/domain/recommendation-results-schema-assessment.md`.
- Required fields and missing fields are explicitly documented.
- Proposed migration shape is documented for a future approved slice.

Deferred:

- Actual `recommendation_results` migration.
- Repository implementation.
- Owner-scoped result-checking API.
- Batch result checking.
- Member UI and notifications.

### Residual Risks

- `recommendation_results` remains planning-only.
- The future API must test owner boundaries before reading or writing result rows.
- Matched-number snapshot representation remains a future design decision.
- Existing moderate Next/PostCSS advisory remains a tracked pre-production dependency risk; `npm audit fix --force` suggests a breaking downgrade and was not applied.

### Rubric Judge Verdict

Pass for Goal-002 Slice 2.

Scores:

- Backend requirement fit: 5
- Domain correctness: 5
- API / contract quality: 5, because no public API or contract changed
- Tests: 5
- Verification / release readiness: 5
- Security scope and tooling boundary: 5
- Recommendation randomness and claims boundary: 5

Critical failures: none.

Forbidden-scope confirmation:

- Goal-003: not started.
- Goal-004: not started.
- Member UI: not started.
- Notifications: not started.
- ML Ranker: not started.
- Remote official download: not started.
- Scheduled import: not started.
- Automation / unattended runner: not enabled.
- Production DB write: not performed.
- External tool execution: not performed.

### Strategy Self-Review

Strategy followed:

- Yes. Slice 2 stayed within backend/domain and docs-backed scope.

Deviations:

- None requiring strategy revision. The only code hardening was wrapping unsupported game-code validation into `ResultCheckingValidationError`.

Wasteful steps:

- None significant.

Risky steps:

- No high-risk steps. No migration, API, member data, external tools, automation, or production write occurred.

Validation evidence:

- Targeted result-checking tests passed.
- Full `.\scripts\codex-check.ps1 -SkipInstall` passed.
- Migration dry-run passed with no new migration.

Assumptions changed:

- The planned `recommendation_results` schema is confirmed insufficient for future owner-scoped API work without additional fields.

Strategy revision needed:

- No for Slice 2. Future persistence/API work must start from a new approved slice or revised Goal-002 scope.

Recommendation:

- Keep the strategy. Next work should request explicit approval before applying a migration or opening a public result-checking API.
