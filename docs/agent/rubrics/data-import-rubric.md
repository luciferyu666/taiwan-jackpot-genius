# Data Import Rubric

版本：v0.1
狀態：Active rubric
最後更新：2026-06-17

Score each dimension from 1 to 5.

| Dimension | 5 | 3 | 1 |
| --- | --- | --- | --- |
| Source governance | Source, format, terms/limits, provenance, and fallback are documented. | Source known but terms or provenance incomplete. | Unknown source or implicit scraping. |
| Normalization | Dates, ROC/Gregorian, Unicode/full-width, delimiters, game mapping, and ignored metadata are explicit. | Handles common format but fragile for variants. | Ad hoc parsing with hidden assumptions. |
| Validation | Count/range/duplicate/special/second-area/draw date/draw number checks with rejected-row report. | Basic checks but weak rejection detail. | Silently drops or accepts malformed rows. |
| Idempotency / audit | Duplicate prevention, dry-run, persistence boundary, checksum/audit plan where relevant. | Partial idempotency or audit notes. | Re-import creates inconsistent data. |
| Tests / evidence | Fixture tests, CLI smoke when relevant, codex-check evidence. | Happy-path fixture only. | No import validation tests. |

Pass rule: validation and tests must be 4 or above; source governance cannot be below 3.

