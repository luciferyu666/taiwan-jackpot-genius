# Agent Plan Compliance and Execution Deviation Radar

Status: Adopt as Goal-004 governance input
Date: 2026-06-19
Source intake: Notion report title provided in task packet, "AI Agent 執行偏差深度分析：從模型推理崩潰到系統化遵循策略報告 (1)"

## Purpose

This radar entry captures the report as a Taiwan Jackpot Genius quality-governance artifact. It does not install tools, enable automation, change runtime behavior, or modify production workflows.

The adopted lesson is narrow:

```text
Agent reasoning quality is not the same thing as execution discipline.
TJG needs explicit plan-compliance gates, deviation classification,
bad-plan escalation, and verification evidence.
```

## Key Findings

### Reasoning Ability Is Not Execution Discipline

A model can understand a request and still skip required steps, execute them out of order, drift into forbidden scope, or claim verification without evidence. TJG should judge execution by artifacts, commands, and scope control, not by whether the written plan sounded reasonable.

### Long Prompts Are Not Control Systems

Long instructions help orient the Agent, but they are insufficient as the only control surface. Durable control needs smaller contracts:

- Goal Contract.
- Strategy Brief.
- Required skill gates.
- Plan Compliance Gate.
- Rubric Judge.
- Verification evidence.
- Bad-plan escalation path.

### Plan Compliance Is Measurable

TJG can measure whether an Agent followed a plan through three dimensions:

- Coverage: required plan items were completed or explicitly recorded as blocked.
- Order: required sequencing was respected, especially strategy, TDD, verification, and review gates.
- Out-of-bounds: forbidden scope stayed untouched.

The first implementation is a checklist-based governance gate, not automated scoring.

### Bad Plans Can Hurt More Than No Plan

An Agent should not continue executing a plan after evidence shows that the plan conflicts with repo state, missing files, safety policy, tests, or required verification. Continuing can create documentation noise, fake compliance, or unsafe edits. TJG should stop and produce a Plan Conflict Report instead.

### Structural Collapse Differs From Intelligent Shortcut

Some deviations are accidental structural failures, such as missing a required verification step. Others are intelligent shortcuts, where the Agent deliberately skips a prescribed step because a faster path appears plausible.

TJG treats both as reviewable deviations. Intelligent shortcuts may be acceptable only when they are explicitly justified, remain in scope, preserve safety boundaries, and still leave verification evidence.

### Execution Discipline Requires Gates

Prompt wording alone is not enough. Execution discipline must be reinforced through:

- Goal contracts with observable outcomes and non-goals.
- Stop conditions.
- Tool and scope boundaries.
- Required checks.
- Rubric Judge decisions.
- Project state and memory updates for durable lessons.

## TJG Adoption Decision

Adopt this report as Goal-004 Slice 2 governance input.

Implemented artifact targets:

- `docs/agent/agent-execution-deviation-analysis.md`
- `docs/quality/agent-plan-compliance-gate.md`
- `docs/quality/bad-plan-escalation-policy.md`
- Goal/Rubric documentation updates.
- Project state, WBS, memory, and verification evidence updates.

Non-adoption boundaries:

- No executable scoring engine.
- No external benchmark claim.
- No external skill, tool, script, or automation.
- No runtime, frontend, backend, migration, CI, or production workflow change.

## Source Caution

Any model-specific benchmark claim, vendor comparison, or detailed empirical result from the source report must be independently confirmed against primary sources before TJG treats it as an authoritative benchmark fact.

Until confirmed, this radar entry uses the report as methodology input only.

## Maintenance

Owner: Agent governance / Goal-004 quality gate track.

Update when:

- Goal Prompt or Rubric Judge rules change.
- A plan-compliance checklist becomes executable.
- A real TJG task exposes a new deviation class.
- External benchmark claims are confirmed from primary sources.
