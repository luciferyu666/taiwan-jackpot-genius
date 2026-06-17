# Recommendation Rubric

版本：v0.1
狀態：Active rubric
最後更新：2026-06-17

Score each dimension from 1 to 5.

| Dimension | 5 | 3 | 1 |
| --- | --- | --- | --- |
| Randomness and claims | Clearly states historical/statistical reference only; no guarantee, prediction certainty, or investment return. | Disclaimer exists but wording could be clearer. | Implies winning advantage or certainty. |
| Strategy integrity | Uses allowed historical data only, preserves model version and feature snapshot. | Strategy works but audit snapshot or version is incomplete. | Uses future draw data or untraceable features. |
| Backtesting discipline | Uniform random baseline, time ordering, leakage check, metrics and limitations. | Partial baseline or limited metrics. | No baseline, leakage risk, or marketing-like performance claim. |
| API / persistence | Recommendation records preserve user boundary, disclaimerAccepted, modelVersion, and owner scope when persisted. | Works but retention/audit gaps remain. | Saves unsafe or cross-user data. |
| Tests / evidence | Tests cover validation, disclaimer gate, strategy, persistence or API path as relevant. | Happy-path tests only. | No relevant tests. |

Pass rule: randomness and strategy integrity must be 5 for recommendation-facing release; no dimension below 3.

