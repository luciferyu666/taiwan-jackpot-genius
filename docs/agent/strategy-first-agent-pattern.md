# Strategy-First Agent Pattern

版本：v0.1
狀態：Active protocol
最後更新：2026-06-17

## 1. Purpose

This protocol prevents Codex work from becoming a sequence of reactive edits. It requires a task strategy before meaningful execution and a strategy review after execution.

## 2. Sequence

1. Read `AGENTS.md`.
2. Read `.agents/memory/project.md` and relevant task memory.
3. Identify whether the task is trivial or non-trivial.
4. For non-trivial tasks, use `tjg-strategy-planner`.
5. Produce a Strategy Brief with mission, non-goals, scope, tactical phases, validation, stop conditions, human approval gates, and revision gate.
6. For durable, high-impact, loop-backed, automation-adjacent, worktree-backed, security-sensitive, release-sensitive, or governance-changing work, use `tjg-goal-mode` to define Goal Prompt, rubric, iteration policy, and stop conditions.
7. Select the smallest relevant project skill gates.
8. Execute tactical phases without exceeding the Strategy Brief or Goal Prompt.
9. Stop and revise the strategy when a Strategy Revision Gate triggers.
10. Run validation.
11. Use `tjg-rubric-judge` when Goal Mode, loop PoC, release-sensitive, or high-impact work requires evidence-based completion review.
12. Use `tjg-strategy-self-review` before final handoff for non-trivial work.

## 3. Strategy Brief Minimum Shape

```text
Mission:
Non-goals:
Context:
Constraints:
Allowed scope:
Forbidden scope:
Tactical phases:
Validation plan:
Stop conditions:
Human approval gates:
Strategy revision gate:
```

## 4. Practical Examples

### Data Import

Strategy:

- Treat official source terms, data format, date conversion, draw-number uniqueness, rejected-row reporting, and fixture tests as first-class constraints.
- Do not add scraping or automated downloads until source terms and failure handling are documented.
- Validate import behavior with fixture tests before expanding source coverage.

### CI Failure Triage

Strategy:

- Classify the failure first: dependency, lint, type, test, migration, security scan, or environment.
- Read the smallest relevant logs and changed files.
- Avoid broad dependency changes unless the failure evidence points there.
- Stop when credentials, production config, or external write access is needed.

### Recommendation Backtest

Strategy:

- Define random baseline, time ordering, leakage boundaries, model version, and metrics before coding.
- Never use future draw data in training, scoring, or evaluation.
- State that historical results do not guarantee future outcomes.
- Stop if data split definitions, raw draw data, or model versioning cannot be preserved.

### Frontend Page Slice

Strategy:

- Start with the page job, user role, API contract, responsive states, accessibility, and disclaimer placement.
- Favor trustworthy data-product clarity over gambling hype.
- Do not build marketing hero pages when the task needs a usable product page.
- Verify layout with type check and browser or screenshot evidence when a local UI exists.

## 5. Stop Conditions

Stop execution and revise the strategy when:

- the task requires files outside allowed scope,
- tests fail twice without a new hypothesis,
- the approach conflicts with product boundaries,
- a security-sensitive area appears unexpectedly,
- a tool wants to install, publish, deploy, or write externally,
- a loop exceeds planned iteration, runtime, or diff limits.

## 6. Output Discipline

The final handoff should include:

- what strategy was used,
- what Goal Prompt or rubric was used when durable work required it,
- what changed,
- what checks ran,
- any strategy deviation or residual risk,
- next task if the strategy intentionally deferred work.
