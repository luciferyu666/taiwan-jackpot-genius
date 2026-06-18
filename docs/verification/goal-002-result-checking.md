# Verification Evidence: Goal-002 Result Checking Domain Rule Expansion

Date: 2026-06-18

## Scope

- Goal-002 remained the only immediate engineering mainline.
- Expanded result-checking domain tests for confirmed gaps from the Notion Goal-002 confirmation page.
- Added explicit `ResultCheckingService` wrapper while preserving the existing pure function.
- Added `ResultCheck.validation_warnings` for the future API/persistence mapping surface.
- Assessed the planned `recommendation_results` schema, added local/test
  persistence in Slice 3, and added local/test check-and-persist orchestration in
  Slice 4.
- Added draft-only API contract, owner-boundary test plan, and Auth/RBAC
  readiness assessment in Slice 5.
- Added local/test owner-scoped `POST /api/recommendations/{id}/check` API,
  owner-boundary API tests, and FastAPI schemas in Slice 6.
- Added local/test owner-scoped
  `GET /api/recommendations/{id}/result` API and read owner-boundary API tests
  in Slice 7.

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

- Local/test `POST /api/recommendations/{id}/check` endpoint exists.
- Local/test `GET /api/recommendations/{id}/result` endpoint exists.
- No production result-checking API release yet.
- Local/test `recommendation_results` migration and repository exist.
- Local/test check-and-persist orchestration service exists.
- No batch member recommendation result-checking job yet.
- No member result-checking UI or notification flow yet.
- Promotional add-on prizes, 樂合彩, tax, redemption, payout distribution, and official rule-change handling remain out of scope.
- Existing moderate Next/PostCSS advisory remains a tracked pre-production dependency risk; `npm audit fix --force` suggests a breaking downgrade and was not applied.

## Rubric Judge Verdict

Pass for Goal-002 domain-rule expansion.

The change stayed inside the active Goal-002 domain-rule scope, preserved
non-goals, kept production API release/member UI/notification/automation work
deferred, and produced targeted plus full verification evidence.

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

## Slice 3: Local Recommendation Results Persistence Vertical Slice

Date: 2026-06-18

### Scope

- Created Slice 3 strategy brief for local/test persistence only.
- Added Alembic revision `20260618_0004_recommendation_results`.
- Added `RecommendationResultModel`.
- Added `RecommendationResultsRepository`.
- Added persistence tests for create, retrieve, special hit, second-area hit,
  duplicate prevention, local migration, no production DB dependency, and domain
  object immutability.
- Kept `ResultCheckingService` pure and persistence-free.
- Kept public API, member UI, notifications, ML Ranker, remote download,
  scheduled import, automation, production DB writes, and external tools out of
  scope.

### Traceability

| Field | Value |
| --- | --- |
| Slice 3 base commit | `14bde8bca9becbf37fd444cada4e9f70d0de718b` |
| Slice 3 strategy commit | `9c5e8b6f64a5f00f3e4996f72f40cd567c6045a6` |
| Slice 3 persistence commit | `7da38e3f2ffdb33c52e8f1393ab59a5afb556127` |
| CI run URL | Not available / local verification only |

### Commands

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_results_persistence.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_result_checking.py -q
npm run typecheck:shared
.\scripts\codex-check.ps1 -SkipInstall
```

### TDD Red Evidence

Initial targeted test run failed before implementation with:

```text
ModuleNotFoundError: No module named 'tjg_api.persistence.recommendation_results'
```

This was the expected red state because the repository did not exist yet.

### Results

| Check | Result |
| --- | --- |
| Targeted recommendation-result persistence tests | Passed; 5 tests |
| Targeted result-checking tests | Passed; 12 tests |
| Lint | Passed; Ruff all checks passed |
| Frontend lint | Passed |
| Python type check | Passed; mypy no issues in 23 source files |
| TypeScript type check | Passed for web and shared workspaces |
| Unit tests with coverage | Passed; 83 Python tests, 2 warnings |
| Coverage summary | Total 88%; 1,665 statements, 140 missed, 314 branches, 78 partial branches |
| Result-checking domain coverage | 95% |
| Recommendation-results repository coverage | 83% |
| Migration check | Passed; Alembic SQL dry-run through `20260618_0004_recommendation_results` |
| Security scan | Passed; Bandit gate completed |
| Python dependency scan | Passed; no known vulnerabilities found |
| Node dependency scan | Gate completed with existing moderate Next/PostCSS advisory |

Warnings:

- Existing Starlette/httpx TestClient deprecation warning.
- Alembic config deprecation warning for missing `path_separator`; migration
  succeeded.

### Migration Status

Alembic migration added for local/test persistence only.

No production database was accessed or written. The migration was verified by
local SQLite upgrade in the repository test and by project Alembic SQL dry-run.

### Repository Status

Implemented:

- `create` recommendation result.
- `get_by_id`.
- `list_by_recommendation_id`.
- `get_by_recommendation_and_draw`.
- Duplicate prevention for `(recommendation_id, draw_id)`.
- `result_source` preservation.
- `game_code`, hit counts, `special_hit`, `second_area_hit`, `prize_tier`,
  `is_winning`, matched-number snapshots, `checked_at`, and `created_at`
  persistence.

Architecture boundary:

- `ResultCheckingService` computes `ResultCheck`.
- `RecommendationResultsRepository` persists `ResultCheck`-derived data.
- No direct dependency from domain service to repository.

### Schema Gaps

Resolved in this slice:

- `recommendation_results` migration exists for local/test persistence.
- `game_code` is persisted.
- `is_winning` is persisted.
- `result_source` is persisted.
- `special_hit` and `second_area_hit` are explicit booleans.
- `matched_main_numbers` and `matched_special_numbers` are persisted as JSON
  snapshots.
- Duplicate `(recommendation_id, draw_id)` result policy is enforced.

Deferred:

- Owner-scoped public API.
- Member result-checking UI.
- Batch checking.
- Notifications.
- Production database migration/application policy.
- Whether future production schema copies `model_version` and `rule_version`
  into result rows or resolves them through immutable joins.
- PostgreSQL JSONB / normalized child-row decision for matched-number snapshots.

### Residual Risks

- Future API must enforce own-user access before reading or writing result rows.
- Repository currently validates referenced recommendation/draw existence and
  draw/result game/draw number matching, but it does not enforce user ownership
  because no public API is in scope.
- Existing moderate Next/PostCSS advisory remains a tracked pre-production
  dependency risk; `npm audit fix --force` suggests a breaking downgrade and was
  not applied.
- Alembic `path_separator` warning is non-blocking but should be cleaned up in a
  future migration-quality pass.

### Rubric Judge Verdict

Pass for Goal-002 Slice 3.

Scores:

- Backend requirement fit: 5
- Domain correctness: 5
- API / contract quality: 5, because no public API or shared contract changed
- Tests: 5
- Verification / release readiness: 5
- Security/privacy boundary: 4, because owner-scoped access remains correctly
  deferred rather than partially implemented
- Recommendation randomness and claims boundary: 5

Critical failures: none.

Forbidden-scope confirmation:

- Goal-003: not started.
- Goal-004: not started.
- Public API endpoint: not added.
- Member UI: not started.
- Notifications: not started.
- ML Ranker: not started.
- Remote official download: not started.
- Scheduled import: not started.
- Automation / unattended runner: not enabled.
- Production DB write: not performed.
- External tool execution: not performed.
- Recommendation generation logic: not changed.

### Strategy Self-Review

Strategy followed:

- Yes. Slice 3 stayed within local/test persistence and docs-backed scope.

Deviations:

- The implemented schema also stores matched-number JSON snapshots because the
  Slice 2 assessment identified them as audit-relevant and they are directly
  available from `ResultCheck`.

Wasteful steps:

- None significant.

Risky steps:

- Alembic migration was added, but only as local/test persistence and verified
  through local migration checks. No production DB write occurred.

Validation evidence:

- Targeted persistence tests passed.
- Targeted result-checking tests passed.
- Full `.\scripts\codex-check.ps1 -SkipInstall` passed.
- Migration dry-run passed through the new revision.

Assumptions changed:

- The `recommendation_results` schema is no longer planning-only for local/test
  persistence. It remains not exposed through any public/member API.

Strategy revision needed:

- No for Slice 3. Future work must start a new slice before API/member/batch
  integration.

Recommendation:

- Keep the strategy. The next bounded Goal-002 slice should be owner-scoped API
  planning/tests or batch-check planning, but only after explicit approval.

## Slice 4: Local Check-And-Persist Orchestration Service

Date: 2026-06-18

### Scope

- Created Slice 4 strategy brief for backend-local orchestration only.
- Added `RecommendationResultCheckingService`.
- Added service package `tjg_api.services`.
- Added orchestration tests for losing result, winning result, Lotto special hit,
  Super Lotto second-area hit, unsupported game rejection, duplicate
  recommendation/draw rejection, result source preservation, no production DB
  dependency, no API route dependency, and no member ownership assumptions.
- Kept `ResultCheckingService` pure and persistence-independent.
- Kept public API, owner-scoped API, member UI, notifications, ML Ranker, batch
  checking, remote download, scheduled import, automation, production DB writes,
  external tools, auth/RBAC, frontend code, and recommendation generation changes
  out of scope.

### Traceability

| Field | Value |
| --- | --- |
| Slice 4 base commit | `f2c5a5e5365bee2fab1f08d348531b9fea3386df` |
| Slice 4 strategy commit | `0ba6dc3e354039f547652a301cc85c676b9d03c3` |
| Slice 4 service commit | `d96a8dceb428e5739cc5195e85b8b0244e257197` |
| CI run URL | Not available / local verification only |

### Commands

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_result_checking_service.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_results_persistence.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_result_checking.py -q
.\scripts\codex-check.ps1 -SkipInstall
```

