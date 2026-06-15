# Codex Agent Memory Layer

版本：v0.1
狀態：Active governance
最後更新：2026-06-15

## 1. 目的

本文件將 Codex AI Agent 架構升級為 Memory-first operating model。

下一階段的生產力提升不再優先來自新增更多 Skills，而是來自建立可治理、可追溯、可審查的 Memory Layer，讓 Agent 將每個專案的經驗沉澱下來，並在下一個專案中安全複用。

本文件採用 Dreaming-style memory consolidation 的概念：讓 Agent 在任務之間整理過去 session、repo 文件、交付結果與決策紀錄，產生去重、更新、分層的記憶。不直接採用任何外部 managed memory API；若未來要導入具體 Dreaming / memory tooling，必須先通過安全、隱私、成本與 rollback 審查。

## 2. New Codex Agent Architecture

```text
Layer 1
Memory Layer
(Dreaming-style consolidation)

Layer 2
Skills Layer

Layer 3
Tools Layer

Layer 4
Agents Layer

Layer 5
Projects Layer
```

Layer 的責任：

| Layer | Role | Taiwan Jackpot Genius Default |
| --- | --- | --- |
| Layer 1：Memory Layer | 保存、整理、去重、更新跨專案與專案內經驗。 | Active governance; project/task memory committed only when safe. |
| Layer 2：Skills Layer | 將穩定 workflow 轉成可重複 gate。 | Existing Global / Project / Task Skills. |
| Layer 3：Tools Layer | 使用 CodeGraph、Headroom、CLI、MCP、connector 等工具。 | Candidate / gated tooling only. |
| Layer 4：Agents Layer | 協調 Codex、reviewer、QA、ship、sub-agent 等角色。 | Multi-role review protocol. |
| Layer 5：Projects Layer | 實際產品、repo、WBS、PRD、程式碼與交付物。 | Taiwan Jackpot Genius project workspace. |

核心變化：

- Memory 先於 Skills：先讀取相關記憶，再決定是否需要 skill。
- Skills 不再無限制增加：只有重複、穩定、可評估的 workflow 才轉成 Skill。
- Tools 不直接進入預設流程：工具需要 priority matrix、security review、benchmark、rollback。
- Agents 不依賴單一上下文：透過 memory packet 取得可追溯背景。
- Projects 是記憶的來源，不是記憶的唯一保存位置。

## 3. Memory Scope

### 3.1 Global Memory

跨專案共用，但不得直接存放在 Taiwan Jackpot Genius repo 內。

建議位置：

```text
C:\Users\vince\.codex\memory\global\
```

內容類型：

| Memory Type | Examples | Storage Rule |
| --- | --- | --- |
| 開發習慣 | 偏好 TDD、先讀 repo、先建 vertical slice。 | 可保存為抽象習慣。 |
| 程式風格 | 英文 code identifiers、繁中 docs、commit message 用英文。 | 可保存。 |
| 提案格式 | PRD / WBS / Epic / acceptance criteria / verification。 | 可保存模板。 |
| 報價策略 | 報價拆分、風險 buffer、維護期假設。 | 只保存抽象策略，不保存客戶私密價格。 |
| 客戶溝通模式 | 偏好短更新、明確驗證、可追溯文件。 | 只保存非敏感偏好。 |

Global Memory 不得包含：

- 客戶個資、聯絡方式、私人對話。
- 合約、報價明細、付款資料。
- secrets、tokens、cookie、browser session。
- 未授權跨專案共享的 source code 或資料。
- 任何專案的 production data、member data、正式資料 dump。

### 3.2 Project Memory

每個專案獨立記憶。Taiwan Jackpot Genius 的 repo-local project memory 位於：

```text
.agents/memory/project.md
```

適合保存：

- 產品邊界。
- 架構決策。
- WBS / Epic 狀態。
- 重要 commit 與驗證結果。
- 已知風險。
- 下一步實作方向。
- 專案專屬 Agent 操作規則。

Project Memory 可提交到 Git，但必須符合以下條件：

- 不含 secrets、tokens、private keys、cookies。
- 不含會員個資、推薦紀錄個資、正式資料。
- 不含未授權的跨專案資訊。
- 每筆記憶需有日期、來源、狀態與檢視週期。

### 3.3 Task Memory

任務級記憶位於：

```text
.agents/memory/tasks/
```

建議粒度：

- `phase-0-project-foundation.md`
- `phase-1-api-vertical-slices.md`
- `phase-2-frontend-scaffold.md`
- `phase-3-ml-backtesting.md`

