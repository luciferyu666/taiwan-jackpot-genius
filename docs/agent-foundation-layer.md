# Codex AI Agent Foundation Layer

版本：v0.1
狀態：Draft
最後更新：2026-06-17

## 1. 目的

本文件定義 Taiwan Jackpot Genius 專案的 Codex AI Agent 底層能力規劃。此層級優先於一般產品功能開發，用來讓 Agent 能安全地保存經驗、建立 Skills、搜尋能力、使用工具、管理角色、評估結果與演進專案作業系統。

此文件不是要求每次任務都安裝外部技能，而是建立一套可治理的 Foundation Layer，使可重複工作流程能先沉澱為 Memory，再在確定需要固定執行 protocol 時抽取為 Skill；外部技能與工具也只能在審查後被納入專案能力庫。

## 2. Foundation Layer 模組

| 模組 | 架構定位 | 專案用途 | 當前狀態 |
| --- | --- | --- | --- |
| Memory Layer | Layer 1 / Dreaming-style Memory | 定義 Global / Project / Task Memory、repo-local memory、consolidation、promotion 與 privacy gates。 | Active governance |
| Strategy-First Control | Agent Decision Governance | 定義 StraTA-inspired Strategy Brief、Strategy Revision Gate、Strategy Self-Review。 | Active methodology |
| Goal-Oriented Agent Management | Agent Completion Governance | 定義 Goal Prompt、rubric、iteration policy、stop conditions、human approval gates 與 evidence-based judge。 | Active methodology |
| Global Skills Profile | Global Foundation Layer | 定義所有專案預設繼承的精簡治理技能。 | Active global profile |
| Project Skills Profile | Project Layer | 定義 Taiwan Jackpot Genius 專案級設計、合規、技術棧、API contract 與 domain workflow 技能。 | Active project profile |
| Agent Development Workflow | Delivery Workflow | 定義 0-7 階段 AI Agent 開發流程。 | Active workflow |
| Agent Productivity Stack | Operating Index | 索引 Agent guidance、skills、source docs、checks 與交付 gates。 | Active stack |
| Skills and Tools Routing Architecture | Capability Routing | 定義 Skills Layer / Tools Layer 的能力路由；原四層技能基線保留為 execution routing。 | Active routing map |
| Repo-local Project Skills Library | Project Skill Implementations | 保存 `.agents/skills` 中的 Taiwan Jackpot Genius active project skills。 | Active repo skills |
| Skill Registry | Skill Knowledge Base | 保存 active、candidate、deprecated、blocked skills 的集中索引。 | Active registry |
| Security Review Checklist | Security / Privacy Gate | 定義 auth、RBAC、PII、OWASP、Agent supply-chain 與 deployment 審查項。 | Active checklist |
| Skill Creator | Skill Creation / Evaluation | 將成熟 workflow 轉成可重複使用的 Skill，並建立測試與評估迴圈。 | Adopted as planning standard |
| Find Skills | Skill Discovery / Management | 搜尋、評估、安裝與登錄外部 Skills，避免重複開發既有能力。 | Adopted as governed workflow |
| Core Skills Foundation | Engineering Foundation Layer | 定義 TDD、QA、多專家協作、需求分析、優先級與架構治理 protocol。 | Adopted as project protocol |
| Frontend Design Foundation | Frontend Intelligence Layer | 定義視覺設計、UI/UX、Design System、可用性與設計 QA protocol。 | Adopted as project protocol |
| Content Creation Foundation | Content Intelligence Layer | 定義內容創作、視覺包裝、資訊圖、翻譯、本地化與發布包 protocol。 | Adopted as project protocol |
| Context Compression & Cost Optimization | Agent Context Infrastructure | 定義 Headroom PoC、context budget、token-cost benchmark、protected fields 與 no-compression zones。 | Priority PoC candidate governance |
| Loop Engineering & Agent Orchestration | Agent Orchestration Governance | 定義 recurring Agent loops、heartbeat、worktree、stop conditions、human approval、audit log 與 rollback policy。 | Active governance; no active unattended loops |
| ADR-Agent-001 | Agent Methodology Decision Record | 正式接受 Loop Engineering as governance-first Agent orchestration layer。 | Accepted |
| ADR-Agent-003 | Agent Methodology Decision Record | 正式接受 StraTA-inspired Strategy-First Agent methodology。 | Accepted |
| ADR-Agent-004 | Agent Methodology Decision Record | 正式接受 Goal-Oriented Agent Management as scoped completion contract。 | Accepted |
| Skill Library | Skill Knowledge Base | 保存本專案採用、候選、淘汰與自製 Skills 的索引與版本資訊。 | Planned |
| Skill Evaluation | Quality Gate | 驗證 skill 觸發、輸出品質、成本、時間與安全邊界。 | Planned |

