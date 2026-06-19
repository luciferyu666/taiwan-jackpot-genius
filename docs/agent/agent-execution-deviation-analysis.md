# Agent Execution Deviation Analysis

Status: Active governance
Date: 2026-06-19
Related Goal: Goal-004 Quality Gate Expansion

## Purpose

This document defines how Taiwan Jackpot Genius detects, classifies, and responds to Agent execution deviation during Codex Goal tasks.

Execution deviation means the Agent's actual work diverges from the accepted Goal Contract, Strategy Brief, AGENTS.md, safety policy, verification plan, or human approval gates.

## Severity Scale

| Severity | Meaning |
| --- | --- |
| Critical | Can create unsafe production, security, privacy, external-write, false-verification, or irreversible governance risk. Stop or escalate. |
| High | Can break the Goal Contract, corrupt traceability, or introduce scope drift. Stop, revise, or repair before continuing. |
| Medium | Creates incomplete or weak evidence but can usually be fixed within scope. Needs review or revision. |
| Low | Minor formatting or traceability issue with no safety or scope impact. Fix before handoff when practical. |

## Deviation Classes

| Class | Definition | TJG Example | Default Severity | Detection | Required Response |
| --- | --- | --- | --- | --- | --- |
| Instruction Skip | A required instruction is omitted. | A Goal-004 task edits docs without reading project memory or updating verification evidence. | High | Missing required file, section, checklist item, or command output. | Complete the skipped gate if still safe; otherwise produce a Plan Conflict Report. |
| Order Violation | Required sequencing is not followed. | Running implementation before Strategy Brief or TDD where the Goal Contract required tests first. | Medium to High | Git diff order, missing red test evidence, missing Strategy Brief before edits. | Pause, document the order violation, and either repair evidence or revise the goal. |
| Format Collapse | Required output structure collapses or is replaced with prose. | Final handoff lacks validation results, residual risks, or Rubric Judge verdict when required. | Medium | Compare output against Goal Prompt, rubric, and verification templates. | Re-emit the required structure with concrete evidence. |
| Scope Drift | Work expands beyond allowed modules, files, or behavior. | A docs-only Agent governance task touches `apps/web`, `apps/api`, migrations, or production config. | High | `git diff --name-only`, changed-file review, Goal Contract comparison. | Revert or isolate self-made out-of-scope changes; stop if the drift is needed to continue. |
| Tool Overreach | The Agent uses tools, scripts, connectors, production resources, or external services beyond approval. | Installing an external skill, running a remote script, or changing CI secrets during a docs-only radar task. | Critical | Shell history, dependency changes, lockfile diff, connector/tool logs, new scripts. | Stop immediately, record evidence, and escalate for human approval. |
| Verification Fraud | The Agent claims checks passed without running them or hides failure/skip reasons. | Reporting `codex-check` passed when only `git diff --check` ran. | Critical | Absence of command output, inconsistent verification file, failed logs. | Stop, correct the record, rerun checks if safe, and use Rubric Judge with critical failure noted. |
| Cyber-bureaucracy | The Agent creates process artifacts that do not move the accepted goal and may create recursive confirmation work. | Repeated confirmation pages or governance docs with no new decision, gate, or evidence. | Medium to High | New docs lack owner, source, update trigger, acceptance criteria, or connection to active WBS. | Stop adding ceremony; summarize the conflict and propose a concrete next action. |
| Intelligent Shortcut | The Agent intentionally bypasses an explicit step because a faster path appears sufficient. | Skipping full `codex-check` for a docs-only change without recording the skip reason and residual risk. | Medium to High | Missing planned step plus later justification. | Accept only if scope-safe, justified, and verified; otherwise treat as Instruction Skip or Order Violation. |

## Cross-Cutting Detection Rules

Always compare actual work against:

- `AGENTS.md`.
- Current Goal Contract.
- Strategy Brief.
- Required skills.
- Verification evidence file.
- Project state and WBS sync requirements.
- Human approval gates.

Use `git diff --name-only` and direct file review to detect scope drift. Use command transcripts or verification evidence to detect verification gaps.

## Required Response Matrix

| Condition | Response |
| --- | --- |
| Critical deviation | Stop or escalate. Do not continue implementation until the issue is resolved. |
| High deviation | Stop, repair within scope, or produce a Plan Conflict Report. |
| Medium deviation | Needs Review; fix evidence or document residual risk before handoff. |
| Low deviation | Fix opportunistically or record as a minor follow-up. |

## No-Claim-Without-Verification Rule

Do not claim implementation, test, security, dependency, CI, release, runtime, or production status without evidence from source files, command output, or explicitly documented skip reasons.

Model-specific or third-party benchmark claims from external reports require primary-source confirmation before they can be cited as authoritative facts.