Task Memory 保存任務內學到的具體經驗：

- 哪些做法有效。
- 哪些做法曾失敗。
- 哪些檔案最容易被同步漏掉。
- 哪些檢查必須跑。
- 哪些決策不應重開。

## 4. Memory Record Schema

每筆記憶建議使用以下欄位：

| Field | Meaning |
| --- | --- |
| `id` | Stable memory id. |
| `scope` | `global`, `project`, or `task`. |
| `project` | Project name, if project/task scoped. |
| `phase` | Task phase or WBS, if task scoped. |
| `status` | `active`, `candidate`, `superseded`, `deprecated`, `blocked`. |
| `source` | Session, file, commit, WBS, Notion, or user instruction. |
| `created_at` | Date created. |
| `updated_at` | Date updated. |
| `review_after` | Review date or trigger. |
| `memory` | The actual memory statement. |
| `evidence` | Links to repo files, commits, tests, docs, or raw session. |
| `do_not_generalize` | What must not be applied to other projects. |

## 5. Dreaming-style Consolidation Workflow

Use this workflow after major project milestones, long sessions, or repeated failures:

1. Gather sources:
   - current project memory,
   - task memory,
   - WBS execution log,
   - project state,
   - commits,
   - session export,
   - test and verification results.
2. Classify memories:
   - global reusable,
   - project-specific,
   - task-specific,
   - stale,
   - contradicted,
   - unsafe to store.
3. Deduplicate:
   - merge repeated statements,
   - keep latest verified state,
   - preserve source pointers.
4. Resolve contradictions:
   - prefer newer user instruction,
   - prefer verified repo state over stale planning,
   - preserve uncertainty as a risk flag.
5. Write output to a separate reviewable memory file first.
6. Human or maintainer review before promoting to active memory.
7. Update `docs/99-project-state.md`, WBS, or registry only when project state truly changed.

Inspired by Anthropic Dreams behavior, the consolidation output should not destructively modify the input memory. Always keep a recoverable source path.

## 6. Retrieval Rules

Before non-trivial Codex tasks:

1. Read `AGENTS.md`.
2. Read relevant project memory:
   - `.agents/memory/project.md`
   - relevant `.agents/memory/tasks/*.md`
3. Read only the smallest relevant docs from `docs/`.
4. Select skills after memory retrieval.
5. Use tools only if memory and source files do not answer the question.

Memory is a routing layer, not a substitute for source files. If memory conflicts with code, tests, WBS, or latest user instruction, verify against the source and update memory later.

## 7. Security and Privacy Rules

- Do not store secrets, tokens, private keys, `.env`, browser cookies, or session credentials in memory.
- Do not store member data, official production data, payment data, or private customer data.
- Do not let memory from GuardVision Edge, Taiwan Jackpot Genius, or n1-tn-kh-manhole-pullbox-geolocator bleed into another project unless it is explicitly abstracted into Global Memory.
- Do not store raw session transcripts as active memory; store the path and a summary.
- Do not allow external memory tools to rewrite `AGENTS.md`, `.agents/memory`, WBS, or project-state files without a reviewed task.
- Any cross-project memory promotion requires source, sensitivity review, and `do_not_generalize` notes.

## 8. Promotion Criteria

A memory can be promoted when:

- It has at least one concrete source.
- It is useful for future task routing or decision-making.
- It is not just a one-off implementation detail.
- It does not contain secrets or sensitive data.
- It has a clear scope.
- It has a review date or supersession trigger.

Do not promote:

- stale planning that is contradicted by repo state,
- unverified tool claims,
- raw logs,
- private customer facts,
- context that only mattered for one command.

## 9. Initial Project Memory Files

| File | Purpose |
| --- | --- |
| `.agents/memory/README.md` | Repo-local memory operating guide. |
| `.agents/memory/project.md` | Taiwan Jackpot Genius project memory. |
| `.agents/memory/tasks/phase-0-project-foundation.md` | WBS-00 / WBS-01 / first vertical slices task memory. |

## 10. Sources

- Anthropic Dreams documentation：`https://platform.claude.com/docs/en/managed-agents/dreams`
- Session export：`C:\Users\vince\Downloads\taiwan-jackpot-genius-Session.md`
- Raw session：`C:\Users\vince\.codex\sessions\2026\06\12\rollout-2026-06-12T11-29-07-019eb9e0-54e5-7c41-a6da-6e7ec38e2a4a.jsonl`
- Project state：`docs/99-project-state.md`
- WBS execution log：`docs/10-wbs.md`