### TDD Red Evidence

Initial targeted service test run failed before implementation with:

```text
ModuleNotFoundError: No module named 'tjg_api.services'
```

This was the expected red state because the service package did not exist yet.

### Results

| Check | Result |
| --- | --- |
| Targeted orchestration service tests | Passed; 8 tests |
| Targeted recommendation-result persistence tests | Passed; 5 tests |
| Targeted result-checking tests | Passed; 12 tests |
| Lint | Passed; Ruff all checks passed |
| Frontend lint | Passed |
| Python type check | Passed; mypy no issues in 25 source files |
| Shared TypeScript type check | Passed; `npm run typecheck:shared` |
| TypeScript type check | Passed for web and shared workspaces |
| Unit tests with coverage | Passed; 91 Python tests, 2 warnings |
| Coverage summary | Total 88%; 1,679 statements, 139 missed, 314 branches, 77 partial branches |
| Result-checking domain coverage | 95% |
| Recommendation-results repository coverage | 85% |
| Service-layer coverage | Complete coverage; omitted from coverage table by complete-file skip |
| Migration check | Passed; Alembic SQL dry-run through `20260618_0004_recommendation_results` |
| Security scan | Passed; Bandit gate completed |
| Python dependency scan | Passed; no known vulnerabilities found |
| Node dependency scan | Gate completed with existing moderate Next/PostCSS advisory |

Warnings:

- Existing Starlette/httpx TestClient deprecation warning.
- Alembic config deprecation warning for missing `path_separator`; migration
  succeeded.

### Migration Status

No new migration added in Slice 4.

Alembic migration dry-run still passes through
`20260618_0004_recommendation_results`. No production database was accessed or
written.

### Orchestration Service Status

Implemented:

- Accepts `recommendation_id`.
- Accepts `draw_id`.
- Accepts `game_code`.
- Accepts recommendation main and special numbers.
- Accepts draw number, draw date, draw main and special numbers, and draw
  source.
- Accepts `result_source`.
- Uses `ResultCheckingService` to compute `ResultCheck`.
- Uses `RecommendationResultsRepository` to persist the computed result.
- Returns `RecommendationResultRecord`.

Architecture boundary:

- `ResultCheckingService` remains pure domain logic.
- `RecommendationResultsRepository` remains persistence-only.
- `RecommendationResultCheckingService` coordinates the two.
- No HTTP route, Pydantic schema, shared TypeScript contract, auth/RBAC, member
  owner boundary, batch checking, notification, automation, or database session
  factory was added.

### Residual Risks

- Future public API must still enforce authenticated own-user access before
  using this orchestration service.
- Future API must decide how draw records are selected and validated from DB
  instead of passing explicit draw fields.
- Batch checking remains unimplemented and must not run over real member records
  without explicit approval.
- Existing moderate Next/PostCSS advisory remains a tracked pre-production
  dependency risk; `npm audit fix --force` suggests a breaking downgrade and was
  not applied.
- Alembic `path_separator` warning is non-blocking but should be cleaned up in a
  future migration-quality pass.

### Rubric Judge Verdict

Pass for Goal-002 Slice 4.

Scores:

