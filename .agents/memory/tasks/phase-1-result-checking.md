# Task Memory: Result Checking Domain Baseline

Date: 2026-06-17

## Implemented

- Added deterministic result-checking domain service.
- Added prize-tier mapping for 大樂透, 威力彩, 今彩 539.
- Added main hit and special/second-area hit counting.
- Added validation for game mismatch and invalid selections.
- Added tests covering special-number behavior for 大樂透, second-area behavior for 威力彩, fixed prize tiers for 今彩 539, no-prize cases, and validation errors.
- Added Goal-002 strategy brief at `docs/goals/goal-002-recommendation-result-checking/strategy-brief.md`.
- Added result-checking rule spec at `docs/domain/result-checking-rules.md`.
- Added explicit `ResultCheckingService` wrapper while preserving `check_selection_against_draw`.
- Added `ResultCheck.validation_warnings`; current MVP accepted inputs return an empty tuple, and invalid inputs still raise a domain validation error.
- Expanded tests to cover 大樂透 0-hit no-prize, number-order invariance, 今彩 539 0/1-hit no-prize, and out-of-range rejection.
- Assessed `recommendation_results` planning schema as insufficient for the future owner-scoped API because it lacks explicit `game_code`, `is_winning`, `result_source`, matched-number snapshots, and model-version / audit context.
- Recorded verification evidence at `docs/verification/goal-002-result-checking.md`.
- Accepted Goal-002 Slice 1 as pure domain result-checking only; Goal-002 remains incomplete until persistence/API/member integration are separately approved and implemented.
- Added Slice 2 strategy brief at `docs/goals/goal-002-recommendation-result-checking/slice-2-persistence-strategy-brief.md`.
- Added detailed schema assessment at `docs/domain/recommendation-results-schema-assessment.md`; Slice 2 kept it as migration plan only, and Slice 3 later implemented local/test persistence.
- Expanded edge-case tests for unsupported game code, duplicate draw numbers, invalid special number inputs, and invalid Super Lotto second-area numbers.
- Hardened result-checking validation so unsupported game codes are reported as `ResultCheckingValidationError`.
- Added Slice 3 strategy brief at `docs/goals/goal-002-recommendation-result-checking/slice-3-persistence-vertical-slice-strategy-brief.md`.
- Added local/test `recommendation_results` Alembic migration `20260618_0004_recommendation_results`.
- Added `RecommendationResultModel` and `RecommendationResultsRepository`.
- Added persistence tests covering create, retrieve, special/second-area flags, duplicate recommendation/draw behavior, local migration upgrade, no production DB dependency, and domain result immutability.
- Added Slice 4 strategy brief at `docs/goals/goal-002-recommendation-result-checking/slice-4-check-and-persist-strategy-brief.md`.
- Added `RecommendationResultCheckingService` as local/test orchestration that composes `ResultCheckingService` and `RecommendationResultsRepository`.
- Added orchestration tests covering losing/winning checks, Lotto special hit, Super Lotto second-area hit, unsupported game rejection, duplicate persistence rejection, result source preservation, no production DB dependency, no API route dependency, and no member ownership assumptions.
- Added Slice 5 strategy brief at `docs/goals/goal-002-recommendation-result-checking/slice-5-api-contract-owner-boundary-strategy-brief.md`.
- Added draft-only result-checking API contract at `docs/api/recommendation-result-checking-api-contract.md`.
- Added owner-boundary test plan at `docs/security/recommendation-result-owner-boundary-test-plan.md`.
- Added Auth/RBAC readiness assessment at `docs/security/auth-rbac-readiness-for-result-checking.md`.
- Added Slice 6 strategy brief at `docs/goals/goal-002-recommendation-result-checking/slice-6-owner-boundary-api-strategy-brief.md`.
- Added owner-boundary API tests at `apps/api/tests/test_recommendation_result_checking_api.py`.
- Implemented local/test `POST /api/recommendations/{recommendation_id}/check`.
- Added request/response schemas for the local/test result-checking API surface.
- Added shared TypeScript request/response types for the local/test result-checking API surface.
- Verified Slice 6 with targeted API, orchestration, persistence, domain tests, and full `.\scripts\codex-check.ps1 -SkipInstall` with 103 Python tests passing.
- Added Slice 7 strategy brief at `docs/goals/goal-002-recommendation-result-checking/slice-7-read-result-api-strategy-brief.md`.
- Added read owner-boundary API tests to `apps/api/tests/test_recommendation_result_checking_api.py`.
- Implemented local/test `GET /api/recommendations/{recommendation_id}/result`.
- Confirmed duplicate `POST /check` remains `409 Conflict`, and owner can retrieve the existing result with `GET /result`.
- Verified Slice 7 with targeted API, orchestration, persistence, domain tests, shared typecheck, and full `.\scripts\codex-check.ps1 -SkipInstall` with 110 Python tests passing.
- Added Slice 8 strategy brief at `docs/goals/goal-002-recommendation-result-checking/slice-8-api-polish-readiness-strategy-brief.md`.
- Hardened API error contract regression tests for invalid recommendation id format, recommendation/draw not found, missing/conflicting draw selectors, unsupported game code, wrong-game draw mismatch, duplicate `409`, role denial, owner read before result exists, read-after-duplicate, cross-user non-enumeration, and no production DB dependency.
- Added shared `ApiValidationErrorDetail` / `ApiValidationErrorResponse` TypeScript contract for FastAPI/Pydantic validation errors.
- Added Goal-003 readiness gate at `docs/goals/goal-003-frontend-read-only-dashboard/readiness-from-goal-002.md`; Goal-003 is ready for planning with conditions, but frontend implementation has not started.
- Verified Slice 8 with targeted API, orchestration, persistence, domain tests, shared typecheck, and full `.\scripts\codex-check.ps1 -SkipInstall` with 120 Python tests passing.

