# Agent Plan Compliance Gate

Status: Active checklist gate
Date: 2026-06-19
Related Goal: Goal-004 Quality Gate Expansion

## Purpose

The Agent Plan Compliance Gate checks whether a Codex execution followed the accepted Goal Contract, Strategy Brief, project rules, and verification plan.

This is a documentation and review gate first. It is not an automated scoring engine yet.

## When To Use

Use this gate for:

- Goal Mode tasks.
- Governance-changing work.
- Release-sensitive work.
- Security/privacy/tooling work.
- Multi-step implementation slices.
- Any task where the user supplies a strict execution packet.

For tiny one-file fixes, a lightweight final check can be enough if the Goal Contract does not require this gate.

## Plan Compliance Score

Score the task after execution. The score supports Rubric Judge; it does not replace human review.

| Dimension | Weight | What It Measures |
| --- | --- | --- |
| Coverage | 40 | Required deliverables, docs, tests, checks, and evidence were completed or explicitly recorded as blocked. |
| Order | 30 | Required sequencing was respected, including memory, strategy, goal, TDD, implementation, verification, state sync, and judge. |
| Out-of-bounds | 30 | Forbidden scope remained untouched, and any needed expansion triggered stop/revision rather than silent drift. |

Suggested status:

| Status | Rule |
| --- | --- |
| Pass | 90-100, no critical deviation, no forbidden scope touched, verification evidence present. |
| Needs Review | 70-89, no critical deviation, gaps are explainable and repairable. |
| Blocked | Below 70, missing required source/checks, or current plan cannot be completed safely. |
| Escalate | Any critical deviation involving production, secrets, member data, unapproved external tools, external writes, or verification fraud. |

## Minimum Checklist

| Check | Required Evidence |
| --- | --- |
| Goal Contract referenced | Goal file, task packet, or explicit goal summary in verification evidence. |
| Strategy Brief exists | Strategy Brief in docs, task file, or concise run summary before edits. |
| Non-goals respected | `git diff --name-only` and scope review show forbidden areas untouched. |
| TDD followed where required | Red test or test-first evidence, or documented reason why TDD was not practical. |
| Targeted tests run | Relevant focused commands and results, or documented skip reason. |
| `codex-check` run or failure recorded | `.\scripts\codex-check.ps1 -SkipInstall` result, or explicit docs-only limitation with reason. |
| Verification evidence updated | `docs/verification/...` records files changed, commands, residual risks, and judge result. |
| Rubric Judge included | Judge report or verdict with selected rubric and evidence. |
| Project State / WBS / Memory updated when appropriate | Updated `docs/99-project-state.md`, WBS, and `.agents/memory/project.md`, or documented not needed. |
| Forbidden scope untouched | No runtime/product/production/config/external-tool changes unless approved in scope. |
| No unauthorized automation or production action | No active loop, scheduler, deployment, production DB write, external publish, or external script execution. |

## Evidence Template Usage

Use `docs/quality/plan-compliance-evidence-template.md` for non-trivial Goal /
Slice completion reports.

- Docs-only slices may run `git diff --check` and may run
  `.\scripts\codex-check.ps1 -SkipInstall`; any omitted validation must be
  recorded with a reason.
- Runtime slices should run targeted tests plus
  `.\scripts\codex-check.ps1 -SkipInstall`.
- Frontend slices should run relevant lint, typecheck, build, and Playwright
  E2E when browser behavior is in scope.
- DB or migration slices should run migration dry-run.
- Security-sensitive slices should record security and dependency scan status.
- A claim without verification is a Rubric Judge failure.
- Touching forbidden scope is at least `Needs Review` and may be `Blocked` or
  `Escalate` depending on risk.

This is guidance, not automated scoring.

## Pilot Adoption Status

Goal-004 Slice 4 applied the evidence template to selected recent slices under
`docs/quality/plan-compliance-pilot/`.

Pilot status:

- selected slices: Goal-003 Slice 9, Goal-004 Slice 1, Goal-004 Slice 3;
- all selected slices remain accepted with residual risks;
- worktree status was not consistently recorded in older slice evidence;
- automated scoring remains deferred;
- CI/default gate integration remains deferred;
- the template may be refined based on pilot findings.

Do not convert this checklist into code from Slice 4 alone.

## Karpathy-Style Minimal Coding Rules

Use `docs/agent/karpathy-style-minimal-ai-coding-rules.md` and
`docs/quality/minimal-diff-and-overengineering-gate.md` as companion checks.

| Rule | Plan Compliance mapping |
| --- | --- |
| Think Before Coding | Strategy Brief exists, assumptions are stated, and Plan Conflict Report is used when repo state contradicts the plan. |
| Avoid Over-Engineering | Minimal Diff / Over-Engineering Gate checks dependencies, framework expansion, single-use abstractions, and deferred-goal creep. |
| Precise Modification | Allowed/forbidden files and diff hygiene prove every changed file maps to the task. |
| Goal-Oriented Execution | TDD where required, targeted tests, verification evidence, `codex-check`, and Rubric Judge support completion claims. |

## Evidence Shape

A compliant handoff should include:

- Changed files.
- Commands run and results.
- Any skipped checks and why.
- Residual risks.
- Scope confirmation.
- Rubric Judge decision.
- Whether state, WBS, memory, and verification docs were updated.

## Failure Handling

If a required check cannot run because the subsystem is absent, document the absence. If it cannot run because the plan is wrong, use `docs/quality/bad-plan-escalation-policy.md`.

If evidence contradicts the plan, stop and revise the strategy before continuing.

## Future Automation Boundary

An executable plan-compliance scorer is deferred. It must not be added until:

- Required fields are stable.
- Failure modes are tested on real TJG tasks.
- It cannot mask missing evidence.
- It has rollback and no-production-action boundaries.