- Backend requirement fit: 5
- Domain correctness: 5
- API / contract quality: 5, because no public API or shared contract changed
- Tests: 5
- Verification / release readiness: 5
- Security/privacy boundary: 4, because owner-scoped access remains correctly
  deferred rather than partially implemented
- Recommendation randomness and claims boundary: 5

Critical failures: none.

Forbidden-scope confirmation:

- Goal-003: not started.
- Goal-004: not started.
- Public API endpoint: not added.
- Owner-scoped API: not added.
- Member UI: not started.
- Notifications: not started.
- ML Ranker: not started.
- Batch checking: not started.
- Remote official download: not started.
- Scheduled import: not started.
- Automation / unattended runner: not enabled.
- Production DB write: not performed.
- External tool execution: not performed.
- Auth/RBAC logic: not added.
- Frontend code: not added.
- Recommendation generation logic: not changed.

### Strategy Self-Review

Strategy followed:

- Yes. Slice 4 stayed within backend-local check-and-persist orchestration.

Deviations:

- None requiring strategy revision.

Wasteful steps:

- None significant.

Risky steps:

- No high-risk steps. No migration, API, auth/RBAC, member data export,
  external tools, automation, or production write occurred.

Validation evidence:

- Targeted orchestration service tests passed.
- Targeted persistence tests passed.
- Targeted result-checking tests passed.
- Full `.\scripts\codex-check.ps1 -SkipInstall` passed.
- Migration dry-run passed with no new migration.

Assumptions changed:

- Goal-002 now has a local/test orchestration layer in addition to pure domain
  logic and repository persistence. It still has no public/member API.

Strategy revision needed:

- No for Slice 4. Future work must start a new slice before API/member/batch
  integration.

Recommendation:

- Keep the strategy. The next bounded Goal-002 slice should be owner-scoped API
  planning/tests, or batch-check planning if explicitly approved.

## Slice 5: API Contract Draft And Owner-Boundary Test Plan

Date: 2026-06-18

### Scope

- Created Slice 5 strategy brief for API contract / owner-boundary planning
  only.
- Created draft-only recommendation result-checking API contract.
- Created owner-boundary test plan required before API implementation.
- Created Auth/RBAC readiness assessment for result-checking.
- Updated API contract index, Goal/WBS/project-state docs, and memory.
- Kept route implementation, Pydantic schemas, shared TypeScript contracts,
  Auth/RBAC implementation, member UI, notifications, ML Ranker, batch checking,
  remote download, scheduled import, automation, migrations, production DB
  writes, external tools, frontend code, and recommendation generation changes
  out of scope.

### Traceability

| Field | Value |
| --- | --- |
| Slice 5 base commit | `75ff7a8b44e89fdd2bbc93c36840d623fd336a0c` |
| Slice 5 strategy commit | `3702028f6048a979e22483f98300980921b38874` |
| Slice 5 API contract commit | `6074dd43246771b046eaa0702d7f25c9191088ba` |
| Slice 5 security planning commit | `6172c9d770e7d8e723d6f9875131e092d79b5d2f` |
| CI run URL | Not available / local verification only |

### Created Documents

- `docs/goals/goal-002-recommendation-result-checking/slice-5-api-contract-owner-boundary-strategy-brief.md`
- `docs/api/recommendation-result-checking-api-contract.md`
- `docs/security/recommendation-result-owner-boundary-test-plan.md`
- `docs/security/auth-rbac-readiness-for-result-checking.md`

### API Contract Draft Status

Status: draft only.

Proposed future endpoints:

- `POST /api/recommendations/{recommendation_id}/check`
- `GET /api/recommendations/{recommendation_id}/result`

Implementation status:

- Deferred.

Contract decisions:

- Bearer authentication is required.
- The current user must own the saved recommendation before result checking,
  result reading, or result persistence.
- The API must use saved recommendation numbers; clients must not submit
  replacement number payloads.
- Request body is allowed only as a draw selector.
- Draft duplicate-result policy is `409 Conflict` for duplicate
  `(recommendation_id, draw_id)` until an idempotent policy is explicitly
  approved.
- Privacy-first cross-user direct-ID behavior should return generic `404` by
  default; explicit `403` for not-owned recommendations requires a later policy
  decision.
- API JSON should use camelCase to match current API style while preserving the
  required canonical fields.

### Owner-Boundary Test Plan Status

Status: required before implementation.

Required future tests cover:

- Unauthenticated rejection.
- Invalid token rejection.
- User A cannot check User B's recommendation.
- User A cannot read User B's recommendation result.
- Admin and service-account behavior explicitly deferred.
- Wrong-game draw rejection.
- Future-draw rejection.
- Duplicate result behavior.
- No overwrite without policy.
- No cross-user metadata leakage.
- No sensitive log output.
- No batch checking or notification side effects.

### Auth/RBAC Readiness Assessment

Conclusion:

- Current MVP auth and `recommendations.user_id` ownership are sufficient for
  local owner-boundary API design and tests.
- Result ownership can be inherited through
  `recommendation_results.recommendation_id -> recommendations.id ->
  recommendations.user_id`.
- `RecommendationResultCheckingService` and
  `RecommendationResultsRepository` do not enforce ownership today; the future
  API/application boundary must load the recommendation by
  `(recommendation_id, current_user.id)` before calling the orchestration
  service.
- API implementation should remain deferred until owner-boundary tests and final
  API policies are approved.
- Production release remains blocked by auth hardening such as JWT secret gate,
  refresh/logout revocation or reviewed auth provider, password reset/email
  verification policy, rate limiting, audit logging, account deletion/export,
  and browser auth hardening.

### Commands

```powershell
git diff --check
.\scripts\codex-check.ps1 -SkipInstall
```

### Results

| Check | Result |
| --- | --- |
| Markdown / diff whitespace | Passed; `git diff --check` produced no output |
| Lint | Passed; Ruff all checks passed |
| Frontend lint | Passed |
| Python type check | Passed; mypy no issues in 25 source files |
| TypeScript type check | Passed for web and shared workspaces |
| Unit tests with coverage | Passed; 91 Python tests, 2 warnings |
| Coverage summary | Total 88%; 1,679 statements, 139 missed, 314 branches, 77 partial branches |
| Migration check | Passed; Alembic SQL dry-run through `20260618_0004_recommendation_results` |
| Security scan | Passed; Bandit gate completed |
| Python dependency scan | Passed; no known vulnerabilities found |
| Node dependency scan | Gate completed with existing moderate Next/PostCSS advisory |

Warnings:

- Existing Starlette/httpx TestClient deprecation warning.
- Alembic config deprecation warning for missing `path_separator`; migration
  succeeded.