## Boundaries

- Local/test `POST /api/recommendations/{recommendation_id}/check` exists and enforces owner-boundary lookup by current user id before draw resolution or persistence.
- Local/test `GET /api/recommendations/{recommendation_id}/result` exists and enforces owner-boundary lookup by current user id before draw resolution or result read.
- Local/test `recommendation_results` persistence exists, but no production DB write or production result-checking API release exists yet.
- Local/test check-and-persist orchestration exists and is composed by the API route.
- Owner-scoped result-checking API contract exists; `POST /check` and `GET /result` are implemented locally.
- Owner-boundary tests are implemented for `POST /check` and `GET /result`; batch/production owner-boundary tests remain future work.
- API error contract tests are hardened for local/test result-checking endpoints; project-raised errors use `detail: string`, while FastAPI validation errors use `detail: [...]`.
- Goal-003 readiness gate exists for planning only; no frontend implementation has started.
- No batch job scans member recommendation records yet.
- No user notification flow exists yet.
- No member result UI exists yet.
- No production auth/RBAC hardening exists yet.
- Promotional add-on prizes, 樂合彩, taxes, actual payout calculation, redemption deadlines, and redemption locations are out of scope.

## Next Useful Work

- Do not recreate the deterministic domain baseline; it already exists.
- Do not reopen domain-rule coverage unless official rule assumptions or tests change.
- Use the schema assessment in `docs/domain/recommendation-results-schema-assessment.md` before applying migrations.
- Do not recreate the local/test `recommendation_results` migration or repository; Slice 3 already implemented them.
- Do not recreate local/test check-and-persist orchestration; Slice 4 already implemented it.
- Do not recreate Slice 5 API contract or owner-boundary planning; Slice 5 already defines the draft contract and required test plan.
- Do not recreate Slice 6 `POST /api/recommendations/{recommendation_id}/check`; it already exists for local/test use.
- Do not recreate Slice 7 `GET /api/recommendations/{recommendation_id}/result`; it already exists for local/test use.
- Do not recreate Slice 8 API polish/readiness work; it already hardened the error contract and created the Goal-003 readiness gate.
- Before adding member UI, batch checking, production auth hardening, or notifications, start a new approved slice and extend owner-boundary tests first.
- Add batch result-checking job after official draw import.
- Add dashboard display of pending/checked result states.
