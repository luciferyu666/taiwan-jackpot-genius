# Documentation Quality Rubric

版本：v0.1
狀態：Active rubric
最後更新：2026-06-19

Score each dimension from 1 to 5.

| Dimension | 5 | 3 | 1 |
| --- | --- | --- | --- |
| Positioning | Clear scope, non-goals, relationship to existing docs, and no duplicate governance. | Useful but overlaps existing docs. | Confusing or contradictory positioning. |
| Traceability | Links WBS, ADR, memory, state, sources, and verification when relevant. | Some links missing. | Cannot trace decision or source. |
| Operational usefulness | Gives concrete rules, templates, checklists, or gates that future Codex can apply. | Mostly conceptual with some action points. | High-level notes only. |
| Safety / compliance | Preserves lottery, privacy, security, external tool, and human approval boundaries. | Mentions safety but misses important gates. | Weakens or contradicts project boundaries. |
| Plan compliance / evidence claims | Documents how the work followed the Goal Contract, required order, non-goals, verification, and no-claim-without-verification rule. | Mentions verification but misses some order, non-goal, or evidence detail. | Claims completion, benchmark, security, CI, or runtime status without evidence. |
| Plan Compliance Evidence Template usage | Non-trivial Goal / Slice work references or fills `docs/quality/plan-compliance-evidence-template.md`, including validation, impact, bad-plan, judge, and residual-risk fields. | Uses partial evidence but misses some template fields. | No structured evidence for a completed Goal / Slice. |
| Minimal diff discipline | Changed docs are task-relevant, avoid duplicate governance, avoid unrelated rewrites, and do not start deferred goals. | Some extra churn exists but is explainable. | Broad, unrelated, or over-engineered docs obscure the task. |
| Maintenance | States owner/source/update trigger and sync targets. | Some maintenance hints. | Likely to drift or duplicate silently. |

Pass rule: positioning, safety, and plan compliance / evidence claims must be 4 or above; no dimension below 3.
