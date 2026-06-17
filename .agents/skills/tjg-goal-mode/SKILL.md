---
name: tjg-goal-mode
description: Use before long-running, high-impact, ambiguous, automation-adjacent, loop, worktree, subagent, release-sensitive, security-sensitive, governance, WBS, API, frontend, data import, recommendation, ML/backtesting, or multi-step Taiwan Jackpot Genius work to convert the request into a scoped Goal Prompt with outcome, non-goals, verification, rubric, iteration policy, stop conditions, and human approval gates.
---

# TJG Goal Mode

## Purpose

Convert broad or durable work into a bounded completion contract. This skill defines a Goal Prompt; it does not enable unattended automation.

## Required Process

1. Read `AGENTS.md`, `.agents/memory/project.md`, and relevant task memory.
2. Confirm whether the task is trivial or needs an explicit Goal Prompt.
3. If non-trivial, use or reference `tjg-strategy-planner` first.
4. Create a Goal Prompt using `docs/agent/goal-prompt-template.md`.
5. Select the smallest project skill gates required for the task.
6. Choose the relevant rubric from `docs/agent/rubrics/`.
7. Define verification, iteration policy, stop conditions, and human approval gates before editing.
8. Keep execution inside the goal scope.
9. Use `tjg-rubric-judge` at checkpoints or before final handoff when evidence must be evaluated.

## Goal Prompt Minimum

```text
Goal:
Non-goals:
Scope:
Forbidden scope:
Source of truth:
Required skills:
Acceptance criteria:
Verification:
Rubric:
Iteration policy:
Stop conditions:
Human approval gates:
```

## Prohibited Behavior

- Do not treat `/goal`, automations, worktrees, or loops as permission for unattended production work.
- Do not enable active automation or loop runners from this skill alone.
- Do not install external tools, skills, MCP servers, connectors, or scripts without explicit approval and registry/security review.
- Do not approve auto-merge, auto-deploy, production DB writes, member-data export, external notifications, public publishing, or legal/privacy/responsible-gaming policy edits.
- Do not expand scope after the goal starts; revise the goal first.

## Validation

Before execution, the Goal Prompt is valid only when:

- outcome and non-goals are observable,
- forbidden scope is explicit,
- verification is concrete,
- at least one rubric or acceptance test exists,
- stop conditions are actionable,
- human approval gates are documented for high-risk actions.

