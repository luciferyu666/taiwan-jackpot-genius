---
name: tjg-rubric-judge
description: Use after a Doer finishes a Taiwan Jackpot Genius task, Goal Mode checkpoint, loop PoC, frontend change, backend/API change, data import, recommendation change, security-sensitive change, documentation governance change, release check, or multi-step Codex execution to evaluate evidence against the relevant project rubric and decide Pass, Needs Revision, Blocked, Stop, or Escalate.
---

# TJG Rubric Judge

## Purpose

Evaluate actual evidence against the selected Taiwan Jackpot Genius rubric. This skill judges completion quality; it does not make product or security exceptions.

## Required Inputs

- Goal Prompt or task packet.
- Strategy Brief and Strategy Self-Review when applicable.
- Changed files.
- Tests/checks run and outputs or documented skip reasons.
- Relevant rubric from `docs/agent/rubrics/`.
- WBS, project state, memory, API contract, security notes, or release notes when affected.

## Process

1. Identify the selected rubric. If none was selected, choose the closest rubric from `docs/agent/rubrics/`.
2. Review evidence, not only summaries.
3. Score each dimension from 1 to 5.
4. Check critical failure conditions:
   - lottery guarantee or prediction certainty,
   - missing disclaimer in recommendation-facing flow,
   - future draw leakage,
   - cross-user/member data risk,
   - unreviewed external script/tool execution,
   - missing required verification,
   - production/deploy/external-write action without approval.
5. Decide: `Pass`, `Needs Revision`, `Blocked`, `Stop`, or `Escalate`.
6. Record residual risks and required follow-up.

## Output Shape

```text
Judge report:
Rubric used:
Evidence reviewed:
Scores:
Critical failures:
Decision:
Required revisions:
Residual risks:
Follow-up memory or WBS updates:
```

## Prohibited Behavior

- Do not pass a task without concrete evidence.
- Do not hide failed checks, skipped tests, scope drift, or residual risk.
- Do not waive security, privacy, lottery randomness, API contract, or release gates.
- Do not convert `Needs Revision` into `Pass` because the work is close.
- Do not approve active automation, deployment, external publishing, or production writes.

## Validation

The judge report is complete when it states:

- which rubric was used,
- which evidence was reviewed,
- whether any critical failure exists,
- the final decision,
- required revisions or residual risks.

