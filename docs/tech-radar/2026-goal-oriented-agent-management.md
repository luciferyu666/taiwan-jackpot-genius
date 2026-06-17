# Tech Radar: Goal-Oriented Agent Management and Codex Goal Mode

日期：2026-06-17
狀態：Adopted as methodology

## Summary

Notion《AI Agent 自動化與「目標模式」實務指南》建議把長任務轉成清楚 goal、rubric、iteration policy、stop condition、verification evidence 與 human approval gates。

OpenAI Codex 文件目前已提供 Goal mode / `/goal` 作為 durable objective 的執行介面。Taiwan Jackpot Genius 採用其管理模式，但不把它視為自動化授權。

## TJG Position

| Area | Decision |
| --- | --- |
| Methodology | Adopted |
| Goal Prompt | Active |
| Rubric Judge | Active |
| Codex `/goal` | Allowed only when bounded and user-controlled |
| Unattended runner | Not adopted |
| Production automation | Not adopted |
| Loop promotion | Still governed by Loop Engineering registry and safety policy |

## Why It Matters

- Long-running Codex work needs a durable definition of done.
- Agent self-assessment must be replaced with evidence-based rubric review.
- Loop PoCs need a completion contract before iteration starts.
- `/goal` can help execution, but it must stay under project governance.

## Adoption Scope

Adopted artifacts:

- `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md`
- `docs/agent/goal-oriented-agent-management-layer.md`
- `docs/agent/goal-prompt-template.md`
- `docs/agent/rubrics/`
- `.agents/skills/tjg-goal-mode/SKILL.md`
- `.agents/skills/tjg-rubric-judge/SKILL.md`

## Explicit Non-Adoption

- No active automation.
- No unattended production repair.
- No auto-merge or auto-deploy.
- No production DB writes.
- No member-data export.
- No external notifications or public publishing.
- No legal, privacy, or responsible-gaming policy edits without human review.

## Sources

- Notion source：`https://app.notion.com/p/382baa9ca5ec80fda813f89e565ccaf1`
- Notion confirmation：`https://app.notion.com/p/382baa9ca5ec805ea292f4375f503632`
- OpenAI Codex Follow a goal：`https://developers.openai.com/codex/use-cases/follow-goals`
- OpenAI Codex app commands：`https://developers.openai.com/codex/app/commands`
- OpenAI Codex automations：`https://developers.openai.com/codex/app/automations`