### Migration Status

No new migration added in Slice 5.

Alembic migration dry-run still passes through
`20260618_0004_recommendation_results`. No production database was accessed or
written.

### Residual Risks

- No owner-scoped result-checking API implementation exists yet.
- Owner-boundary API tests are planned but not implemented yet.
- Final cross-user response status must be decided before implementation:
  privacy-first `404` or explicit `403`.
- Duplicate-result behavior must be finalized before implementation: draft
  `409 Conflict` or idempotent existing-result return.
- Draw selector policy must be finalized before implementation: `drawId`,
  `drawNo`, or both.
- Future-draw rejection must be implemented and tested in the API slice.
- Production auth hardening remains deferred.
- Existing moderate Next/PostCSS advisory remains a tracked pre-production
  dependency risk; `npm audit fix --force` suggests a breaking downgrade and was
  not applied.
- Alembic `path_separator` warning is non-blocking but should be cleaned up in a
  future migration-quality pass.

### Rubric Judge Verdict

Pass for Goal-002 Slice 5 documentation and planning scope.

Rubrics used:

- `docs/agent/rubrics/backend-feature-rubric.md`
- `docs/agent/rubrics/security-review-rubric.md`

Scores:

- Requirement fit: 5
- Domain correctness: 5
- API / contract quality: 5
- Tests / test planning: 4, because this slice intentionally creates the test
  plan rather than executable API tests
- Verification / release readiness: 5
- Security scope and threat model: 5
- Data protection: 5
- Access control: 4, because implementation is correctly deferred until tests
  are added
- Supply-chain / tooling: 5

Critical failures: none.

Forbidden-scope confirmation:

- Goal-003: not started.
- Goal-004: not started.
- Public API endpoint: not added.
- Owner-scoped API implementation: not added.
- Member UI: not started.
- Notifications: not started.
- ML Ranker: not started.
- Batch checking: not started.
- Remote official download: not started.
- Scheduled import: not started.
- Automation / unattended runner: not enabled.
- Production DB write: not performed.
- External tool execution: not performed.
- Auth/RBAC implementation: not added.
- Frontend code: not added.
- Recommendation generation logic: not changed.
- Migration: not added.

### Strategy Self-Review

Strategy followed:

- Yes. Slice 5 stayed within API contract and owner-boundary planning.

Deviations:

- None requiring strategy revision.

Wasteful steps:

- None significant.

Risky steps:

- No runtime-risky steps. No route, schema, auth/RBAC, migration, frontend,
  automation, external tool, or production write occurred.

Validation evidence:

- `git diff --check` passed.
- Full `.\scripts\codex-check.ps1 -SkipInstall` passed.
- Migration dry-run passed with no new migration.

Assumptions changed:

- Goal-002 now has a draft owner-scoped API contract and explicit owner-boundary
  test plan, but still has no result-checking HTTP endpoint.

Strategy revision needed:

- No for Slice 5. Future API implementation must start a new approved slice and
  write owner-boundary tests first.

Recommendation:

- Next bounded slice should be `Goal-002 Slice 6: Owner-Boundary API Tests +
  Route Implementation`, but only after explicit approval of cross-user status,
  duplicate-result, draw-selector, and future-draw policies.

## Slice 6: Owner-Boundary Tests And Local API Implementation

Date: 2026-06-18

### Scope

- Created Slice 6 strategy brief for owner-boundary API implementation.
- Added failing owner-boundary API tests before route implementation.
- Implemented `POST /api/recommendations/{recommendation_id}/check` as a
  local/test FastAPI vertical slice.
- Added request and response schemas for the local/test API surface.
- Added shared TypeScript API request/response types.
- Preserved existing service boundaries:
  - `ResultCheckingService` remains pure domain logic.
  - `RecommendationResultsRepository` remains persistence-only.
  - `RecommendationResultCheckingService` remains orchestration.
  - The route handles HTTP auth, owner lookup, draw lookup, request mapping,
    and HTTP error mapping.
- Kept `GET /api/recommendations/{recommendation_id}/result`, member UI,
  notifications, ML Ranker, batch checking, remote download, scheduled import,
  automation, Auth/RBAC hardening, frontend code, production release, and
  production DB writes out of scope.

### Traceability

| Field | Value |
| --- | --- |
| Slice 6 base commit | `7645ec8a3b3923a425683c0aaae473159ee97814` |
| Slice 6 strategy commit | `ac69ce717a3016091543ea113e368d81a2f21237` |
| Slice 6 red-test commit | `651b058aeeee0c1f32837079b244bdc4d1067fa1` |
| Slice 6 API implementation commit | `1dd21502b915f55034e004681b7c9eef05f39cbf` |
| CI run URL | Not available / local verification only |
| Python version | `Python 3.12.10` |
| Node version | `v22.22.3` |
| npm version | `10.9.8` |
| `package-lock.json` SHA-256 | `785C531F4DAC359EC68A20ED68AC05EF3D09F334EBC858C88F0E55041A4AFEF3` |
| `apps/api/pyproject.toml` SHA-256 | `EED27950B1F5DE41FA3420EE7ADF3E6AABFD891EDA932944AF13686A99861238` |

### Files

- `docs/goals/goal-002-recommendation-result-checking/slice-6-owner-boundary-api-strategy-brief.md`
- `apps/api/tests/test_recommendation_result_checking_api.py`
- `apps/api/src/tjg_api/main.py`
- `apps/api/src/tjg_api/schemas.py`
- `packages/shared/src/api-schemas.ts`
- `packages/shared/src/index.ts`
- `docs/api/recommendation-result-checking-api-contract.md`
- `docs/security/recommendation-result-owner-boundary-test-plan.md`
- `docs/security/auth-rbac-readiness-for-result-checking.md`

### TDD Red Evidence

Command:

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_result_checking_api.py -q
```

Result before implementation:

- `10 failed, 2 passed`.
- Failures were expected because
  `POST /api/recommendations/{recommendation_id}/check` did not exist yet.
- Representative failure mode: route returned FastAPI `404 Not Found` instead
  of the expected auth, owner-boundary, validation, and duplicate-result
  responses.

### Implemented API Behavior

- Requires bearer authentication.
- Allows local/test member result checking and rejects non-member operator
  access.
- Loads the saved recommendation by `(recommendation_id, current_user.id)`
  before resolving a draw or persisting a result.
- Returns generic `404` for cross-user direct-ID access.
- Accepts `drawId` or `drawNo`; if both are supplied, they must identify the
  same draw.
- Rejects unsupported `gameCode`, wrong-game draw, future draw, duplicate
  result, and request body attempts to override saved recommendation fields.
- Uses the saved recommendation numbers and model version.
- Uses server-side draw source as `resultSource`.
- Returns camelCase response fields with `validationWarnings`.

### Commands

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_result_checking_api.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_result_checking_service.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_results_persistence.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_result_checking.py -q
.\scripts\codex-check.ps1 -SkipInstall
```

