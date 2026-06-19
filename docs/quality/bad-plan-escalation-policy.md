# Bad Plan Escalation Policy

Status: Active governance
Date: 2026-06-19
Related Goal: Goal-004 Quality Gate Expansion

## Purpose

Codex must not continue executing a plan after evidence shows the plan is unsafe, impossible, contradictory, or misaligned with repo state.

This policy defines when to stop and how to produce a Plan Conflict Report.

## Stop Conditions

Stop and escalate when any of the following appear:

- Validation command is missing, impossible, or contradicts the requested completion criteria.
- Required files, task packets, source docs, fixtures, tests, or credentials are missing.
- Allowed scope is insufficient to complete the requested outcome.
- Forbidden scope is required to continue.
- Production secret, token, private key, browser cookie, member data, or production DB access is required.
- External tool, connector, script, skill, remote service, publishing action, or automation is unapproved.
- Tests or command output contradict the Strategy Brief or implementation assumption.
- The plan forces a known broken workflow, repeated failed command, or false verification claim.
- The work is stuck in confirmation-only recursion with no new evidence or deliverable.
- The plan conflicts with `AGENTS.md`, current Goal Contract, safety policy, product boundary, or human approval gates.
- The task is ambiguous and multiple interpretations would affect scope, safety, runtime behavior, API contracts, dependencies, automation, or product claims.
- The plan would force over-engineering, such as unnecessary abstraction, dependency addition, framework expansion, or deferred-goal implementation.
- Implementation requires touching forbidden scope or unrelated files.

If multiple safe interpretations exist, Codex must state them and stop unless the Goal Contract authorizes a conservative choice. Codex must not invent assumptions silently.

Evidence showing a missing Strategy Brief, missing required tests, missing
verification, or forbidden-scope changes must be judged as `Needs Review`,
`Blocked`, `Stop`, or `Escalate` rather than `Pass`.

If following the plan would cause over-engineering, Codex should stop and
propose a simpler plan before editing. Confirmation-only recursion remains a
stop condition. If a plan conflicts with repo state, Codex must stop and
produce a Plan Conflict Report.

## Allowed Safe Actions After Stop

After a stop condition is hit, Codex may:

- Read relevant local files.
- Run non-mutating diagnostic commands.
- Record evidence.
- Produce a Plan Conflict Report.
- Propose a revised plan.

Codex must not make code, runtime, production, external-write, dependency, or automation changes unless the revised plan is explicitly safe and approved.

## Plan Conflict Report Template

```text
Plan Conflict Report

Goal:

Conflict type:
- Missing source | Missing validation | Scope conflict | Safety conflict | Verification conflict | Tooling conflict | Other

Evidence:
- File / command / task packet evidence:

Why the current plan should stop:

Safe actions already taken:

Suggested revised plan:

Human approval needed:
- Yes / No
- Approval scope:

No-change confirmation:
- Runtime:
- Production config:
- External tools:
- Automation:
- Member data:
```

## Required Rubric Handling

When a stop condition occurs, Rubric Judge should use:

- `Blocked` when missing input, access, or approval prevents progress.
- `Stop` when continuing would violate scope, safety, product boundaries, or quality gates.
- `Escalate` when a human decision is required before continuing.

Do not convert a bad plan into `Pass` by completing unrelated docs or narrow subtasks.

## No-Claim-Without-Verification

If the plan requires a claim about test, benchmark, model, CI, dependency, deployment, production, security, or external-tool status, the claim needs direct evidence. If evidence is unavailable, record it as unverified and do not present it as fact.
