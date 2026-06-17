# ADR-Agent-004: Adopt Goal-Oriented Agent Management as a Scoped Completion Contract

日期：2026-06-17
狀態：Accepted

## Context

Taiwan Jackpot Genius 已具備 Memory Layer、Project Skills、Strategy-First Agent Pattern、Loop Engineering governance 與 release verification gates。

新的 Notion 來源《AI Agent 自動化與「目標模式」實務指南》指出，長任務不應只靠一次性 prompt 或無限制自動化，而應先定義可觀測 outcome、rubric、iteration policy、stop conditions、human approval gates 與 verification evidence。

同時，OpenAI Codex 官方文件目前已描述 Goal mode 與 `/goal`：它適合有清楚目標、驗證迴圈與明確停止條件的長任務。此功能可作為執行介面，但 Taiwan Jackpot Genius 仍需保留自己的專案治理邊界。

## Decision

Taiwan Jackpot Genius 正式採用 Goal-Oriented Agent Management Pattern。

正式定位：

```text
Goal-Oriented Agent Management is a scoped completion contract for long-running or high-impact Codex work.
It is not unattended production automation permission.
```

它在本專案中的角色是：

- Strategy Brief 定義 why、trajectory、allowed scope 與 revision gate。
- Goal Prompt 定義 concrete outcome、non-goals、source of truth、verification、rubric、iteration policy 與 stop conditions。
- Rubric Judge 用 evidence 判斷 pass、needs revision、blocked、stop 或 escalate。
- Loop Engineering 管理 recurring work、runner safety、worktree isolation、audit 與 promotion gates。
- Release Check 管理 final merge / handoff readiness。

## Adopted Artifacts

- `docs/agent/goal-oriented-agent-management-layer.md`
- `docs/agent/goal-prompt-template.md`
- `docs/agent/rubrics/`
- `.agents/skills/tjg-goal-mode/SKILL.md`
- `.agents/skills/tjg-rubric-judge/SKILL.md`

## Policy

Use Goal-Oriented Agent Management when work is:

- long-running,
- multi-step,
- high-impact,
- ambiguous,
- automation-backed,
- loop / worktree / subagent oriented,
- security-sensitive,
- release-sensitive,
- or likely to modify WBS, API contracts, data pipeline, recommendation logic, frontend workflows, auth, privacy, deployment, or Agent governance.

For trivial edits, an implicit task packet is enough.

For non-trivial work, the sequence is:

1. Read memory and project governance.
2. Create or confirm a Strategy Brief.
3. Create a Goal Prompt when the task needs a durable objective or repeated iteration.
4. Execute inside scope.
5. Judge against the selected rubric and evidence.
6. Run release checks.
7. Update memory / WBS / project state when the decision should persist.

## Explicit Non-Adoption

This ADR does not approve:

- unattended production repair,
- auto-merge,
- auto-deploy,
- production database writes,
- member-data export,
- external notification,
- public publishing,
- legal / privacy / responsible-gaming policy edits without human review,
- external tool installation,
- or any runner that bypasses Loop Engineering governance.

`/goal` may be used only as a user-controlled Codex surface for a bounded objective. It must not be treated as permission to exceed AGENTS.md, security review, product boundaries, loop safety policy, or human approval gates.

## Consequences

Positive:

- Long-running Agent work becomes easier to evaluate.
- Completion depends on evidence, not narrative.
- Doer / Judge separation can be used without creating uncontrolled subagents.
- Goal mode can be used consistently across manual runs, worktrees, future loop PoCs, and release handoffs.

Costs:

- Non-trivial tasks need a small amount of upfront task framing.
- Rubrics must stay concise or they will become process overhead.
- Goal prompts must not duplicate the entire project context.

## Sources

- Notion source：AI Agent 自動化與「目標模式」實務指南，`https://app.notion.com/p/382baa9ca5ec80fda813f89e565ccaf1`
- Notion confirmation：Goal-Oriented Agent Management 已正式納入 Taiwan Jackpot Genius，`https://app.notion.com/p/382baa9ca5ec805ea292f4375f503632`
- OpenAI Codex use case：Follow a goal，`https://developers.openai.com/codex/use-cases/follow-goals`
- OpenAI Codex app commands：`https://developers.openai.com/codex/app/commands`
- OpenAI Codex automations：`https://developers.openai.com/codex/app/automations`
- OpenAI Codex worktrees：`https://developers.openai.com/codex/app/worktrees`
- OpenAI AGENTS.md guide：`https://developers.openai.com/codex/guides/agents-md`
- OpenAI Codex skills：`https://developers.openai.com/codex/skills`