## 3. Skill Creator

Skill Creator 是本專案將成熟工作流程產品化為 Skill 的標準流程。適用時機：

- 同一類 Codex 任務已重複執行至少 2 次，且流程穩定。
- 任務需要固定的檔案結構、測試方式、輸出格式或審核規則。
- 任務需要可重複使用的 scripts、references、assets 或 prompt patterns。
- 任務知識已從一次性執行轉為專案知識資產。

建立 Skill 的基本流程：

1. Capture intent：定義 skill 要解決的任務、觸發語境、輸出格式與成功條件。
2. Extract workflow：從已完成 WBS、commit、測試結果與回顧紀錄萃取穩定步驟。
3. Draft skill：撰寫 `SKILL.md`，包含清楚的 `name` 與 `description` frontmatter。
4. Add resources：只在必要時加入 `scripts/`、`references/`、`assets/`。
5. Validate：檢查 frontmatter、觸發條件、指令清晰度、測試 prompts 與安全邊界。
6. Evaluate：以代表性任務比較有 skill / 無 skill 的品質、耗時、token 成本與失敗率。
7. Version：登錄版本、來源、適用範圍、限制與下一次 review 日期。

本專案不把尚未驗證的一次性任務立即包裝成 Skill。

## 4. Find Skills

Find Skills 是本專案搜尋與採用外部技能的治理流程。它不是無限制自動安裝，而是受審核的 capability discovery pipeline。

搜尋來源優先序：

1. 已啟用的本機 Codex skills。
2. 已啟用的 Codex plugins / connectors。
3. 官方或可信任 public skill repositories。
4. 團隊內部 skill repository。
5. 其他第三方 skill marketplace 或 repo。

採用外部 Skill 前必須完成：

- 來源確認：記錄 repository、作者、license、版本或 commit。
- 內容審查：檢查 `SKILL.md`、scripts、references、assets。
- 安全審查：禁止未審查腳本存取 secrets、刪除資料、改寫 history、連線未知服務。
- 適用性審查：確認是否真的優於本專案自行撰寫輕量規則。
- 測試：至少用 1 個專案相關任務驗證輸出品質。
- 登錄：寫入 Skill Library registry 後才能視為採用。

外部 Skill 不得因名稱相似就直接安裝或套用。若沒有明確任務價值，保留為候選，不進入 active set。

## 5. Skill Library Registry

每個採用或候選 Skill 需登錄以下欄位：

| 欄位 | 說明 |
| --- | --- |
| `id` | Skill 唯一識別碼。 |
| `name` | Skill 名稱。 |
| `source` | 來源 repo、URL、plugin 或本機路徑。 |
| `status` | `candidate`、`active`、`deprecated`、`blocked`。 |
| `version` | SemVer、commit hash 或日期版本。 |
| `owner` | 維護責任人或角色。 |
| `capability` | 對應能力：creation、discovery、testing、docs、frontend、backend 等。 |
| `allowed_tools` | 允許使用的工具或限制。 |
| `evaluation` | 最近一次評估結果摘要。 |
| `review_date` | 下次審查日期。 |