### Results

| Check | Result |
| --- | --- |
| Targeted API tests | Passed; 12 tests |
| Targeted orchestration tests | Passed; 8 tests |
| Targeted persistence tests | Passed; 5 tests |
| Targeted result-checking tests | Passed; 12 tests |
| Lint | Passed; Ruff all checks passed |
| Frontend lint | Passed |
| Python type check | Passed; mypy no issues in 25 source files |
| TypeScript type check | Passed for web and shared workspaces |
| Unit tests with coverage | Passed; 103 Python tests, 2 warnings |
| Coverage summary | Total 88%; 1,795 statements, 150 missed, 344 branches, 85 partial branches |
| FastAPI route coverage | `apps/api/src/tjg_api/main.py` 87% |
| Result-checking domain coverage | `apps/api/src/tjg_api/domain/result_checking.py` 95% |
| Recommendation results repository coverage | `apps/api/src/tjg_api/persistence/recommendation_results.py` 85% |
| Migration check | Passed; Alembic SQL dry-run through `20260618_0004_recommendation_results` |
| Security scan | Passed; Bandit gate completed |
| Python dependency scan | Passed; no known vulnerabilities found |
| Node dependency scan | Gate completed with existing moderate Next/PostCSS advisory |

Warnings:

- Existing Starlette/httpx TestClient deprecation warning.
- Alembic config deprecation warning for missing `path_separator`; migration
  succeeded.

### Migration Status

No new migration added in Slice 6.

Alembic migration dry-run still passes through
`20260618_0004_recommendation_results`. No production database was accessed or
written.

### Auth / RBAC Readiness

- Existing bearer-token auth and current-user lookup are sufficient for the
  local/test owner-boundary API slice.
- Route-level owner lookup by `(recommendation_id, current_user.id)` prevents
  cross-user result checking before draw lookup or persistence.
- The endpoint is not production-ready until JWT secret gate, refresh/logout
  revocation or reviewed auth provider, password reset/email verification
  policy, rate limiting, audit logging, account deletion/export, and browser
  auth hardening are addressed.

### Residual Risks

- Slice 6 closed before the read API; Slice 7 below adds it.
- Member UI and notifications remain deferred.
- Batch checking remains deferred.
- Admin and service-account result-checking policies remain deferred.
- Production auth/RBAC hardening remains deferred.
- Frontend client helper and UI consumption for this endpoint remain deferred
  until a frontend consumer is approved.
- Existing moderate Next/PostCSS advisory remains a tracked pre-production
  dependency risk; `npm audit fix --force` suggests a breaking downgrade and was
  not applied.
- Alembic `path_separator` warning is non-blocking but should be cleaned up in a
  future migration-quality pass.

### Rubric Judge Verdict

Pass for Goal-002 Slice 6 local/test API implementation.

Rubrics used:

- `docs/agent/rubrics/backend-feature-rubric.md`
- `docs/agent/rubrics/security-review-rubric.md`

Scores:

- Requirement fit: 5
- Domain correctness: 5
- API / contract quality: 5
- Tests / test planning: 5
- Verification / release readiness: 4, because production release is
  intentionally deferred
- Security scope and threat model: 5
- Data protection: 5
- Access control: 5 for local/test owner-boundary behavior
- Supply-chain / tooling: 5

Critical failures: none.

Forbidden-scope confirmation:

- Goal-003: not started.
- Goal-004: not started.
- Member UI: not started.
- Notifications: not started.
- ML Ranker: not started.
- Batch checking: not started.
- Read API: not added in Slice 6; added in Slice 7 below.
- Remote official download: not started.
- Scheduled import: not started.
- Automation / unattended runner: not enabled.
- Production DB write: not performed.
- External tool execution: not performed.
- Auth/RBAC hardening: not added.
- Frontend code: not added.
- Shared TypeScript API types: added to keep the API contract synchronized.
- Recommendation generation logic: not changed.
- Migration: not added.

### Strategy Self-Review

Strategy followed:

- Yes. Slice 6 followed TDD, implemented only the approved local/test
  owner-boundary `POST /check` vertical slice, and preserved service boundaries.

Deviations:

- None requiring strategy revision.

Wasteful steps:

- None significant.

Risky steps:

- Runtime risk is bounded to local/test API behavior. No production auth
  hardening, migration, frontend, automation, external tool, or production write
  occurred.

Validation evidence:

- Red API tests failed for the expected missing-route reason.
- Targeted API, orchestration, persistence, and domain tests passed.
- Full `.\scripts\codex-check.ps1 -SkipInstall` passed.
- Migration dry-run passed with no new migration.

Assumptions changed:

- Goal-002 now has a local/test owner-scoped result-checking API endpoint for
  `POST /check`.
- At Slice 6 close, only `POST /check` existed; Slice 7 extends this baseline
  with `GET /result`.
- Member UI, notifications, batch checking, production auth hardening, and
  production release are still deferred.

Strategy revision needed:

- No for Slice 6. Slice 7 was the next approved slice for the read API; future
  work must start a new approved slice before production auth hardening, member
  UI, batch checking, or notifications.

Recommendation:

- Historical Slice 6 recommendation: consider production auth hardening, read
  API contract/tests, or member UI consumer only after explicit approval and
  updated owner-boundary tests. Slice 7 resolves the read API portion below.

## Slice 7: Read Result API And Owner-Boundary Stabilization

Date: 2026-06-18

### Scope

- Created Slice 7 strategy brief for read-result API stabilization.
- Added failing `GET /result` owner-boundary API tests before route
  implementation.
- Implemented `GET /api/recommendations/{recommendation_id}/result` as a
  local/test FastAPI read slice.
- Stabilized duplicate behavior by keeping repeated `POST /check` as explicit
  `409 Conflict` and proving the owner can retrieve the existing result through
  `GET /result`.
- Preserved existing service boundaries:
  - `ResultCheckingService` remains pure domain logic.
  - `RecommendationResultsRepository` remains persistence-only.
  - `RecommendationResultCheckingService` remains compute-and-persist
    orchestration for POST only.
  - GET handles HTTP auth, owner lookup, draw lookup, result read, and response
    mapping only.
