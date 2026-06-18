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

## Boundaries

- No public result-checking API endpoint exists yet.
- No `recommendation_results` persistence exists yet.
- No batch job scans member recommendation records yet.
- No user notification flow exists yet.
- Promotional add-on prizes, 樂合彩, taxes, actual payout calculation, redemption deadlines, and redemption locations are out of scope.

## Next Useful Work

- Do not recreate the deterministic domain baseline; it already exists.
- Review test gaps against `docs/domain/result-checking-rules.md`.
- Assess whether `recommendation_results` schema is sufficient before applying migrations.
- Add `recommendation_results` migration and repository only if the active Goal-002 scope approves persistence changes.
- Add owner-scoped `POST /api/recommendations/{id}/check` only after persistence and API contract scope are confirmed.
- Add batch result-checking job after official draw import.
- Add dashboard display of pending/checked result states.
