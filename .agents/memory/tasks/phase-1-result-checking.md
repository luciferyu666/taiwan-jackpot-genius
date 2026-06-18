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
- Added detailed schema assessment at `docs/domain/recommendation-results-schema-assessment.md`; migration plan only, migration not applied.
- Expanded edge-case tests for unsupported game code, duplicate draw numbers, invalid special number inputs, and invalid Super Lotto second-area numbers.
- Hardened result-checking validation so unsupported game codes are reported as `ResultCheckingValidationError`.

## Boundaries

- No public result-checking API endpoint exists yet.
- No `recommendation_results` persistence exists yet.
- No batch job scans member recommendation records yet.
- No user notification flow exists yet.
- Promotional add-on prizes, 樂合彩, taxes, actual payout calculation, redemption deadlines, and redemption locations are out of scope.

## Next Useful Work

- Do not recreate the deterministic domain baseline; it already exists.
- Do not reopen domain-rule coverage unless official rule assumptions or tests change.
- Use the schema assessment in `docs/domain/recommendation-results-schema-assessment.md` before applying migrations.
- Add `recommendation_results` migration and repository only if the active Goal-002 scope approves persistence changes.
- Add owner-scoped `POST /api/recommendations/{id}/check` only after persistence and API contract scope are confirmed.
- Add batch result-checking job after official draw import.
- Add dashboard display of pending/checked result states.