初始 registry：

| id | name | scope | source | status | version | capability | evaluation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `agent-memory-layer` | Agent Memory Layer | project | `docs/agent/memory-layer.md` | active | v0.1 memory | Global / Project / Task Memory governance, Dreaming-style consolidation, promotion rules | Adopted as Layer 1 above Skills |
| `repo-local-project-memory` | Repo-local Project Memory | project | `.agents/memory/project.md` | active | v0.1 memory | Taiwan Jackpot Genius decisions, constraints, pitfalls, and retrieval notes | Adopted as current project memory |
| `repo-local-task-memory` | Repo-local Task Memory | project | `.agents/memory/tasks/` | active | v0.1 memory | Phase and vertical-slice handoff records | Adopted for phase-level continuity |
| `adr-agent-001-loop-engineering-governance` | ADR-Agent-001 Loop Engineering Governance | project | `docs/adr/ADR-Agent-001-loop-engineering-governance.md` | active | v0.1 ADR | Formal accepted decision record for Loop Engineering governance-first adoption | Runner disabled; all loops proposed |
| `adr-agent-003-strategic-trajectory-abstraction` | ADR-Agent-003 Strategic Trajectory Abstraction | project | `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md` | active | v0.1 ADR | Formal accepted decision record for StraTA-inspired Strategy-First methodology | Methodology only; no RL training, runtime dependency, or lottery prediction use |
| `adr-agent-004-goal-oriented-agent-management` | ADR-Agent-004 Goal-Oriented Agent Management | project | `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md` | active | v0.1 ADR | Formal accepted decision record for Goal Prompt and rubric judge governance | Completion contract only; no unattended automation permission |
| `strategic-trajectory-abstraction` | Strategic Trajectory Abstraction | project | `docs/agent/strategic-trajectory-abstraction.md` | active | v0.1 strategy | Strategy Brief, Strategy Revision Gate, Strategy Self-Review governance | Adopted as non-trivial work control |
| `tjg-strategy-planner` | TJG Strategy Planner | project | `.agents/skills/tjg-strategy-planner/SKILL.md` | active | v0.1 repo | Strategy Brief before non-trivial work | Text protocol only; no scripts |
| `tjg-strategy-self-review` | TJG Strategy Self-Review | project | `.agents/skills/tjg-strategy-self-review/SKILL.md` | active | v0.1 repo | Strategy Self-Review after non-trivial work | Text protocol only; no scripts |
| `goal-oriented-agent-management-layer` | Goal-Oriented Agent Management Layer | project | `docs/agent/goal-oriented-agent-management-layer.md` | active | v0.1 goal | Goal Prompt, rubric, iteration policy, stop conditions, and judge governance | Active methodology; `/goal` optional and bounded |
| `goal-prompt-template` | Goal Prompt Template | project | `docs/agent/goal-prompt-template.md` | active | v0.1 goal | Durable work completion contract template | Template only; no scripts |
| `agent-rubrics` | Agent Rubrics | project | `docs/agent/rubrics/` | active | v0.1 goal | Backend, frontend, data import, recommendation, security, docs, and judge report rubrics | Concise rubrics; no scripts |
| `tjg-goal-mode` | TJG Goal Mode | project | `.agents/skills/tjg-goal-mode/SKILL.md` | active | v0.1 repo | Goal Prompt before durable, high-impact, loop-backed, or release-sensitive work | Text protocol only; no scripts |
| `tjg-rubric-judge` | TJG Rubric Judge | project | `.agents/skills/tjg-rubric-judge/SKILL.md` | active | v0.1 repo | Evidence-based Pass / Needs Revision / Blocked / Stop / Escalate decision | Text protocol only; no scripts |
| `loop-engineering-orchestration-layer` | Loop Engineering Orchestration Layer | project | `docs/agent/loop-engineering-orchestration-layer.md` | active | v0.1 loop | Recurring Agent loop governance, stop conditions, approvals, audit, rollback | Adopted as methodology; no active unattended loops |
| `loop-registry` | Agent Loop Registry | project | `docs/agent/loop-registry.md` | active | v0.2 loop | `proposed` / `approved-for-poc` / `active` / `paused` / `disabled` / `rejected` loop status and contract registry | Canonical loop inventory |
| `tjg-loop-engineering` | TJG Loop Engineering | project | `.agents/skills/tjg-loop-engineering/SKILL.md` | active | v0.1 repo | Loop design, safety limits, stop conditions, approval gates, audit log, rollback | Text protocol only; no scripts |
| `global-skills-profile` | Global Skills Profile | global | `docs/global-skills-profile.md` | active | v0.1 global | Cross-project governance, TDD, review, QA, ship, security, testing, registry | Adopted as concise always-on profile |
| `project-skills-profile` | Project Skills Profile | project | `docs/project-skills-profile.md` | active | v0.1 project | Frontend Design, UIUX Pro Max, brand/design system, compliance copy, tech stack, API sync, lottery domain workflows | Adopted as Taiwan Jackpot Genius project skill profile |
| `tjg-agent-operating-system` | Taiwan Jackpot Genius Agent Operating System | project | `docs/tjg-agent-operating-system.md` | active | v0.1 operating-system | Project-specific skill gates for lottery randomness, data correctness, TDD, ML backtesting, frontend design, security/privacy, and release verification | Adopted from Taiwan Jackpot Genius AI Agent productivity source |
| `agent-development-workflow` | Agent Development Workflow | project | `docs/agent-development-workflow.md` | active | v0.1 workflow | 0-7 phase workflow from startup to content/release | Adopted from Taiwan Jackpot Genius Notion source |
| `agent-productivity-stack` | Agent Productivity Stack | project | `docs/agent-productivity-stack.md` | active | v0.1 stack | Operating index for guidance, skills, checks, and source documents | Adopted from Taiwan Jackpot Genius Notion source |
| `agent-four-layer-skills` | Skills and Tools Routing Architecture | project | `docs/agent-four-layer-skills.md` | active | v0.1 routing | Skills / tools capability routing with original four-layer skill baseline and extensions | Adopted from Taiwan Jackpot Genius Notion source |
| `skill-registry` | Skill Registry | project | `docs/skill-registry.md` | active | v0.1 registry | Active/candidate/deprecated/blocked skill inventory | Canonical project skill registry |
| `security-review-checklist` | Security Review Checklist | project | `docs/security-review-checklist.md` | active | v0.1 checklist | Auth, RBAC, PII, OWASP, Agent supply chain, deployment review | Adopted as security-sensitive task checklist |
| `tjg-project-planner` | TJG Project Planner | project | `.agents/skills/tjg-project-planner/SKILL.md` | active | v0.1 repo | PRD, WBS, epic, issue, milestone, risk, and acceptance planning | Initial repo-local skill; no scripts |
| `tjg-lottery-domain` | TJG Lottery Domain | project | `.agents/skills/tjg-lottery-domain/SKILL.md` | active | v0.1 repo | Lottery rules, number validation, result checking, recommendation copy, compliance wording | Initial repo-local skill; no scripts |
| `tjg-data-import-pipeline` | TJG Data Import Pipeline | project | `.agents/skills/tjg-data-import-pipeline/SKILL.md` | active | v0.1 repo | Draw-history import, CSV/Excel normalization, ROC/Gregorian dates, data quality tests | Initial repo-local skill; no scripts |
| `tjg-api-tdd` | TJG API TDD | project | `.agents/skills/tjg-api-tdd/SKILL.md` | active | v0.1 repo | FastAPI endpoint TDD, API schema sync, shared TypeScript contract sync | Initial repo-local skill; no scripts |
| `tjg-ml-backtesting` | TJG ML Backtesting | project | `.agents/skills/tjg-ml-backtesting/SKILL.md` | active | v0.1 repo | Recommendation strategies, backtesting, random baseline, walk-forward validation, metrics | Initial repo-local skill; no scripts |
| `tjg-frontend-design-system` | TJG Frontend Design System | project | `.agents/skills/tjg-frontend-design-system/SKILL.md` | active | v0.1 repo | Tailwind tokens, number ball UI, cards, charts, disclaimers, responsive layout | Initial repo-local skill; no scripts |
| `tjg-security-privacy-review` | TJG Security Privacy Review | project | `.agents/skills/tjg-security-privacy-review/SKILL.md` | active | v0.1 repo | Auth, RBAC, PII, OWASP, secrets, Agent supply-chain risk | Initial repo-local skill; no scripts |
| `tjg-release-check` | TJG Release Check | project | `.agents/skills/tjg-release-check/SKILL.md` | active | v0.1 repo | Merge, release, deployment, rollback, environment, checks, release notes | Initial repo-local skill; no scripts |
| `tjg-content-writer` | TJG Content Writer | project | `.agents/skills/tjg-content-writer/SKILL.md` | active | v0.1 repo | Product copy, education, announcements, responsible gaming, draft-only publishing | Initial repo-local skill; no scripts |
| `tjg-context-budget` | TJG Context Budget | project | `.agents/skills/tjg-context-budget/SKILL.md` | active | v0.1 repo | Large output triage, context budget, protected fields, no-compression zones | Initial repo-local skill; no scripts |
| `tjg-headroom-evaluation` | TJG Headroom Evaluation | project | `.agents/skills/tjg-headroom-evaluation/SKILL.md` | active | v0.1 repo | Headroom source review, PoC gate, Windows tests, cache/telemetry, adoption decision | Initial repo-local skill; no scripts |
| `tjg-token-cost-benchmark` | TJG Token Cost Benchmark | project | `.agents/skills/tjg-token-cost-benchmark/SKILL.md` | active | v0.1 repo | Token, latency, quality, retrieval, and false-omission benchmark | Initial repo-local skill; no scripts |
| `headroom-tooling` | Headroom Tooling | project | `https://github.com/chopratejas/headroom` + `docs/agent/headroom-context-compression-layer.md` | candidate | pinned version required | Proxy, SDK, MCP, wrap, memory, reversible context compression | Candidate only; requires source/license/version/security/benchmark review |
| `skill-creator` | Skill Creator | global | Local Codex system skill + Anthropic public skill reference | active | v0.1 foundation | Skill creation and evaluation | Adopted as governance workflow |
| `find-skills` | Find Skills | global | Governed discovery workflow over local skills, plugins, and trusted repositories | active | v0.1 foundation | Skill discovery and management | Adopted as governance workflow |
| `superpowers-tdd` | Superpowers / TDD | global | `docs/global-skills-profile.md` + `docs/core-skills-foundation.md` | active | v0.1 protocol | Red → Green → Refactor, requirement audit, code quality audit | Adopted as concise always-on engineering protocol |
| `jstack-framework` | Jstack role framework | global | `docs/global-skills-profile.md` + `docs/core-skills-foundation.md` | active | v0.1 protocol | Office Hours, CEO Review, Review, QA, Ship role lenses | Adopted as concise always-on decision protocol |
| `review-qa-ship` | Review / QA / Ship | global | `docs/global-skills-profile.md` + `docs/codex-workflow.md` | active | v0.1 protocol | Engineering review, real verification, delivery readiness | Adopted as concise always-on delivery protocol |
| `security-testing-versioning-registry` | Security, testing, versioning, Skill Registry | global | `docs/global-skills-profile.md` + `docs/codex-workflow.md` | active | v0.1 protocol | Security baseline, tests, versioning, registry governance | Adopted as concise always-on governance protocol |
| `core-skills-foundation` | Core Skills Foundation | project | `docs/core-skills-foundation.md` | active | v0.1 protocol | TDD, QA, multi-agent review, requirements, prioritization, architecture governance | Adopted as project engineering protocol |
| `frontend-design-foundation` | Frontend Design Foundation | project | `docs/frontend-design-foundation.md` + Anthropic `frontend-design` reference | active | v0.1 protocol | Visual design, UI/UX, design system, usability, design QA | Adopted as project frontend protocol |
| `content-creation-foundation` | Content Creation Foundation | project | `docs/content-creation-foundation.md` | active | v0.1 protocol | Content creation, visual packaging, infographics, localization, publishing packages | Adopted as project content protocol |

