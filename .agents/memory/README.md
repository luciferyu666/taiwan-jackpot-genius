# Repo-local Memory

狀態：Active
最後更新：2026-06-15

此目錄保存 Taiwan Jackpot Genius 的 repo-local Project Memory 與 Task Memory。

Memory 不是 Skill。Memory 先於 Skill，用來讓 Codex 在選擇 skill、工具或子任務前先理解專案已知事實、決策與風險。

## Files

| File | Purpose |
| --- | --- |
| `project.md` | Taiwan Jackpot Genius project-level memory. |
| `tasks/phase-0-project-foundation.md` | Phase 0 / WBS-00 / WBS-01 / first API slices memory. |

## Rules

- Do not store secrets, tokens, private keys, `.env`, cookies, or browser sessions.
- Do not store member data, production data, or raw official lottery source data.
- Do not store cross-project customer details in this project repo.
- Keep each memory traceable to a source file, session, WBS item, commit, or verification result.
- If memory conflicts with code, tests, WBS, or the latest user instruction, verify source files and update memory after the task.
- Use `docs/agent/memory-layer.md` as the governance document.

## Suggested Read Order

1. `AGENTS.md`
2. `.agents/memory/project.md`
3. Relevant `.agents/memory/tasks/*.md`
4. Relevant `docs/*`
5. Relevant `.agents/skills/*/SKILL.md`