- Kept member UI, notifications, ML Ranker, batch checking, remote download,
  scheduled import, automation, Auth/RBAC hardening, frontend code, production
  release, production DB writes, external tools, and recommendation generation
  changes out of scope.

### Traceability

| Field | Value |
| --- | --- |
| Slice 7 base commit | `6e00aafa7308f4691f48af8c485e8d5547a409a4` |
| Slice 7 strategy commit | `12c97303c700c80785c54c9f2e3473183a9d92f5` |
| Slice 7 red-test commit | `96fc5eab0a6b8921aa58b6e988266700ed2de298` |
| Slice 7 API implementation commit | `934e1871129ed5eec8dbd0096dae825cc8ce53f9` |
| CI run URL | Not available / local verification only |
| Python version | `Python 3.12.10` |
| Node version | `v22.22.3` |
| npm version | `10.9.8` |
| `package-lock.json` SHA-256 | `785C531F4DAC359EC68A20ED68AC05EF3D09F334EBC858C88F0E55041A4AFEF3` |
| `apps/api/pyproject.toml` SHA-256 | `EED27950B1F5DE41FA3420EE7ADF3E6AABFD891EDA932944AF13686A99861238` |

### Files

- `docs/goals/goal-002-recommendation-result-checking/slice-7-read-result-api-strategy-brief.md`
- `apps/api/tests/test_recommendation_result_checking_api.py`
- `apps/api/src/tjg_api/main.py`
- `docs/api/recommendation-result-checking-api-contract.md`
- `docs/security/recommendation-result-owner-boundary-test-plan.md`
- `docs/security/auth-rbac-readiness-for-result-checking.md`
- `docs/verification/goal-002-result-checking.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `docs/10-wbs.md`
- `docs/domain-result-checking.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-1-result-checking.md`

### TDD Red Evidence

Command:

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_result_checking_api.py -q
```

Result before implementation:

- `9 failed, 10 passed`.
- Failures were expected because
  `GET /api/recommendations/{recommendation_id}/result` did not exist yet.
- Representative failure mode: route returned FastAPI `404 Not Found` instead
  of the expected auth, owner-boundary, result-not-found, duplicate/read, and
  persisted-result responses.

### Implemented API Behavior

- `GET /result` requires bearer authentication.
- The read route loads the saved recommendation by
  `(recommendation_id, current_user.id)` before draw lookup or result read.
- Cross-user direct-ID read returns generic `404 Recommendation not found.`
- `drawId` or `drawNo` is required to avoid ambiguous latest-result reads.
- If both `drawId` and `drawNo` are supplied, they must identify the same draw.
- GET reads the persisted result only.
- GET does not recompute result checking.
- GET does not create or mutate result rows.
- GET does not send notifications or call external tools.
- Repeated `POST /check` remains explicit `409 Conflict`.
- Owner can retrieve the existing result with `GET /result` after duplicate
  POST returns `409`.

