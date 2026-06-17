# Taiwan Jackpot Genius AI Agent Skills and Tools Routing Architecture

版本：v0.1
狀態：Active
最後更新：2026-06-17

## 1. 目的

本文件將 Notion 規格「Taiwan Jackpot Genius：AI Agent 四層技能配置」落地為 repo 內的 Codex AI Agent capability routing 文件。

四層技能配置回答的是：「當前任務應啟用哪一類能力」。它不取代 `docs/global-skills-profile.md` 與 `docs/project-skills-profile.md` 的 scope 分層；Global / Project / Task Skills 仍負責決定技能規則應放在哪個常駐範圍。

2026-06-15 起，Codex Agent 的最高層架構升級為 Memory-first：

| Layer | Purpose | Canonical Source |
| --- | --- | --- |
| Layer 1：Memory Layer | Global / Project / Task Memory, Dreaming-style consolidation, reusable lessons. | `docs/agent/memory-layer.md`, `.agents/memory/` |
| Layer 2：Skills Layer | Reusable workflow gates and governance protocols. | This file, `.agents/skills`, `docs/skill-registry.md` |
| Layer 3：Tools Layer | Reviewed tools, MCP, CLI, connectors, automation. | `docs/agent-tool-adoption-priority.md` |
| Layer 4：Agents Layer | Multi-role review, QA, ship, sub-agent discipline. | `docs/core-skills-foundation.md` |
| Layer 5：Projects Layer | Project WBS, PRD, architecture, code, data, release state. | `docs/wbs-master-backlog.md`, `docs/99-project-state.md` |

因此，本文件現在主要治理 Layer 2 Skills Layer 與 Layer 3 Tools Layer 的 capability routing；Memory retrieval must happen before skill selection。

2026-06-14 起，本文件保留原四層作為核心基線，並新增 extension layers 來承接外部工具治理、context compression 與 Loop Engineering：

- Strategy-First Control：Memory 與 Skills 之間的 non-trivial task strategy gate。
- Goal-Oriented Management：Strategy 與執行之間的 durable objective、rubric、iteration policy 與 stop condition gate。
- Layer 5：Integration & Automation。
- Layer 6：Context Compression & Cost Optimization。
- Layer 7：Loop Engineering & Agent Orchestration。

## 2. 與既有 Skill Scope 的關係

| Capability Layer | 主要問題 | 對應 Scope |
| --- | --- | --- |
| Layer 1：原能力擴展層 | Codex 如何建立、尋找、審查與登錄 Skills？ | Global + Project registry |
| Strategy-First Control | Codex 如何在 non-trivial work 前定義 strategy、scope、validation 與 stop conditions？ | Project Skills |
| Goal-Oriented Management | Codex 如何把 durable work 轉成 outcome、rubric、iteration policy、stop conditions 與 evidence-based judge？ | Project Skills |
| Layer 2：工程化開發層 | Codex 如何依需求釐清、TDD、review、QA、release 工作？ | Global concise protocol + Project engineering protocol |
| Layer 3：前端設計層 | Codex 如何產出符合產品定位的 UI/UX？ | Project Skills |
| Layer 4：內容創作層 | Codex 如何產出文件、圖解、翻譯與發布草稿？ | Project Skills + Task Skills |
| Layer 5：整合與自動化層 | Codex 如何審查、操作或串接外部工具、MCP、CLI、SaaS？ | Project governance + Task Skills |
| Layer 6：上下文壓縮與成本優化層 | Codex 如何管理大型上下文、logs、tool outputs、token 成本與可逆壓縮？ | Project Skills + candidate tooling |
| Layer 7：Loop Engineering & Agent Orchestration | Codex 如何把 recurring work 變成可驗證、可停止、可審計、可人工接管的 loop？ | Project governance + Task Skills |

使用順序：

