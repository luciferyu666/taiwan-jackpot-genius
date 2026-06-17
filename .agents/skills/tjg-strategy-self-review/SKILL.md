# Taiwan Jackpot Genius Strategy Self-Review

Use this skill after non-trivial Taiwan Jackpot Genius work, especially when a Strategy Brief guided implementation, documentation, tool evaluation, loop design, WBS governance, security review, or release handoff.

## Purpose

Compare intended strategy against actual execution. Capture deviations, validation evidence, residual risks, and whether the strategy should be kept, amended, narrowed, escalated, or abandoned.

## Required Inputs

- Strategy Brief or equivalent task packet
- Files changed
- Tests and checks run
- Relevant WBS, project state, memory, ADR, loop, and registry docs
- Any tool output or reviewer findings that affected execution

## Review Questions

1. Was the Strategy Brief followed?
2. Which deviations happened and why?
3. Were any steps wasteful or avoidable?
4. Did any step increase security, privacy, compliance, data, delivery, or product risk?
5. Did validation evidence support the strategy?
6. Did assumptions change?
7. Is a Strategy Revision Gate triggered?
8. Should future work keep, amend, repeat with narrower scope, escalate, or abandon this strategy?

## Output Shape

```text
Strategy Self-Review
Strategy followed:
Deviations:
Wasteful steps:
Risky steps:
Validation evidence:
Assumptions changed:
Strategy revision needed:
Recommendation:
```

## Prohibited Behavior

- Do not claim success without concrete verification evidence or a documented reason checks could not run.
- Do not hide scope expansion, failed attempts, skipped tests, or residual risks.
- Do not convert strategy lessons into new skills unless the workflow is repeated, verified, and registered.
- Do not promote loop status, external tools, or third-party skills without updating governance docs and required approvals.

## Validation

The review is complete when it states one of:

- keep strategy,
- amend strategy,
- repeat with narrower scope,
- escalate to human review,
- revert or abandon.
