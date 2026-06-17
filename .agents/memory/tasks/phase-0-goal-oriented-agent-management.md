# Task Memory: Phase 0 Goal-Oriented Agent Management

狀態：Active
最後更新：2026-06-17

## Scope

This task memory records the formal adoption of Goal-Oriented Agent Management for Taiwan Jackpot Genius.

## Decisions

- Goal-Oriented Agent Management is adopted as a scoped completion contract for long-running or high-impact Codex work.
- It sits after Strategy-First planning and before task execution, rubric judging, Loop Engineering PoCs, or release handoff.
- Notion confirmation page reviewed on 2026-06-17 records the same formal status: adopted as long-task completion contract and governance layer, not unattended automation or production runner authorization.
- OpenAI Codex currently documents Goal mode and `/goal`, but Taiwan Jackpot Genius treats it as an optional execution surface, not as permission for unattended production automation.
- The project default remains manual Goal Prompt + evidence-based Rubric Judge unless the user explicitly enables a bounded Codex goal.
- Active automation, loop runners, deploys, production writes, external notifications, public publishing, and legal/privacy/responsible-gaming edits still require separate human approval gates.

## Artifacts

- `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md`
- `docs/agent/goal-oriented-agent-management-layer.md`
- `docs/agent/goal-prompt-template.md`
- `docs/agent/rubrics/`
- `.agents/skills/tjg-goal-mode/SKILL.md`
- `.agents/skills/tjg-rubric-judge/SKILL.md`
- Notion confirmation: `https://app.notion.com/p/382baa9ca5ec805ea292f4375f503632`

## Reuse Notes

- Use `tjg-goal-mode` before multi-step or durable tasks.
- Use `tjg-rubric-judge` after Doer work, loop PoCs, release-sensitive work, or governance updates.
- Keep rubrics concise; do not turn every checklist into a new Skill.

## Do Not Generalize

- Do not assume other projects should inherit Taiwan Jackpot Genius lottery, privacy, recommendation, or responsible-gaming rubrics.
- Do not use `/goal` to bypass project AGENTS.md, Skill Registry, security review, or Loop Engineering governance.