1. 先讀 `AGENTS.md`、`.agents/memory/project.md` 與相關 task memory。
2. 再用本文件判斷任務屬於哪個 capability layer。
3. 再用 Global / Project / Task scope 判斷應載入多少上下文。
4. 最後依 `AGENTS.md` 與 `docs/codex-workflow.md` 執行測試、審查與交付。

## 3. Layer 1：原能力擴展層

目標：讓 Codex 具備建立技能、選擇技能、遵守專案規範與治理外部能力的能力。

### Skill Creator

用途：

- 將成熟工作流轉成 project-owned Skill，例如 `.agents/skills/<skill-name>/SKILL.md`。
- 建立 Taiwan Jackpot Genius 專屬技能。
- 測試技能是否能正確觸發、產出穩定結果，並符合禁止事項。

適用任務：

- 建立資料匯入技能。
- 建立彩券領域規則技能。
- 建立推薦模型回測技能。
- 建立資安審查技能。

專案策略：

- Skill Creator 可作為 Global Skill 常駐精簡 protocol。
- 產出的 Taiwan Jackpot Genius 專屬技能應放進專案 repo，並由 Skill Registry 管理。
- 每個技能都要有觸發條件、禁止事項、驗收標準、版本與 review date。

### Find Skills / 外部技能檢索

用途：

- 搜尋前端設計、測試、文件、部署、資料分析、內容製作等外部技能。
- 避免重複開發已存在且可信的 capability。

專案策略：

- 外部技能只能先列為候選來源。
- 不允許未審核技能直接執行 scripts。
- 第三方技能必須記錄來源、commit hash 或版本、license、是否包含可執行腳本，以及是否會讀取或修改敏感檔案。
- 可執行技能需視為 supply-chain 與 permission risk，納入 prompt injection、insecure output handling、insecure plugin design、excessive agency 等風險檢查。

## 4. Layer 2：工程化開發層

目標：讓 Codex 不只會寫 code，而是按照需求釐清、設計、TDD、review、QA、release 的工程流程工作。

### StraTA-inspired Strategy-First Workflow

用途：

- 在 non-trivial work 前建立 Strategy Brief。
- 將 mission、non-goals、allowed scope、forbidden scope、validation plan、stop conditions 與 strategy revision gate 明確化。
- 在完成後使用 Strategy Self-Review 檢查偏差、風險與驗證證據。

適用 Taiwan Jackpot Genius 任務：

- WBS / PRD / governance 更新。
- API、資料匯入、推薦、ML/backtesting、security、release、frontend workflow。
- Agent tool / external skill / loop PoC 評估。

禁止事項：

- 不把 StraTA 當成彩券預測方法。
- 不導入 full RL training、runtime dependency 或 unattended strategy optimizer。

### Goal-Oriented Agent Management

用途：

- 在 long-running、high-impact、worktree-backed、loop-backed、automation-adjacent、security-sensitive、release-sensitive 或 governance-changing work 前建立 Goal Prompt。
- 定義 outcome、non-goals、scope、forbidden scope、verification、rubric、iteration policy、stop conditions 與 human approval gates。
- 使用 Rubric Judge 以 evidence 判斷 `Pass`、`Needs Revision`、`Blocked`、`Stop` 或 `Escalate`。

適用 Taiwan Jackpot Genius 任務：

- 長任務或多輪 Codex work。
- Loop PoC、worktree task、release handoff、Agent governance 更新。
- API、frontend、data import、recommendation、ML/backtesting、security/privacy 的高影響任務。

禁止事項：

- 不把 Codex `/goal` 當成 unattended automation 授權。
- 不允許 Goal Mode 繞過 Security Review、Loop Engineering、Release Check、Skill Registry 或 human approval gates。
- 不用 Goal Mode 執行 auto-merge、auto-deploy、production DB write、member-data export、external notification、public publishing 或 compliance policy edits。

### Superpowers-style TDD Workflow

用途：

- 對可測功能預設 Red → Green → Refactor。
- 先寫失敗測試，再寫最小實作，最後在測試保護下重構。

適用 Taiwan Jackpot Genius 任務：

