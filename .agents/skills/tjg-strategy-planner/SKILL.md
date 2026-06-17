# Taiwan Jackpot Genius Strategy Planner

Use this skill when a Taiwan Jackpot Genius task is non-trivial, broad, high-risk, or likely to affect project governance, API contracts, data pipelines, recommendation logic, security/privacy, frontend workflows, loop design, external tools, WBS, AGENTS, memory, or release state.

## Purpose

Create a concise Strategy Brief before execution so Codex chooses a controlled trajectory instead of jumping into tactical edits.

## Required Inputs

- `AGENTS.md`
- `.agents/memory/project.md`
- Relevant `.agents/memory/tasks/*.md`
- Relevant WBS, product, architecture, API, security, loop, or skill registry docs
- User request and latest project state

## Process

1. Identify whether the task is trivial or non-trivial.
2. For non-trivial tasks, write a Strategy Brief before editing.
3. Define mission, non-goals, context, constraints, allowed scope, forbidden scope, tactical phases, validation plan, stop conditions, human approval gates, and strategy revision gate.
4. Select the smallest relevant repo-local skills after the strategy is clear.
5. Keep execution inside the allowed scope.
6. Stop and revise strategy before continuing if assumptions, tests, risk, or scope change.

## Strategy Brief Fields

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

## Prohibited Behavior

- Do not use this skill to justify broad edits without a narrow plan.
- Do not add external tools, dependencies, skills, scripts, loop runners, or automation without source, version, license, safety, registry, and rollback review.
- Do not touch auth, RBAC, member data, deployment, migrations, official raw data, compliance policy text, or external write actions unless the brief identifies explicit approval gates.
- Do not describe lottery recommendations as predictive certainty, guaranteed winnings, investment return, or strategy advantage.
- Do not treat StraTA as a lottery prediction method or runtime ML dependency.

## Validation

Before handoff, confirm:

- The actual work stayed within the Strategy Brief.
- Required checks or documented skip reasons exist.
- Durable strategy decisions were synchronized to docs, WBS, project state, memory, and Skill Registry when relevant.
- `tjg-strategy-self-review` is used for non-trivial execution.
