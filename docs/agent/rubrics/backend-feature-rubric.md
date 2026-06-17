# Backend Feature Rubric

版本：v0.1
狀態：Active rubric
最後更新：2026-06-17

Score each dimension from 1 to 5.

| Dimension | 5 | 3 | 1 |
| --- | --- | --- | --- |
| Requirement fit | Meets stated outcome and TJG product boundaries. | Meets main path but leaves unclear acceptance gaps. | Misreads scope or adds unsupported product behavior. |
| Domain correctness | Uses game rules, validation, randomness, model version, and data boundaries correctly. | Handles common cases but misses edge cases. | Hard-codes unsafe assumptions or violates lottery rules. |
| API / contract quality | Typed schemas, stable response shape, shared contracts and docs updated when needed. | API works but docs or shared contract are incomplete. | Raw internal objects, breaking shape, or no contract sync. |
| Tests | Red/Green when practical, meaningful unit/API tests, failure cases included. | Happy-path tests only. | No relevant tests or tests bypassed. |
| Verification / release readiness | `codex-check` or scoped checks pass with evidence and residual risks. | Partial checks with documented reason. | Claims completion without verification. |

Pass rule: all critical dimensions 4 or above, no dimension below 3.