- 彩券號碼合法性驗證。
- 獎項判斷規則。
- 歷史資料匯入 parser。
- 推薦策略。
- API endpoint。
- 對獎服務。

### GStack / Jstack-style Multi-role Review

用途：

- 在高風險任務前用多角色視角審查假設、設計與交付風險。
- 將單一 Agent 的思考轉成虛擬工程團隊的檢查清單。

建議角色：

- Product CEO：檢查產品假設與優先順序。
- Engineering Manager：檢查架構、資料流與邊界條件。
- QA Engineer：檢查實際操作流程與測試覆蓋。
- Release Manager：檢查 CI、部署、rollback 與交付狀態。
- Security Reviewer：檢查權限、個資、濫用與供應鏈風險。

適用任務：

- MVP scope review。
- 推薦模型設計 review。
- 資料庫 schema review。
- API 設計 review。
- 上線前 release review。

### Frontend Expert M Project-owned Skills

以下先列為候選 project-owned Skills，不直接依賴外部命令：

| Candidate Skill | Purpose |
| --- | --- |
| `tjg-requirement-clarifier` | 遇到登入、會員、權限、資料保存、刪除帳號等需求時，先釐清 OAuth、session、RBAC、個資與合規邊界。 |
| `tjg-task-prioritizer` | 將任務按 Critical / High / Medium / Low 與阻塞程度排序。 |
| `tjg-architecture-improver` | 對 monorepo、資料庫、API、ML pipeline 與模組邊界做架構健康度檢查。 |

## 5. Layer 3：前端設計層

目標：避免 Taiwan Jackpot Genius 變成常見 AI 網站感，例如滿版漸層、圓角卡片堆疊、過度霓虹色、缺乏產品信任感。

### Frontend Design Skill

用途：

- 建立有辨識度的產品視覺。
- 避免模板化 UI。
- 對字體、色彩、留白、排版、資訊密度與互動狀態做有意識的設計選擇。

Taiwan Jackpot Genius 適用方向：

- 不走賭場風。
- 不走誇大財富風。
- 採理性、數據、可信任、科技感的視覺。
- 可使用石墨、中性冷白、克制藍色、低飽和金色點綴，但不得形成單一深藍或金色財富感主題。
- 數字球可作為視覺記憶點，但不得過度娛樂化或暗示中獎保證。

### UIUX Pro Max Project Skill

建議專案技能候選：

```text
tjg-uiux-product-design-system
```

用途：

- 建立 design system。
- 建立 dashboard layout。
- 建立 chart interaction rules。
- 建立手機版推薦流程。
- 建立安全、責任投注與免責聲明的 UX placement。

必須覆蓋：

- 首頁。
- 遊戲詳情頁。
- 歷史查詢頁。
- 趨勢分析頁。
- AI 推薦頁。
- 會員推薦紀錄頁。
- 回測中心。
- 管理後台。

## 6. Layer 4：內容創作層

目標：把 Taiwan Jackpot Genius 的文件、教學、圖文、行銷內容與產品頁面文案標準化。

### Cover Image / Infographic Skills

用途：

- 產出開發筆記封面。
- 產出技術文章圖解。
- 產出機率、回測、資料流程圖。
- 產出「如何理解推薦結果」的教學圖。

建議專案技能候選：

```text
tjg-technical-infographic
```

### Markdown2HTML Skill

用途：

- 將技術文件轉成部落格格式。
- 將 release note 轉成公告頁。
- 將 responsible gaming 內容轉成可讀性高的文章。

建議輸出格式：

- Markdown。
- HTML。
- OpenGraph 摘要。
- 社群貼文短文案。

### 出版級翻譯 Skill

用途：

- 將技術文件中英互譯。
- 將 API 文件、README、產品介紹翻成英文。
- 將隱私權政策或服務條款草稿整理成正式語氣。

讀者設定：

- 一般使用者。
- 軟體工程師。
- 產品經理。
- 資安審查者。

### 一鍵發布 Skill

MVP 階段不直接啟用外部發布。

