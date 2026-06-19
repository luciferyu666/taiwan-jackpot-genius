# Goal Prompt Template

版本：v0.1
狀態：Active template
最後更新：2026-06-19

Use this template for non-trivial, long-running, loop-backed, worktree-backed, automation-adjacent, security-sensitive, or release-sensitive Taiwan Jackpot Genius tasks.

```text
Goal name:

Outcome:
- What must exist or work when the task is complete.

Non-goals:
- What must stay out of scope.

Scope:
- Allowed files, modules, docs, APIs, data, commands, and branches/worktrees.

Forbidden scope:
- Production deploys:
- Production DB writes:
- Member data export:
- External notifications:
- Public publishing:
- Legal / privacy / responsible-gaming policy edits:
- External tool or skill install:
- Other forbidden actions:

Source of truth:
- AGENTS.md:
- Project memory:
- Task memory:
- WBS / ADR / docs:
- API contract / schemas:
- Tests:
- External sources:

Required skills:
- Smallest project skills needed.

Acceptance criteria:
- Observable done conditions.

Verification plan:
- Commands:
- Browser / API checks:
- Static review:
- Evidence file:

Plan compliance gate:
- Coverage checks:
- Order checks:
- Out-of-bounds checks:
- Deviation risks:
- Bad-plan escalation path:

Rubric:
- Selected rubric:
- Pass threshold:
- Critical failure conditions:

Iteration policy:
- Max iterations:
- Max runtime:
- Max diff or file count:
- When to revise strategy:
- When to stop:

Error handling:
- Failing tests:
- Missing source:
- Tool unavailable:
- Conflicting requirements:
- Security/privacy surprise:
- Bad plan or conflicting evidence:

Human approval gates:
- Actions requiring explicit approval before continuing.

Progress checkpoints:
- Checkpoint 1:
- Checkpoint 2:
- Checkpoint 3:

Completion evidence:
- Files changed:
- Tests/checks run:
- Plan Compliance Evidence:
- Commit:
- Residual risks:
- Follow-up tasks:

Judge decision:
- Pass | Needs Revision | Blocked | Stop | Escalate
```

## Minimal Inline Form

For smaller tasks that still need Goal Mode, use:

```text
Goal:
Non-goals:
Scope:
Verification:
Plan compliance:
Rubric:
Stop conditions:
Human gates:
```

## Example: Safe Manual Loop PoC

```text
Goal name:
Docs drift detection manual PoC.

Outcome:
Produce a draft drift report comparing WBS, project state, and Skill Registry after one completed implementation slice.

Non-goals:
Do not modify legal/privacy/responsible-gaming text. Do not create active automation.

Scope:
Read docs only. Write one draft report under docs/verification or docs/agent/runs.

Verification:
Manual diff review, markdown consistency check, full codex-check if files change.

Rubric:
docs-quality-rubric, all dimensions >= 4.

Stop conditions:
Stop if source docs conflict, if legal/privacy text needs editing, or if automation setup is requested.

Human gates:
Posting to GitHub, creating scheduled automation, or changing governance status.
```
