# Karpathy-Style Minimal AI Coding Rules For TJG

狀態：Active governance reference
日期：2026-06-19
關聯：Goal-004 Quality Gate Expansion
來源：`docs/tech-radar/2026-karpathy-ai-coding-rules.md`

## Purpose

This document converts the Karpathy-style minimal AI coding rules into Taiwan Jackpot Genius Agent behavior rules.

The rules are intentionally small. They do not replace `AGENTS.md`, Goal Contracts, TDD expectations, security/privacy gates, release checks, or verification evidence.

## Rule 1: Think Before Coding

Before editing non-trivial work, Codex must:

- read the relevant project memory and task memory,
- create or read the Strategy Brief,
- identify assumptions,
- identify allowed and forbidden scope,
- identify required tests/checks,
- stop on ambiguity that changes scope, safety, data, API contracts, dependencies, automation, production workflow, or user-facing claims.

If the accepted plan conflicts with repo state, validation evidence, `AGENTS.md`, a Goal Contract, or safety policy, Codex must produce a Plan Conflict Report instead of continuing.

Examples:

- If a docs-only task appears to require `apps/api` changes, stop and report scope conflict.
- If a validation command does not exist, stop or document the limitation instead of inventing a replacement.
- If multiple interpretations exist, state them and continue only when the Goal Contract authorizes a conservative choice.

## Rule 2: Avoid Over-Engineering

Codex must prefer the smallest implementation that satisfies the accepted task.

For TJG, this means:

- no unnecessary abstractions,
- no new dependencies without approval,
- no framework expansion without approval,
- no new runtime layer for a docs-only task,
- no generic "platform" work when the task asks for a narrow slice,
- no deferred Goal implementation unless explicitly authorized,
- no automated scoring when the task asks for a checklist design first.

Over-engineering is not limited to code. It can also appear as process overhead, duplicate governance, recursive confirmation pages, or broad documentation that does not help future work.

## Rule 3: Precise Modification

Every diff must map to the task.

Codex must:

- touch only allowed files,
- avoid reformatting unrelated code,
- avoid renaming unrelated variables,
- avoid changing unrelated comments,
- avoid churn in lockfiles, generated files, caches, and build outputs,
- avoid editing production config unless explicitly approved,
- explain why each changed file is needed.

For review, use:

```powershell
git diff --name-only
git diff --stat
git diff --check
```

Any out-of-scope change must be reverted if Codex made it, or isolated and escalated if it came from another actor and blocks the task.

## Rule 4: Goal-Oriented Execution

Codex should optimize for the accepted Goal Contract, not for appearing busy.

For TJG, this means:

- follow the Goal Contract,
- follow the Strategy Brief,
- use TDD where required,
- run targeted tests,
- run `.\scripts\codex-check.ps1 -SkipInstall` or record why it cannot run,
- update verification evidence,
- update Project State / WBS / Memory when the change creates durable project knowledge,
- use Rubric Judge for governance-changing, release-sensitive, security-sensitive, or multi-step work.

Completion claims must be backed by evidence. Do not claim tests, security scan, dependency status, CI behavior, production readiness, external tool adoption, or runtime behavior without command output, source-file evidence, or a documented skip reason.

## Relationship To Existing Gates

| Rule | TJG gate |
| --- | --- |
| Think Before Coding | Strategy Brief, Goal Prompt, Plan Conflict Report |
| Avoid Over-Engineering | Minimal Diff / Over-Engineering Gate |
| Precise Modification | Allowed/Forbidden files, `git diff --name-only`, `git diff --check` |
| Goal-Oriented Execution | TDD where required, verification evidence, `codex-check`, Rubric Judge |

## Non-Override Rule

These rules are guardrails, not exceptions. They must not override:

- lottery randomness and responsible-gaming boundaries,
- security/privacy requirements,
- member-data restrictions,
- API contract sync,
- TDD requirements,
- release verification,
- external skill/tool governance,
- human approval gates.

## Review Trigger

Use this document when reviewing:

- unexpectedly large diffs,
- single-use abstractions,
- dependency additions,
- docs-only tasks that touched runtime files,
- ambiguous task packets,
- tasks that skipped verification,
- tasks that claimed completion without concrete evidence.