原因：

- 發布到外部平台涉及帳號權限。
- 容易誤發未審核內容。
- 內容涉及彩券與 AI 推薦，必須先經人工審核。

MVP 策略：

```text
draft-only mode
```

Agent 只產出草稿、素材、摘要與發布包，不直接對外發布。外部發布必須有使用者明確授權、可用 connector/API、合規 review 與人工 approval。

## 7. Layer 5：Integration & Automation Extension

目標：讓 Codex 對外部工具保持可治理，而不是直接自動安裝或操作。

目前對應：

- CodeGraph：repo intelligence priority trial。
- CLI-Anything：agent-operable tool layer candidate。
- OpenHuman：personal assess only。
- Future MCP / SaaS connectors：需走 security review 與 priority matrix。

Canonical docs:

- `docs/agent-tool-adoption-priority.md`
- `docs/codegraph-codex-workflow.md`
- `docs/agent-operable-tool-layer.md`
- `docs/security-review-checklist.md`

## 8. Layer 6：Context Compression & Cost Optimization Extension

目標：讓 Codex 能在長時間任務與大型輸出中控制 context growth、token 成本與資訊遺漏風險。

目前對應：

- `tjg-context-budget`：判斷大型內容應保留、摘要、切分、壓縮或回查原文。
- `tjg-headroom-evaluation`：治理 Headroom source review、PoC gate、Windows reliability、cache/telemetry 與 adoption decision。
- `tjg-token-cost-benchmark`：量測 token、latency、quality、retrieval、protected-field preservation 與 false omission。

Canonical docs:

- `docs/agent/headroom-context-compression-layer.md`
- `docs/engineering/token-cost-benchmark.md`

Default decision:

- Headroom is A-level priority PoC candidate.
- It is not installed, not active, and not a default dependency.
- Legal, privacy, responsible-gaming, security, raw lottery data, secrets, member data, and production data are no-compression zones.

## 9. Layer 7：Loop Engineering & Agent Orchestration Extension

目標：讓 recurring Agent work 具備 trigger、scope、verification、stop conditions、human approval、audit log 與 rollback，而不是讓 Agent 無限制自動循環。

正式採納決策：

- `docs/adr/ADR-Agent-001-loop-engineering-governance.md`
- Status: Accepted
- Current state: governance adopted, registry proposed, runner disabled, unattended loops not enabled.

Loop Engineering 橫跨 Skills、Tools 與 Agents：

- Skills：`tjg-loop-engineering` 設計與審查 loop contract。
- Tools：heartbeat、worktree、GitHub、CI、Notion、MCP 或 CLI 都必須受 registry 限制。
- Agents：Builder、Reviewer、QA、Security、Ship 角色不可由同一輪 loop 自我宣布通過。

Canonical docs:

- `docs/agent/loop-engineering-orchestration-layer.md`
- `docs/agent/loop-registry.md`
- `docs/agent/loop-runbook.md`
- `docs/agent/loop-safety-policy.md`

Default decision:

- All loops start as `proposed`.
- No active unattended loops currently exist.
- Production deployment, production DB writes, member data export, public publishing, and external notifications are forbidden by default.

## 10. Repo-local Project Skill Registry

