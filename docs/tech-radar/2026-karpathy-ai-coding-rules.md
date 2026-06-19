# Karpathy-Style Minimal AI Coding Rules

狀態：Governance radar
日期：2026-06-19
來源：Notion「AI 編程效率工具：Andre Karpathy 核心規則簡報 (1)」
關聯：Goal-004 Quality Gate Expansion

## Summary

The Notion page summarizes four lightweight rules for using AI coding assistants effectively:

1. Think before coding.
2. Avoid over-engineering.
3. Make precise modifications.
4. Execute toward the goal.

Taiwan Jackpot Genius adopts these ideas as quality-governance behavior rules for Codex / Agent work. They are not runtime features, not external skills, not a tool installation, and not permission to accept generated code without review.

## Naming Correction

The source title says "Andre Karpathy". The correct public name is "Andrej Karpathy".

## Source Caveat

The Notion brief references a "120k stars" claim. That claim is not treated as verified in this repository because no concrete GitHub repository URL, snapshot date, or commit/source citation was provided in the task packet.

If a future task needs to rely on the star-count claim, it must add:

- the exact repository URL,
- the observed date,
- the source of the count,
- and whether the count is used as evidence or only background context.

## Relationship To Vibe Coding

These rules overlap with "vibe coding" in that the developer may use AI to move quickly from intent to implementation. Taiwan Jackpot Genius does not adopt the unsafe form of vibe coding where generated code is accepted without reading, testing, or reviewing the diff.

The accepted TJG interpretation is:

- AI can accelerate local exploration and implementation.
- The human or supervising Agent must still review intent, scope, diff, tests, and evidence.
- Quality gates, TDD where required, security/privacy boundaries, and lottery compliance are not optional.

## TJG Adoption Position

TJG adopts the four rules as governance rules because they reinforce existing Agent OS policies:

- Strategy-first planning before broad edits.
- Goal Contracts for durable work.
- Minimal, task-relevant diffs.
- No dependency, framework, runtime, or production expansion without approval.
- Verification evidence before completion claims.
- Rubric Judge review for governance, release-sensitive, security-sensitive, or multi-step work.

## Not Runtime Behavior

This radar entry does not:

- change runtime behavior,
- change frontend UI,
- change backend APIs,
- add dependencies,
- install external skills,
- execute external scripts,
- enable automation,
- change `codex-check`,
- or authorize production workflow changes.

## Anti-Pattern Warning

This is not permission to "accept all" AI-generated code.

Every TJG Agent task still requires:

- task and source clarification,
- allowed / forbidden scope review,
- diff review,
- targeted tests when applicable,
- `codex-check` or documented limitation,
- verification evidence,
- and project state / WBS / memory updates when appropriate.

## Decision

Adopt as a quality-governance reference under Goal-004. Keep it checklist-based and documentation-first. Do not add automated scoring until the gate has been proven on multiple real TJG tasks and cannot mask missing evidence.
