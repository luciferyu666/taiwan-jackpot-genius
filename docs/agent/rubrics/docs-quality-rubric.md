# Documentation Quality Rubric

版本：v0.1
狀態：Active rubric
最後更新：2026-06-17

Score each dimension from 1 to 5.

| Dimension | 5 | 3 | 1 |
| --- | --- | --- | --- |
| Positioning | Clear scope, non-goals, relationship to existing docs, and no duplicate governance. | Useful but overlaps existing docs. | Confusing or contradictory positioning. |
| Traceability | Links WBS, ADR, memory, state, sources, and verification when relevant. | Some links missing. | Cannot trace decision or source. |
| Operational usefulness | Gives concrete rules, templates, checklists, or gates that future Codex can apply. | Mostly conceptual with some action points. | High-level notes only. |
| Safety / compliance | Preserves lottery, privacy, security, external tool, and human approval boundaries. | Mentions safety but misses important gates. | Weakens or contradicts project boundaries. |
| Maintenance | States owner/source/update trigger and sync targets. | Some maintenance hints. | Likely to drift or duplicate silently. |

Pass rule: positioning and safety must be 4 or above; no dimension below 3.