| id | Layer | Scope | Status | Source |
| --- | --- | --- | --- | --- |
| `tjg-project-planner` | Layer 1 / 2 | project | active | `.agents/skills/tjg-project-planner/SKILL.md` |
| `tjg-strategy-planner` | Layer 1 / 2 | project | active | `.agents/skills/tjg-strategy-planner/SKILL.md` |
| `tjg-strategy-self-review` | Layer 1 / 2 | project | active | `.agents/skills/tjg-strategy-self-review/SKILL.md` |
| `tjg-goal-mode` | Layer 1 / 2 / 7 | project | active | `.agents/skills/tjg-goal-mode/SKILL.md` |
| `tjg-rubric-judge` | Layer 1 / 2 / 7 | project | active | `.agents/skills/tjg-rubric-judge/SKILL.md` |
| `tjg-lottery-domain` | Layer 1 / 2 | project | active | `.agents/skills/tjg-lottery-domain/SKILL.md` |
| `tjg-data-import-pipeline` | Layer 1 / 2 | project | active | `.agents/skills/tjg-data-import-pipeline/SKILL.md` |
| `tjg-api-tdd` | Layer 2 | project | active | `.agents/skills/tjg-api-tdd/SKILL.md` |
| `tjg-ml-backtesting` | Layer 2 | project | active | `.agents/skills/tjg-ml-backtesting/SKILL.md` |
| `tjg-frontend-design-system` | Layer 3 | project | active | `.agents/skills/tjg-frontend-design-system/SKILL.md` |
| `tjg-security-privacy-review` | Layer 1 / 2 | project | active | `.agents/skills/tjg-security-privacy-review/SKILL.md` |
| `tjg-release-check` | Layer 2 | project | active | `.agents/skills/tjg-release-check/SKILL.md` |
| `tjg-content-writer` | Layer 4 | project/task | active | `.agents/skills/tjg-content-writer/SKILL.md` |
| `tjg-context-budget` | Layer 2 / 6 | project | active | `.agents/skills/tjg-context-budget/SKILL.md` |
| `tjg-headroom-evaluation` | Layer 1 / 6 | project | active | `.agents/skills/tjg-headroom-evaluation/SKILL.md` |
| `tjg-token-cost-benchmark` | Layer 6 | project | active | `.agents/skills/tjg-token-cost-benchmark/SKILL.md` |
| `tjg-loop-engineering` | Layer 7 | project | active | `.agents/skills/tjg-loop-engineering/SKILL.md` |

Earlier candidate names are consolidated into the active repo-local skills above. Future expansions must still follow `docs/agent-foundation-layer.md` Skill Creator, evaluation, and registry rules.

## 11. Governance Rules

- Four-layer architecture 是 routing map，不是常駐長上下文。
- Layer 1 與 Layer 2 的精簡治理能力可保留在 Global Skills。
- Layer 3 與大多數 Layer 4 能力保留在 Project / Task Skills。
- 任何外部技能、腳本或發布 connector 都需先做安全與來源審查。
- 任何技能不得覆寫 `AGENTS.md`、`docs/codex-workflow.md`、合規邊界或 required checks。

## 12. Source

- Notion source：Taiwan Jackpot Genius：AI Agent 四層技能配置，`https://app.notion.com/p/59612346acb646929e3b860ed2a6cea0`
- Notion source：建議建立的專案專屬 Skills，`https://app.notion.com/p/359baa9ca5ec80b49188e2d9ee9488ca`
- Notion source：GitHub 上的 Project Headroom，`https://app.notion.com/p/GitHub-Project-Headroom-37ebaa9ca5ec802dbd80ff3d9e99ac31`
- Notion source：Loop Engineering formal adoption conclusion，`https://app.notion.com/p/382baa9ca5ec8013a108c23882f0fc49`
- Notion source：Loop Engineering Agent methodology，`https://app.notion.com/p/382baa9ca5ec808f9befceb5659c6f09`
- Notion source：AI Agent 自動化與「目標模式」實務指南，`https://app.notion.com/p/382baa9ca5ec80fda813f89e565ccaf1`
- OpenAI Codex reference：Follow a goal，`https://developers.openai.com/codex/use-cases/follow-goals`
- Notion source：StraTA Agent methodology，`https://app.notion.com/p/382baa9ca5ec800ea829d9c938f6a8bc`
- Notion source：StraTA Taiwan Jackpot Genius adoption note，`https://app.notion.com/p/382baa9ca5ec80c79451f9c7ca0fa16a`
- Reference：StraTA arXiv preprint，`https://arxiv.org/abs/2605.06642`
- OpenAI Codex Agent Skills reference：`https://developers.openai.com/codex/skills`
- Fetched through Notion connector on 2026-06-14 Asia/Taipei.