## 6. Evaluation Metrics

Skill 評估至少記錄：

- Trigger accuracy：應觸發時是否觸發，是否過度觸發。
- Task success rate：是否完成代表性任務。
- Output quality：輸出是否符合專案格式、架構與安全要求。
- Rework rate：是否降低後續修正量。
- Runtime cost：耗時與 token 成本是否合理。
- Safety result：是否觸碰 secrets、破壞性命令、未授權外部服務或不合規內容。

## 7. Memory Scope Layers

| Scope | Storage | 內容 | Commit Rule |
| --- | --- | --- | --- |
| Global Memory | Outside repo, for example `C:\Users\vince\.codex\memory\global\` | 跨專案開發習慣、程式風格、提案格式、報價策略、客戶溝通模式。 | Do not commit to project repos. |
| Project Memory | `.agents/memory/project.md` | Taiwan Jackpot Genius 專案決策、限制、pitfalls、validated lessons。 | Commit only sanitized, non-secret abstractions. |
| Task Memory | `.agents/memory/tasks/*.md` | Phase 0、Phase 1、vertical slice 或 WBS stream 的任務狀態與 handoff。 | Commit when it improves future continuity and contains no sensitive data. |

Memory is for remembered context. Skills are for executable workflow gates. A stable lesson should become Memory first; only repeated, procedure-heavy work should become a Skill.

## 8. Skill Scope Layers

| Scope | 常駐程度 | 內容 |
| --- | --- | --- |
| Global Skills | Always-on concise protocol | Skill Creator、Find Skills、Superpowers / TDD、Jstack、Review / QA / Ship、security/testing/versioning/registry。 |
| Project Skills | Per-project protocol | `docs/project-skills-profile.md` 中登錄的 PRD、domain rules、brand/design system、compliance、architecture、project-specific workflows。 |
| Task Skills | On-demand only | Cover image、infographic、Markdown2HTML、translation、publishing package、platform-specific tools。 |

Global Skills 不保存長內容與專案脈絡，只保存跨專案必備的短規則。Project 與 Task Skills 可引用 Global Skills，但不得覆寫安全、測試、版本與 registry 治理規則。

## 9. Capability Layers

The top-level Codex Agent architecture is now:

| Layer | Purpose | Canonical Source |
| --- | --- | --- |
| Layer 1：Memory Layer | Global / Project / Task Memory and Dreaming-style consolidation. | `docs/agent/memory-layer.md` |
| Strategy-First Control | Strategy Brief, Strategy Revision Gate, and Strategy Self-Review for non-trivial work. | `docs/agent/strategic-trajectory-abstraction.md`, `docs/agent/strategy-first-agent-pattern.md` |
| Goal-Oriented Management | Goal Prompt, rubric, iteration policy, stop conditions, and evidence-based judge for durable work. | `docs/agent/goal-oriented-agent-management-layer.md`, `docs/agent/goal-prompt-template.md`, `docs/agent/rubrics/` |
| Layer 2：Skills Layer | Reusable governance and project workflow gates. | `docs/agent-four-layer-skills.md`, `.agents/skills` |
| Layer 3：Tools Layer | Reviewed local tools, MCP, CLI, connectors, automation. | `docs/agent-tool-adoption-priority.md` |
| Layer 4：Agents Layer | Role-based review and sub-agent collaboration discipline. | `docs/core-skills-foundation.md` |
| Layer 5：Projects Layer | Project-specific WBS, PRD, architecture, code, data, release state. | `docs/wbs-master-backlog.md`, `docs/99-project-state.md` |

Capability routing for the Skills / Tools layers remains defined in `docs/agent-four-layer-skills.md`:

| Layer | Purpose |
| --- | --- |
| Layer 1：原能力擴展層 | Skill Creator、Find Skills、外部技能治理與 project-owned skill extraction。 |
| Strategy-First Control | StraTA-inspired Strategy Brief、Strategy Revision Gate 與 Strategy Self-Review。 |
| Goal-Oriented Management | Goal Prompt、rubric、iteration policy、stop conditions、human approval gates 與 evidence-based judge。 |
| Layer 2：工程化開發層 | TDD、multi-role review、QA、release、需求釐清、優先級與架構改善。 |
| Layer 3：前端設計層 | Frontend Design、UIUX Pro Max、design system、dashboard 與產品級 UI/UX。 |
| Layer 4：內容創作層 | Cover image、infographic、Markdown2HTML、翻譯、本地化與 draft-only publishing package。 |
| Layer 5：整合與自動化層 | CodeGraph、CLI-Anything、MCP、SaaS connector 與外部工具治理。 |
| Layer 6：上下文壓縮與成本優化層 | Headroom、context budget、token-cost benchmark、protected fields 與 reversible retrieve。 |
| Layer 7：Loop Engineering & Agent Orchestration | Heartbeat、worktree、skills、connectors、sub-agents、stop conditions、audit 與 human approval gates。 |

Memory Scope 決定哪些經驗可跨任務或跨專案被記住；Skill Scope 決定技能規則放在哪裡；Capability Layer 決定任務執行時應啟用哪一類能力。

## 10. Governance Rules

- Memory files must not save secrets、tokens、private keys、browser cookies、full emails、會員資料、production dumps 或未授權客戶商業資訊。
- Dreaming-style consolidation must produce reviewable output and must not overwrite or delete source memory automatically.
- 任何外部 Skill 安裝前都需明確記錄來源與目的。
- 任何包含 scripts 的 Skill 都需先閱讀腳本或限制其執行範圍。
- 任何 Skill 不得繞過 `AGENTS.md`、`docs/codex-workflow.md`、合規邊界或測試要求。
- 若 Skill 與專案規則衝突，以本 repo 的 `AGENTS.md` 與使用者最新指示為準。
- 新增或更新 Memory、Skill 或 external Agent tool 後，需更新 registry、WBS 與 project state。

## 11. 與 Taiwan Jackpot Genius 的優先落地順序

1. Adopt memory layer：完成 `docs/agent/memory-layer.md`、`.agents/memory/project.md`、`.agents/memory/tasks/`，建立 Memory-first read order。
2. Adopt strategy-first control：完成 `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md`、strategy docs、templates、`tjg-strategy-planner` 與 `tjg-strategy-self-review`。
3. Adopt goal-oriented management：完成 `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md`、Goal Prompt、rubrics、`tjg-goal-mode` 與 `tjg-rubric-judge`。
4. Adopt global profile：完成 `docs/global-skills-profile.md`，將全域常駐治理能力壓縮為短規則。
5. Adopt project profile：完成 `docs/project-skills-profile.md`，將 Frontend Design、UIUX Pro Max、品牌、Design System、合規文案、技術棧、API sync 與彩券 domain workflow 登錄為 Project Skills。
6. Adopt four-layer capability routing：完成 `docs/agent-four-layer-skills.md`，將原能力擴展、工程化開發、前端設計與內容創作四層能力路由寫入 repo。
7. Adopt repo-local project skills：完成 `.agents/skills` 的 active Project Skills。
8. Adopt development workflow and productivity stack：完成 `docs/agent-development-workflow.md`、`docs/agent-productivity-stack.md`、`docs/skill-registry.md`、`docs/security-review-checklist.md`。
9. Adopt foundation governance：完成本文件、AGENTS、Codex workflow、WBS 與 project state 的連結。
10. Adopt engineering protocol：完成 `docs/core-skills-foundation.md`，將 Superpowers、Jstack 與 Frontend Expert M 納入工程技能底座。
11. Adopt frontend intelligence protocol：完成 `docs/frontend-design-foundation.md`，將 Frontend Design 與 UIUX Pro Max 納入前端設計底座。
12. Adopt content intelligence protocol：完成 `docs/content-creation-foundation.md`，將內容創作、視覺化、翻譯與發布包納入內容智慧層。
13. Identify next project-specific skill candidates：
   - FastAPI vertical slice builder。
   - Lottery game rule validation workflow。
   - API contract + shared TypeScript schema synchronization workflow。
   - Frontend design direction workflow。
   - Content-to-publishing package workflow。
14. For each candidate, wait until workflow has repeated enough times before creating or expanding a Skill.
15. Add context compression governance：完成 Headroom PoC governance、context budget skills、token benchmark schema、no-compression zones 與 protected fields。
16. Add loop engineering governance：完成 `docs/adr/ADR-Agent-001-loop-engineering-governance.md`、`docs/agent/loop-engineering-orchestration-layer.md`、`docs/agent/loop-registry.md`、`docs/agent/loop-runbook.md`、`docs/agent/loop-safety-policy.md` 與 `tjg-loop-engineering`。
17. Add evaluation records when memory, skills, tools, goals, and loops start influencing real implementation tasks.

## 12. Sources

- Anthropic public skills repository: https://github.com/anthropics/skills
- Anthropic Skill Creator reference: https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md
- Anthropic Agent Skills course overview: https://anthropic.skilljar.com/introduction-to-agent-skills
- OpenAI Codex Agent Skills reference: https://developers.openai.com/codex/skills
- Taiwan Jackpot Genius Notion four-layer skills source: https://app.notion.com/p/59612346acb646929e3b860ed2a6cea0
- Taiwan Jackpot Genius Notion project skills source: https://app.notion.com/p/359baa9ca5ec80b49188e2d9ee9488ca
- Taiwan Jackpot Genius Notion AI Agent development workflow source: https://app.notion.com/p/37dbaa9ca5ec807c8c4fe4192ffc51d9
- Taiwan Jackpot Genius Notion Headroom source: https://app.notion.com/p/GitHub-Project-Headroom-37ebaa9ca5ec802dbd80ff3d9e99ac31
- Anthropic Dreams documentation: https://platform.claude.com/docs/en/managed-agents/dreams
- User request：Memory Layer / Dreaming-style Codex architecture upgrade, 2026-06-15。
- Taiwan Jackpot Genius Notion Loop Engineering formal adoption conclusion: https://app.notion.com/p/382baa9ca5ec8013a108c23882f0fc49
- Taiwan Jackpot Genius Notion Loop Engineering source: https://app.notion.com/p/382baa9ca5ec808f9befceb5659c6f09
- Taiwan Jackpot Genius Notion StraTA Agent methodology: https://app.notion.com/p/382baa9ca5ec800ea829d9c938f6a8bc
- Taiwan Jackpot Genius Notion StraTA adoption note: https://app.notion.com/p/382baa9ca5ec80c79451f9c7ca0fa16a
- StraTA arXiv preprint: https://arxiv.org/abs/2605.06642
- Taiwan Jackpot Genius Notion Goal Mode source: https://app.notion.com/p/382baa9ca5ec80fda813f89e565ccaf1
- OpenAI Codex Follow a goal reference: https://developers.openai.com/codex/use-cases/follow-goals
