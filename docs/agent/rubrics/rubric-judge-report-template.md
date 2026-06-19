# Rubric Judge Report Template

版本：v0.1
狀態：Active template
最後更新：2026-06-19

Use this after a Doer finishes a Goal Mode checkpoint, loop PoC, high-impact task, release handoff, or non-trivial Codex change.

```text
Judge report:

Goal:

Rubric used:

Evidence reviewed:
- Files:
- Tests/checks:
- Browser/API evidence:
- Security/privacy notes:
- Plan compliance evidence:
- Plan Compliance Evidence Template:
- WBS/state/memory updates:

Scores:
- Requirement / outcome fit:
- Domain / safety correctness:
- Plan compliance / execution discipline:
- Tests / verification:
- Documentation / traceability:
- Release readiness:

Critical failures:
- Yes / No
- Details:
- Verification claim without evidence:
- Forbidden-scope touch:
- Over-engineering or unrelated diff:
- Missing residual-risk notes:
- Bad-plan escalation needed:

Decision:
- Pass | Needs Revision | Blocked | Stop | Escalate

Required revisions:
- Item:
- Owner:
- Verification:

Residual risks:
- Risk:
- Severity:
- Mitigation:

Follow-up memory or WBS updates:
- Needed / Not needed
```

Decision rules:

- Use `Pass` only when evidence meets the selected rubric.
- Use `Needs Revision` when the remaining work is inside current scope and safe to continue.
- Use `Blocked` when input, access, approval, or missing source prevents progress.
- Use `Stop` when continuing would violate scope, safety, product boundaries, or quality gates.
- Use `Escalate` when human decision is required.