### Commands

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_result_checking_api.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_result_checking_service.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_results_persistence.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_result_checking.py -q
npm run typecheck:shared
.\scripts\codex-check.ps1 -SkipInstall
```

### Results

| Check | Result |
| --- | --- |
| Targeted API tests | Passed; 19 tests |
| Targeted orchestration tests | Passed; 8 tests |
| Targeted persistence tests | Passed; 5 tests |
| Targeted result-checking tests | Passed; 12 tests |
| Shared TypeScript type check | Passed; `npm run typecheck:shared` |
| Lint | Passed; Ruff all checks passed |
| Frontend lint | Passed |
| Python type check | Passed; mypy no issues in 25 source files |
| TypeScript type check | Passed for web and shared workspaces |
| Unit tests with coverage | Passed; 110 Python tests, 2 warnings |
| Coverage summary | Total 88%; 1,816 statements, 152 missed, 352 branches, 88 partial branches |
| FastAPI route coverage | `apps/api/src/tjg_api/main.py` 86% |
| Result-checking domain coverage | `apps/api/src/tjg_api/domain/result_checking.py` 95% |
| Recommendation results repository coverage | `apps/api/src/tjg_api/persistence/recommendation_results.py` 85% |
| Migration check | Passed; Alembic SQL dry-run through `20260618_0004_recommendation_results` |
| Security scan | Passed; Bandit gate completed |
| Python dependency scan | Passed; no known vulnerabilities found |
| Node dependency scan | Gate completed with existing moderate Next/PostCSS advisory |

Warnings:

- Existing Starlette/httpx TestClient deprecation warning.
- Alembic config deprecation warning for missing `path_separator`; migration
  succeeded.

### Migration Status

No new migration added in Slice 7.

Alembic migration dry-run still passes through
`20260618_0004_recommendation_results`. No production database was accessed or
written.

### Duplicate / Idempotency Policy

- `POST /check` remains non-idempotent.
- Duplicate `(recommendation_id, draw_id)` returns `409 Conflict`.
- The existing result can be read by the owner through `GET /result`.
- Cross-user duplicate probing returns generic `404` and does not expose result
  id, result source, game code, model version, or recommendation metadata.

### Auth / RBAC Readiness

- Existing bearer-token auth and current-user lookup are sufficient for the
  local/test owner-boundary read API slice.
- Route-level owner lookup by `(recommendation_id, current_user.id)` prevents
  cross-user result reads before draw lookup or result retrieval.
- The endpoints are not production-ready until JWT secret gate, refresh/logout
  revocation or reviewed auth provider, password reset/email verification
  policy, rate limiting, audit logging, account deletion/export, and browser
  auth hardening are addressed.

### Residual Risks

- Member result UI remains deferred.
- Notifications remain deferred.
- Batch checking remains deferred.
- Admin and service-account result-checking policies remain deferred.
- Production auth/RBAC hardening remains deferred.
- Frontend client helper and UI consumption remain deferred until a frontend
  consumer is approved.
- Existing moderate Next/PostCSS advisory remains a tracked pre-production
  dependency risk; `npm audit fix --force` suggests a breaking downgrade and was
  not applied.
- Alembic `path_separator` warning is non-blocking but should be cleaned up in a
  future migration-quality pass.

### Rubric Judge Verdict

Pass for Goal-002 Slice 7 local/test read API implementation.

Rubrics used:

- `docs/agent/rubrics/backend-feature-rubric.md`
- `docs/agent/rubrics/security-review-rubric.md`

Scores:

- Requirement fit: 5
- Domain correctness: 5
- API / contract quality: 5
- Tests / test planning: 5
- Verification / release readiness: 4, because production release is
  intentionally deferred
- Security scope and threat model: 5
- Data protection: 5
- Access control: 5 for local/test owner-boundary behavior
- Supply-chain / tooling: 5

Critical failures: none.

Forbidden-scope confirmation:

- Goal-003: not started.
- Goal-004: not started.
- Member UI: not started.
- Notifications: not started.
- ML Ranker: not started.
- Batch checking: not started.
- Remote official download: not started.
- Scheduled import: not started.
- Automation / unattended runner: not enabled.
- Production DB write: not performed.
- External tool execution: not performed.
- Auth/RBAC hardening: not added.
- Frontend code: not added.
- Recommendation generation logic: not changed.
- Migration: not added.

### Strategy Self-Review

Strategy followed:

- Yes. Slice 7 followed TDD, implemented only the approved local/test
  owner-boundary `GET /result` vertical slice, and preserved service
  boundaries.

Deviations:

- None requiring strategy revision.

Wasteful steps:

- None significant.

Risky steps:

- Runtime risk is bounded to local/test API behavior. No production auth
  hardening, migration, frontend, automation, external tool, notification, or
  production write occurred.

Validation evidence:

- Red API tests failed for the expected missing-route reason.
- Targeted API, orchestration, persistence, and domain tests passed.
- Shared TypeScript typecheck passed.
- Full `.\scripts\codex-check.ps1 -SkipInstall` passed.
- Migration dry-run passed with no new migration.

Assumptions changed:

- Goal-002 now has local/test owner-scoped result-checking endpoints for both
  `POST /check` and `GET /result`.
- Goal-002 still does not have member UI, notifications, batch checking,
  production auth hardening, or production release.

Strategy revision needed:

- No for Slice 7. Future work must start a new approved slice before member UI,
  production auth hardening, batch checking, notifications, or production
  release.

Recommendation:

- Next bounded slice should be either member result UI consumption, production
  auth hardening, batch-check planning, or notification planning only after
  explicit approval and updated owner-boundary/security tests.

## Slice 8: API Polish, Error Contract Hardening, And Goal-003 Readiness Gate

Date: 2026-06-18

### Scope

- Created Slice 8 strategy brief for backend API polish and readiness.
- Hardened local/test recommendation result API error contract regression
  coverage.
- Preserved existing runtime behavior for `POST /check` and `GET /result`.
- Added shared TypeScript contract coverage for FastAPI/Pydantic validation
  error responses.
- Updated API contract documentation.
- Created Goal-003 readiness gate for read-only dashboard planning.
- Kept frontend implementation, member UI, notifications, ML Ranker, batch
  checking, remote download, scheduled import, automation, production auth
  hardening, production release, production DB writes, external tools,
  recommendation generation changes, and migrations out of scope.

### Traceability

| Field | Value |
| --- | --- |
| Slice 8 base commit | `024171380ce51f7a3fa849f920f3a4b5f7cd3374` |
| Slice 8 strategy commit | `76d008a459de062636f4d26303540b6c9c792710` |
| Slice 8 error contract test commit | `8e680ba425afabf1222bf1fb1b89abf21df7ae94` |
| Slice 8 shared type contract commit | `8154bf93ab0e5df61beddc255319fdfa112f6150` |
| Slice 8 readiness/API docs commit | `a36236f62fb095ec6c4e715ecfa8e36fb962995e` |
| CI run URL | Not available / local verification only |
| Python version | `.venv` `Python 3.12.10` |
| Node version | `v22.22.3` |
| npm version | `10.9.8` |
| `package-lock.json` SHA-256 | `785C531F4DAC359EC68A20ED68AC05EF3D09F334EBC858C88F0E55041A4AFEF3` |
| `apps/api/pyproject.toml` SHA-256 | `EED27950B1F5DE41FA3420EE7ADF3E6AABFD891EDA932944AF13686A99861238` |

### Files

- `docs/goals/goal-002-recommendation-result-checking/slice-8-api-polish-readiness-strategy-brief.md`
- `apps/api/tests/test_recommendation_result_checking_api.py`
- `packages/shared/src/api-schemas.ts`
- `packages/shared/src/index.ts`
- `docs/api/recommendation-result-checking-api-contract.md`
- `docs/goals/goal-003-frontend-read-only-dashboard/readiness-from-goal-002.md`
- `docs/goals/README.md`
- `docs/goals/goal-002-recommendation-result-checking-domain-service.md`
- `docs/99-project-state.md`
- `docs/wbs-master-backlog.md`
- `docs/10-wbs.md`
- `.agents/memory/project.md`
- `.agents/memory/tasks/phase-1-result-checking.md`
- `docs/verification/goal-002-result-checking.md`

### Error Contract Coverage

Slice 8 regression tests cover:

- unauthenticated `POST /check` returns documented `401`.
- unauthenticated `GET /result` returns documented `401`.
- invalid `recommendation_id` format returns FastAPI validation `422` with a
  validation-detail list.
- cross-user `POST /check` returns generic `404 Recommendation not found.`
- cross-user `GET /result` returns generic `404 Recommendation not found.`
- cross-user result-state probing returns the same generic response whether a
  result exists or does not exist.
- POST recommendation not found returns generic `404` before draw lookup.
- GET recommendation not found returns generic `404`.
- POST/GET draw not found returns `404 Draw result not found.`
- POST/GET missing draw selector returns `400 drawId or drawNo is required.`
- POST/GET conflicting `drawId` and `drawNo` returns `422`.
- unsupported `gameCode` returns `400`.
- wrong-game recommendation/draw mismatch returns `422`.
- duplicate `POST /check` returns `409 Conflict`.
- owner `GET /result` before result exists returns
  `404 Recommendation result not found.`
- owner can read the existing result after duplicate POST returns `409`.
- operator role cannot check or read member recommendation results.
- GET does not recompute, create, mutate, notify, call external tools, or depend
  on production database configuration.

### Runtime API Changes

No FastAPI route implementation change was required in Slice 8.

The only contract code change was in shared TypeScript:

- Added `ApiValidationErrorDetail`.
- Added `ApiValidationErrorResponse`.
- Expanded `ApiResponse<T>` to include FastAPI/Pydantic validation error shape.

`RecommendationResultCheckResponse` remains unchanged and still covers both
`POST /check` and `GET /result` successful responses.

### Commands

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_result_checking_api.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_result_checking_service.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_results_persistence.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_result_checking.py -q
npm run typecheck:shared
.\scripts\codex-check.ps1 -SkipInstall
```

### Results

| Check | Result |
| --- | --- |
| Targeted API tests | Passed; 29 tests |
| Targeted orchestration tests | Passed; 8 tests |
| Targeted persistence tests | Passed; 5 tests |
| Targeted result-checking tests | Passed; 12 tests |
| Shared TypeScript type check | Passed; `npm run typecheck:shared` |
| Lint | Passed; Ruff all checks passed |
| Frontend lint | Passed |
| Python type check | Passed; mypy no issues in 25 source files |
| TypeScript type check | Passed for web and shared workspaces |
| Unit tests with coverage | Passed; 120 Python tests, 2 warnings |
| Coverage summary | Total 89%; 1,816 statements, 148 missed, 352 branches, 84 partial branches |
| FastAPI route coverage | `apps/api/src/tjg_api/main.py` 89% |
| Result-checking domain coverage | `apps/api/src/tjg_api/domain/result_checking.py` 95% |
| Recommendation results repository coverage | `apps/api/src/tjg_api/persistence/recommendation_results.py` 85% |
| Migration check | Passed; Alembic SQL dry-run through `20260618_0004_recommendation_results` |
| Security scan | Passed; Bandit gate completed |
| Python dependency scan | Passed; no known vulnerabilities found |
| Node dependency scan | Gate completed with existing moderate Next/PostCSS advisory |

Warnings:

- Existing Starlette/httpx TestClient deprecation warning.
- Existing Alembic config `path_separator` deprecation warning; migration
  dry-run still passed.

### Migration Status

No new migration added in Slice 8.

Alembic migration dry-run still passes through
`20260618_0004_recommendation_results`. No production database was accessed or
written.

### Duplicate / Idempotency Policy

- `POST /check` remains non-idempotent.
- Duplicate `(recommendation_id, draw_id)` returns `409 Conflict`.
- Owner can retrieve the existing result with `GET /result`.
- Cross-user duplicate/result probing returns generic `404` and does not expose
  result id, result source, model version, game code, recommendation id, email,
  or result state.

### Goal-003 Readiness Gate

Readiness gate:

- `docs/goals/goal-003-frontend-read-only-dashboard/readiness-from-goal-002.md`

Verdict:

- Ready for Goal-003 read-only dashboard planning: yes, with conditions.
- Goal-003 implementation has not started.

Conditions before frontend implementation:

- Keep Goal-003 limited to read-only dashboard scope unless explicitly expanded.
- Do not call `POST /check` from frontend without a later approved workflow
  slice.
- Treat result-checking endpoints as local/test only until production auth,
  rate limiting, audit logging, and deployment readiness are approved.
- Handle documented `401`, `403`, `404`, `409`, and `422` states.
- Preserve non-guarantee, historical-matching lottery wording.
- Run frontend typecheck and browser/screenshot verification when frontend work
  actually starts.

### Residual Risks

- Production auth hardening remains deferred.
- JWT secret gate remains deferred.
- Refresh/logout revocation remains deferred.
- Password reset and email verification policy remain deferred.
- Rate limiting and audit logging remain deferred.
- Member result UI remains deferred.
- Notifications remain deferred.
- Batch checking remains deferred.
- Admin/service-account result-checking policy remains deferred.
- Production release remains deferred.
- Existing moderate Next/PostCSS advisory remains a tracked pre-production
  dependency risk; `npm audit fix --force` suggests a breaking downgrade and was
  not applied.
- Alembic `path_separator` warning remains a non-blocking migration-quality
  cleanup item.

### Rubric Judge Verdict

Judge report:

- Rubrics used:
  - `docs/agent/rubrics/backend-feature-rubric.md`
  - `docs/agent/rubrics/security-review-rubric.md`
- Evidence reviewed:
  - Strategy brief.
  - API regression tests.
  - Shared TypeScript contract.
  - API contract docs.
  - Goal-003 readiness gate.
  - Targeted test results.
  - Full `codex-check` result.
  - Project state, WBS, and memory updates.
- Scores:
  - Requirement fit: 5
  - Domain correctness: 5
  - API / contract quality: 5
  - Tests / test planning: 5
  - Verification / release readiness: 4, because production release is
    intentionally deferred
  - Security scope and threat model: 5
  - Data protection: 5
  - Access control: 5
  - Supply-chain / tooling: 5
- Critical failures: none.
- Decision: Pass.
- Required revisions: none.
- Residual risks: production hardening, member UI, notifications, batch
  checking, dependency advisory, and Alembic warning remain deferred/tracked.

### Forbidden-Scope Confirmation

- Goal-003 implementation: not started.
- Goal-004: not started.
- Member UI: not started.
- Notifications: not started.
- ML Ranker: not started.
- Batch checking: not started.
- Remote official download: not started.
- Scheduled import: not started.
- Codex automation / unattended runner: not enabled.
- Production DB write: not performed.
- External tool execution: not performed.
- Production auth hardening: not added.
- Frontend code: not added.
- Recommendation generation logic: not changed.
- Unconfirmed prize rules: not added.
- Migration: not added.

### Strategy Self-Review

Strategy source:

- `docs/goals/goal-002-recommendation-result-checking/slice-8-api-polish-readiness-strategy-brief.md`

Was the Strategy Brief followed?

- Yes. Slice 8 stayed inside backend API polish, shared API contract,
  readiness-gate, verification, project-state, WBS, and memory scope.

Deviations:

- No runtime route implementation was required after tests confirmed the
  intended behavior. One initial test assertion was revised to document the
  existing FastAPI validation-error list shape rather than forcing a broad
  global error-handler rewrite.

Wasteful steps:

- None significant.

Risky steps:

- Runtime risk is low because no route implementation, migration, frontend,
  production auth, automation, external tool, notification, or production write
  occurred.

Validation evidence:

- Targeted API, orchestration, persistence, and domain tests passed.
- Shared TypeScript typecheck passed.
- Full `.\scripts\codex-check.ps1 -SkipInstall` passed.
- Migration dry-run passed with no new migration.

Assumptions changed:

- Goal-002 now has a hardened local/test API error contract.
- Shared API contracts now explicitly model FastAPI/Pydantic validation error
  responses.
- Goal-003 is ready for read-only dashboard planning with conditions, but
  implementation has not started.

Strategy revision needed:

- No for Slice 8.

Recommendation:

- Next bounded work should be explicitly selected as either Goal-003 planning /
  implementation, production auth hardening, batch-check planning, notification
  planning, or Goal-004 quality-gate expansion. Do not start any of those
  without a new strategy brief and approval scope.
