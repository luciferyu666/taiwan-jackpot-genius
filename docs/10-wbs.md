# Taiwan Jackpot Genius WBS

> Numbering policy: `docs/wbs-master-backlog.md` is the canonical Master WBS source, and `docs/wbs-numbering-policy.md` defines the numbering rules. This file is an execution log. Early Backend API entries under `WBS-02.x` are legacy execution IDs only; new backend vertical slices must use Master `WBS-04.x`, API contract work must use `WBS-05.x`, and DB/persistence work must use `WBS-02.x`.

## WBS-00: 專案初始化與工程工作區建置

### WBS-00.01 建立本地專案工作區

Status: Done

已完成項目：

- 建立本地專案工作區：`F:\Codex Projects\taiwan-jackpot-genius`
- 初始化 Git repository。
- 設定 `.gitignore`。
- 建立基本目錄結構：
  - `apps/web`
  - `apps/api`
  - `packages/shared`
  - `packages/config`
  - `ml`
  - `data`
  - `infra`
  - `docs`
  - `scripts`
  - `tests`

備註：

- `docs/source/plan-v1.0.pdf` 保存原始開發計畫 PDF。
- Initial commit 已建立：`ca6f2cd chore: initialize project workspace`。
- 尚未安裝前端或 ML 依賴；後端依賴已在 `apps/api/pyproject.toml` 定義。

### WBS-00.02 建立 AI Codex 開發協作規範

Status: Done

已完成項目：

- 建立並補強 `AGENTS.md`。
- 建立 `docs/codex-workflow.md`。
- 定義 Codex 任務模板：
  - feature task
  - bugfix task
  - refactor task
  - security review task
  - test generation task
- 設定 Codex 可使用的本機指令清單。
- 建立每次 Codex 變更後必須執行的檢查流程：
  - lint
  - type check
  - unit test
  - migration check
  - security scan
- 建立 `scripts/codex-check.ps1` 作為本機檢查入口。

驗證指令：

```powershell
.\scripts\codex-check.ps1
```

### WBS-00.03 設定開發環境

Status: Done

已完成項目：

- 建立 Node.js 版本規範：
  - `.nvmrc`
  - `.node-version`
- 建立 Python 版本規範：
  - `.python-version`
- 更新 `.env.example`。
- 建立 Docker Compose 開發環境：`compose.yaml`。
- 建立本機 PostgreSQL service：
  - container：`tjg-postgres`
  - host port：`15432`
  - container port：`5432`
  - database：`taiwan_jackpot_genius`
- 建立本機 Redis service：
  - container：`tjg-redis`
  - host port：`16379`
  - container port：`6379`
- 建立啟動腳本：
  - `scripts/dev-infra.ps1`
  - `scripts/stop-infra.ps1`
  - `scripts/dev-api.ps1`
  - `scripts/dev-web.ps1`
- 設定專案專用本機 ports，避免和既有服務衝突：
  - Web：`13000`
  - API：`18080`
  - PostgreSQL：`15432`
  - Redis：`16379`
- 更新 `README.md` 專案啟動說明。

版本：

- Node.js：`22.22.3`
- npm：`10.9.8`
- Python：`3.12.10`

驗證指令：

```powershell
docker compose -f compose.yaml config
.\scripts\dev-infra.ps1
.\scripts\codex-check.ps1
```

目前結果：

```text
Docker Compose config: passed
PostgreSQL: healthy, pg_isready accepting connections
Redis: healthy, redis-cli ping returned PONG
API startup script: /health returned ok
Codex check: lint, type check, unit test, migration check, security scan passed
```

### WBS-00.04 建立 Monorepo 或多服務架構

Status: Done

決策：

- 採用 monorepo。
- 暫不拆分 frontend/backend repositories。

已完成項目：

- 建立 root npm workspaces：`package.json`。
- 建立 npm dependency lock：`package-lock.json`。
- 建立共用 TypeScript config：`packages/config/tsconfig.base.json`。
- 建立共用 TypeScript package：`packages/shared`。
- 建立共用 TypeScript types：
  - `packages/shared/src/lottery-games.ts`
  - `packages/shared/src/index.ts`
- 建立共用 API response schema：
  - `packages/shared/src/api-schemas.ts`
- 建立共用遊戲設定檔：
  - `packages/shared/config/lottery-games.json`
- FastAPI 遊戲規則改由共用 JSON 設定載入。
- 建立 monorepo 架構文件：
  - `docs/monorepo-architecture.md`

驗證指令：

```powershell
npm run typecheck
.\scripts\codex-check.ps1
```

目前結果：

```text
npm run typecheck: passed
Codex check: lint, Python type check, TypeScript type check, unit test, migration check, security scan passed
API smoke test: /health returned ok, /api/games returned 3 shared-config-backed games
```

### WBS-00.05 建立基礎 CI 流程

Status: Done

已完成項目：

- 建立 GitHub Actions workflow：
  - `.github/workflows/ci.yml`
- 加入 frontend lint：
  - `npm run lint:frontend`
  - `apps/web` 尚未 scaffold 時明確 skip。
- 加入 backend lint：
  - `python -m ruff check`
- 加入 Python tests：
  - `python -m pytest apps/api`
- 加入 TypeScript type check：
  - `npm run typecheck`
- 加入 migration dry-run：
  - `scripts/migration-dry-run.ps1`
- 加入 dependency vulnerability scan：
  - `npm audit --audit-level=high`
  - `pip-audit apps/api`
- 加入 backend static security scan：
  - `python -m bandit -q -r apps/api/src`
- 將 Python baseline 提升到 `3.12.10`，讓安全修補版依賴可解析。
- 建立 dependency scan 例外文件：
  - `docs/security/dependency-scan-exceptions.md`

驗證指令：

```powershell
npm ci
.\scripts\migration-dry-run.ps1
.\scripts\dependency-scan.ps1 -SkipInstall
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
frontend lint: skipped because apps/web is not scaffolded yet
backend lint: passed
Python tests: 16 passed
TypeScript type check: passed
migration dry-run: passed for current stage
dependency vulnerability scan: no known vulnerabilities found, 1 documented upstream exception ignored
```

### WBS-00.06 建立 Codex AI Agent Foundation Layer

Status: Done

已完成項目：

- 建立 Agent Foundation Layer 架構文件：
  - `docs/agent-foundation-layer.md`
- 將 Skill Creator 設為底層能力模組：
  - Skill creation
  - Skill optimization
  - Skill testing
  - Skill evaluation
  - Skill library evolution
- 將 Find Skills 設為底層能力模組：
  - Skill discovery
  - External skill review
  - Skill installation governance
  - Skill management
  - Skill registry
- 定義 Skill Library registry 欄位。
- 定義外部 Skill 採用前審查規則：
  - source
  - license
  - version
  - safety review
  - evaluation
  - review date
- 更新 `AGENTS.md` 與 `docs/codex-workflow.md`，將 Foundation Layer 納入 Codex 開發規則。

驗證方式：

```text
Foundation Layer 已建立為專案治理文件；後續新增、搜尋、安裝、評估 Skills 時需遵守此流程。
```

### WBS-00.07 建立 Codex AI Agent Core Skills Foundation

Status: Done

已完成項目：

- 建立核心工程技能體系文件：
  - `docs/core-skills-foundation.md`
- 配置 Superpowers 技能組為工程品質底座：
  - TDD Red → Green → Refactor
  - Requirement Audit
  - Code Quality Audit
- 配置 Jstack 多專家協作決策體系：
  - Office Hours
  - CEO Review
  - Review
  - QA
  - Ship
- 配置 Frontend Expert M 技能組：
  - Game
  - Sort
  - Improve
- 定義啟用矩陣：
  - Backend API feature
  - Frontend feature
  - Product planning
  - Refactor
  - Release / deployment
  - Skill creation
- 定義後續可抽取為正式 Skill 的候選：
  - `fastapi-vertical-slice`
  - `api-contract-sync`
  - `lottery-domain-validation`
  - `frontend-product-flow`
- 更新 `docs/agent-foundation-layer.md`、`AGENTS.md`、`docs/codex-workflow.md`、`README.md` 與 `docs/99-project-state.md`。

驗證方式：

```text
Core Skills Foundation 已建立為專案工程操作協議；後續新功能、重構、測試與交付需依此選擇 TDD、審計、多專家 review、需求釐清、優先級與架構治理 gate。
```

### WBS-00.08 建立 Codex AI Agent Frontend Design Foundation

Status: Done

已完成項目：

- 建立前端設計與使用者體驗核心能力文件：
  - `docs/frontend-design-foundation.md`
- 將 Anthropic Frontend Design Skill 納入外部官方 reference：
  - distinctive visual direction
  - typography hierarchy
  - layout rhythm
  - anti-template design critique
  - self-critique and visual verification
- 建立 UIUX Pro Max 專案 protocol：
  - design director review
  - industry rules engine
  - design system governance
  - UX anti-pattern detection
  - design QA gates
- 定義 Taiwan Jackpot Genius 前端設計方向：
  - 可信資料產品
  - 理性分析
  - 避免賭博刺激感
  - 避免保證中獎或投資報酬暗示
- 更新 `docs/agent-foundation-layer.md` 與 `docs/core-skills-foundation.md`，將 Frontend Intelligence Layer 納入能力 registry。
- 更新 `AGENTS.md`、`docs/codex-workflow.md`、`README.md` 與 `docs/99-project-state.md`。

驗證方式：

```text
Frontend Design Foundation 已建立為專案前端設計操作協議；後續 UI、design system、UX flow 與前端交付需依此執行設計方向、UIUX review、anti-pattern check、responsive/accessibility verification。
```

### WBS-00.09 建立 Codex AI Agent Content Creation Foundation

Status: Done

已完成項目：

- 建立內容創作與多平台發布核心能力文件：
  - `docs/content-creation-foundation.md`
- 配置 Content Intelligence Layer：
  - Cover Image Skill
  - Information Graphic Skill
  - Xiao Image Skill
  - Markdown2HTML
  - 出版級翻譯系統
  - 一鍵發布系統
- 建立 Cover Image 五維控制系統：
  - composition
  - color tone
  - rendering
  - typography
  - emotion
- 建立資訊可視化 diagram selection protocol：
  - fishbone
  - funnel
  - pyramid
  - flow
  - comparison matrix
  - timeline
  - decision tree
- 建立 content-to-publishing pipeline：
  - brief
  - draft
  - review
  - visualize
  - adapt
  - localize
  - package
  - approve
  - publish
  - retrospective
- 定義發布前 gate：
  - content review
  - brand review
  - legal / compliance review
  - platform fit
  - human approval
- 更新 `docs/agent-foundation-layer.md`、`AGENTS.md`、`docs/codex-workflow.md`、`README.md` 與 `docs/99-project-state.md`。

驗證方式：

```text
Content Creation Foundation 已建立為專案內容生產與發布操作協議；後續內容、視覺包裝、資訊圖、翻譯、本地化與多平台發布包工作需依此執行 brief、review、copyright/source、platform fit 與 human approval gates。
```

### WBS-00.10 建立 Codex AI Agent Global Skills Profile

Status: Done

已完成項目：

- 建立全域常駐技能配置文件：
  - `docs/global-skills-profile.md`
- 將以下能力列為 Global Skills：
  - `Skill Creator`
  - `Find Skills`
  - `Superpowers / TDD`
  - `Jstack` 角色框架
  - `Review / QA / Ship` 工程交付流程
  - 基礎安全審查、測試要求、版本管理、Skill Registry 規則
- 定義 Global Skills 原則：
  - 精簡常駐
  - 跨專案繼承
  - 治理導向
  - 不攜帶專案/品牌/domain/task 重內容
- 定義 Global / Project / Task Skills 分層。
- 更新 `docs/agent-foundation-layer.md` 的 Skill Library registry，加入 `scope` 欄位並標記 global skills。
- 更新 `AGENTS.md`、`docs/codex-workflow.md`、`README.md` 與 `docs/99-project-state.md`。

驗證方式：

```text
Global Skills Profile 已建立為全域常駐精簡協議；所有新專案可繼承治理能力，專案與任務型重內容仍保留為 Project / Task Skills。
```

### WBS-00.11 建立 Codex AI Agent Project Skills Profile

Status: Done

已完成項目：

- 建立專案級技能配置文件：
  - `docs/project-skills-profile.md`
- 將以下能力列為 Taiwan Jackpot Genius Project Skills：
  - `Frontend Design`
  - `UIUX Pro Max`
  - 產品品牌設計規則
  - Design System
  - 合規文案
  - 技術棧慣例
  - API contract 同步規則
  - 彩券 domain workflow：
    - 彩券規則驗證
    - 開獎歷史
    - 開獎統計
    - 推薦邏輯
    - 對獎流程候選
- 定義 Project Skills 原則：
  - 依專案配置，不作為全域常駐細節。
  - 可承載品牌、使用者、產業、合規、技術棧與 domain context。
  - 不得覆寫 Global Skills 的安全、測試、版本、review 與 registry 治理規則。
- 更新 `docs/agent-foundation-layer.md`、`AGENTS.md`、`docs/codex-workflow.md`、`README.md`、`docs/global-skills-profile.md` 與 `docs/99-project-state.md`。

驗證方式：

```text
Project Skills Profile 已建立為 Taiwan Jackpot Genius 專案級協議；新專案需建立自己的 Project Skills，而不是直接繼承本專案的品牌、合規、技術棧或彩券 domain workflow。
```

### WBS-00.12 建立 Codex AI Agent 四層技能配置

Status: Done

已完成項目：

- 從 Notion 規格建立 repo 版四層技能架構文件：
  - `docs/agent-four-layer-skills.md`
- 定義四層 capability routing：
  - Layer 1：原能力擴展層。
  - Layer 2：工程化開發層。
  - Layer 3：前端設計層。
  - Layer 4：內容創作層。
- 釐清四層架構與 Global / Project / Task Skills 的關係：
  - 四層架構負責判斷任務要啟用哪類能力。
  - Scope 分層負責判斷規則應放在全域、專案或任務上下文。
- 建立 project-owned Skill candidates：
  - `tjg-data-importer`
  - `tjg-lottery-domain-rules`
  - `tjg-recommendation-backtesting`
  - `tjg-security-review`
  - `tjg-requirement-clarifier`
  - `tjg-task-prioritizer`
  - `tjg-architecture-improver`
  - `tjg-uiux-product-design-system`
  - `tjg-technical-infographic`
- 定義 MVP 內容發布策略：
  - 一鍵發布維持 `draft-only mode`。
  - 未經明確授權、connector/API、合規 review 與人工 approval，不直接對外發布。
- 更新 `docs/agent-foundation-layer.md`、`docs/project-skills-profile.md`、`AGENTS.md`、`docs/codex-workflow.md`、`README.md` 與 `docs/99-project-state.md`。

來源：

```text
https://app.notion.com/p/59612346acb646929e3b860ed2a6cea0
```

驗證方式：

```text
AI Agent 四層技能配置已建立為 capability routing 文件；後續任務先用四層判斷能力類型，再用 Global / Project / Task scope 決定載入範圍與治理規則。
```

### WBS-00.13 建立 Codex AI Agent repo-local Project Skills

Status: Done

已完成項目：

- 建立 repository-local skills 目錄：
  - `.agents/skills`
- 依 Notion「建議建立的專案專屬 Skills」建立 9 個 active Project Skills：
  - `tjg-project-planner`
  - `tjg-lottery-domain`
  - `tjg-data-import-pipeline`
  - `tjg-api-tdd`
  - `tjg-ml-backtesting`
  - `tjg-frontend-design-system`
  - `tjg-security-privacy-review`
  - `tjg-release-check`
  - `tjg-content-writer`
- 每個 skill 均包含：
  - `SKILL.md`
  - YAML frontmatter `name`
  - YAML frontmatter `description`
  - 觸發語境
  - 必須流程或檢查
  - 禁止事項或合規邊界
- 初始版本不包含 executable scripts。
- 更新 `docs/agent-foundation-layer.md`、`docs/agent-four-layer-skills.md`、`docs/project-skills-profile.md`、`AGENTS.md`、`docs/codex-workflow.md`、`README.md` 與 `docs/99-project-state.md`。

來源：

```text
https://app.notion.com/p/359baa9ca5ec80b49188e2d9ee9488ca
```

驗證方式：

```text
Repo-local Project Skills 已建立在 .agents/skills；技能不包含 executable scripts。後續若要加入 scripts、references 或 assets，需先通過來源、安全、測試與 evaluation review。
```

### WBS-00.14 強化 AGENTS.md 核心規則

Status: Done

已完成項目：

- 從 Notion「建議加入 AGENTS.md 的核心規則」補強 `AGENTS.md`。
- 新增 Mandatory Workflow：
  - 實作前需釐清需求。
  - 實作前需識別受影響模組。
  - 實作前需檢查相關 `.agents/skills`。
  - backend、data、rules、recommendation、result-checking 行為優先寫或更新測試。
  - 不得變更 public API response shape 而未同步 API docs、shared TypeScript contracts 與 tests。
- 補強 coding task 規則：
  - 優先 TDD。
  - 完成前需跑 lint、type check、tests、migration check、security/dependency scans。
  - 不得在沒有驗證證據時宣稱完成。
- 補強 lottery / AI recommendation 規則：
  - lottery logic 使用 `tjg-lottery-domain`。
  - recommendation-facing flows 需保留 disclaimer。
  - recommendation records 需保留 `model_version` / `modelVersion`。
  - backtesting 需包含 random baseline。
  - 不得使用未來開獎資料訓練或評估模型。
- 補強 security-sensitive task 規則：
  - auth、member data、admin、exports、notifications、external skills、external APIs、deployment scripts 使用 `tjg-security-privacy-review`。
  - 不得記錄 passwords、tokens、full email addresses、private keys 或敏感個資。
  - 不得安裝或執行未經審查的第三方 skill scripts。
- 同步更新 `docs/codex-workflow.md` 與 `docs/99-project-state.md`。

來源：

```text
https://app.notion.com/p/37dbaa9ca5ec804595e9ec4b7229a8f3
```

驗證方式：

```text
AGENTS.md 已補強為核心操作規則入口；後續任務需先釐清需求、檢查相關 skills、同步 API contract、保留推薦與安全邊界，且完成前提供實際驗證證據。
```

### WBS-00.15 建立 AI Agent 開發工作流與 Productivity Stack

Status: Done

已完成項目：

- 從 Notion「建議的 AI Agent 開發工作流」建立 repo 版工作流文件：
  - `docs/agent-development-workflow.md`
- 建立 AI Agent productivity stack 文件：
  - `docs/agent-productivity-stack.md`
- 建立集中式 Skill Registry：
  - `docs/skill-registry.md`
- 建立安全審查清單：
  - `docs/security-review-checklist.md`
- 定義 0-7 階段 workflow：
  - Phase 0：專案啟動。
  - Phase 1：需求階段。
  - Phase 2：架構階段。
  - Phase 3：開發階段。
  - Phase 4：前端階段。
  - Phase 5：AI / ML 階段。
  - Phase 6：QA 階段。
  - Phase 7：內容與發布階段。
- 將 Notion 建議的 architecture outputs 映射到既有 repo 文件：
  - `docs/02-architecture.md`
  - `docs/03-data-model.md`
  - `docs/04-api-contract.md`
  - future `docs/ml-pipeline.md`
  - `docs/security-review-checklist.md`
- 更新 `AGENTS.md`、`docs/codex-workflow.md`、`README.md`、`docs/agent-foundation-layer.md` 與 `docs/99-project-state.md`。

來源：

```text
https://app.notion.com/p/37dbaa9ca5ec807c8c4fe4192ffc51d9
```

驗證方式：

```text
AI Agent 開發工作流已建立為 0-7 階段交付流程；後續需求需先判斷所處階段、選擇相應 repo-local skills、產出對應 artifacts，並在完成前執行必要檢查。
```

### WBS-00.16 建立 Notion Master WBS Backlog 對照文件

Status: Done

已完成項目：

- 從 Notion「Taiwan Jackpot Genius WBS」建立 repo 版 master backlog：
  - `docs/wbs-master-backlog.md`
- 保留現有 `docs/10-wbs.md` 作為 execution log。
- 明確標註 master WBS 與 implementation slice 的關係：
  - Notion master WBS 保存完整產品與工程範圍。
  - `docs/10-wbs.md` 保存 repo 已實際完成與正在執行的 implementation slices。
  - 後續任務需依 `docs/wbs-numbering-policy.md` 標註 canonical Master WBS ID、Epic ID（若適用）與 implementation slice。
- 將 Notion master WBS 整理為 WBS-00 到 WBS-16：
  - 專案初始化。
  - 產品需求與資訊架構。
  - 資料庫設計。
  - 彩券歷史資料匯入。
  - 後端系統。
  - API 設計。
  - 前端系統。
  - 會員系統。
  - 安全、權限與隱私。
  - AI / ML。
  - 數據分析與圖表。
  - 推薦紀錄、對獎與通知。
  - 管理後台。
  - 理性投注與合規內容。
  - 測試與品質保證。
  - 部署、維運與 DevOps。
  - 文件、開發管理與交付。
- 為每個 master WBS 標註目前狀態：
  - Done
  - Partial
  - Planned
- 更新 `README.md`、`docs/agent-productivity-stack.md`、`docs/agent-development-workflow.md` 與 `docs/99-project-state.md`。

來源：

```text
https://app.notion.com/p/37dbaa9ca5ec8043bb8ed002d63feedd
```

驗證方式：

```text
Notion Master WBS 已落地為 repo 內 backlog 對照文件；後續規劃以 docs/wbs-master-backlog.md 作為完整範圍來源，docs/10-wbs.md 作為執行紀錄。
```

### WBS-00.17 建立 WBS Epics Overlay

Status: Done

已完成項目：

- 從 Notion「建議新增到 WBS 的 Epics」建立 repo 版 Epic backlog：
  - `docs/wbs-epics.md`
- 將以下 Epic 加入 WBS 管理層：
  - `EPIC-019 AI Agent Productivity Stack`
  - `EPIC-020 Project-specific Codex Skills`
  - `EPIC-021 Agent Security & Skill Governance`
- 建立 Epic 與 Master WBS 的映射：
  - EPIC-019：WBS-00.15、WBS-16.02、WBS-16.03。
  - EPIC-020：WBS-00.13、WBS-16.01、WBS-16.03。
  - EPIC-021：WBS-00.06、WBS-00.15、WBS-08.01、WBS-08.07、WBS-16.02、WBS-16.03。
- 為每個 Epic 補上：
  - goal
  - non-goals
  - deliverables
  - acceptance criteria
  - status
  - repo mapping
- 將 EPIC-019 與 EPIC-020 標為 Done。
- 將 EPIC-021 標為 Partial，保留後續缺口：
  - explicit skill allowlist / denylist。
  - external skill version / commit lock enforcement。
  - dedicated secrets scan。
  - structured agent operation log。
- 更新 `docs/wbs-master-backlog.md`，加入 Epic Overlay summary。
- 更新 `README.md`、`docs/agent-productivity-stack.md` 與 `docs/99-project-state.md`。

來源：

```text
https://app.notion.com/p/37dbaa9ca5ec80128160fb311d1b7974
```

驗證方式：

```text
WBS Epics 已落地為 repo 內 Epic backlog；後續拆 Issue 或 milestone 時，需同時標註 Master WBS ID 與 Epic ID。
```

### WBS-00.18 建立第一批 Agent 實作任務追蹤

Status: Done

已完成項目：

- 建立第一批 Codex AI Agent implementation checklist：
  - `docs/agent-first-batch-tasks.md`
- 將使用者指定的第一批任務逐項登錄為可追蹤 task：
  - AGENT-001：Create `AGENTS.md` for taiwan-jackpot-genius。
  - AGENT-002：Create `docs/agent-productivity-stack.md`。
  - AGENT-003：Create `docs/skill-registry.md`。
  - AGENT-004：Create `.agents/skills/tjg-lottery-domain/SKILL.md`。
  - AGENT-005：Create `.agents/skills/tjg-data-import-pipeline/SKILL.md`。
  - AGENT-006：Create `.agents/skills/tjg-api-tdd/SKILL.md`。
  - AGENT-007：Create `.agents/skills/tjg-ml-backtesting/SKILL.md`。
  - AGENT-008：Create `.agents/skills/tjg-security-privacy-review/SKILL.md`。
  - AGENT-009：Create `.agents/skills/tjg-release-check/SKILL.md`。
  - SECURITY-001：Create third-party skill review checklist。
  - DOCS-001：Add Codex workflow guide。
  - TEST-001：Add verification checklist for every Codex-generated change。
- 將上述任務映射到：
  - EPIC-019
  - EPIC-020
  - EPIC-021
  - Master WBS / implementation slice
  - repo artifacts
- 標註第一批任務目前全部 Done。
- 保留 EPIC-021 後續 hardening tasks：
  - explicit third-party skill allowlist policy。
  - explicit third-party skill denylist policy。
  - external skill version / commit lock enforcement。
  - dedicated secrets scan。
  - structured Agent operation log。
- 更新 `docs/wbs-epics.md`、`docs/wbs-master-backlog.md`、`README.md`、`docs/agent-productivity-stack.md` 與 `docs/99-project-state.md`。

來源：

```text
User-provided first batch task list in Codex conversation on 2026-06-13 Asia/Taipei.
```

驗證方式：

```text
第一批 Agent 實作任務已落地為 repo 內 checklist；後續若新增 hardening tasks，需更新 docs/agent-first-batch-tasks.md、docs/wbs-epics.md 與 project state。
```

### WBS-00.19 建立 Notion v1.0 開發計畫 Snapshot

Status: Done

已完成項目：

- 從 Notion「Taiwan Jackpot Genius 開發計畫 v1.0」建立 repo 版 source snapshot：
  - `docs/development-plan-v1.0.md`
- 將上游計畫整理為可維護的 repo 對照文件，而不是覆蓋既有 canonical docs。
- Snapshot 覆蓋：
  - product position
  - supported games
  - MVP scope
  - v1.0 scope
  - AI recommendation design
  - recommendation record fields
  - target architecture
  - data model
  - API surface
  - frontend routes
  - data flow
  - security / privacy / responsible gaming
  - model evaluation
  - roadmap alignment
  - MVP acceptance criteria
  - risks
  - gap summary
- 明確標註 canonical docs 仍為：
  - `docs/prd.md`
  - `docs/wbs-master-backlog.md`
  - `docs/10-wbs.md`
  - `docs/00-project-brief.md`
  - `docs/01-roadmap.md`
  - `docs/02-architecture.md`
  - `docs/03-data-model.md`
  - `docs/04-api-contract.md`
  - `docs/05-compliance-and-responsible-gaming.md`
- 更新 `README.md`、`docs/agent-productivity-stack.md`、`docs/wbs-master-backlog.md` 與 `docs/99-project-state.md`。

來源：

```text
https://app.notion.com/p/37dbaa9ca5ec80999164d12599604724
```

驗證方式：

```text
Notion v1.0 開發計畫已落地為 repo 內 source snapshot；後續若上游計畫更新，先更新 docs/development-plan-v1.0.md，再同步必要 canonical docs。
```

### WBS-00.20 建立 Taiwan Jackpot Genius Agent Operating System

Status: Done

已完成項目：

- 從 Notion「AI Agent 頂級生產力：四大核心技能組合深度解析簡報」建立專案作業系統文件：
  - `docs/tjg-agent-operating-system.md`
- 將簡報中的四大技能組合轉成 Taiwan Jackpot Genius 的 workflow gates，而不是只保存為觀念內容。
- 明確定義核心原則：
  - skills are project workflow gates, not a quantity goal.
  - 最有價值的 skills 是能強制 Codex 遵守彩券隨機性、資料正確性、回測紀律、會員隱私、安全審查與不誇大推薦效果的 project-specific skills。
- 建立 operating system layers：
  - `AGENTS.md`
  - Project-specific Skills
  - TDD workflow
  - Multi-role review
  - Frontend design system
  - ML backtesting discipline
  - Security and privacy review
  - Release verification
- 建立 default task packet：
  - goal
  - non-goals
  - affected modules
  - required skills
  - acceptance criteria
  - tests / checks
  - docs state
- 建立 non-negotiable gates：
  - Lottery Randomness Gate
  - Data Correctness Gate
  - TDD and Contract Gate
  - ML Backtesting Gate
  - Member Privacy Gate
  - Frontend Design Gate
  - Release Verification Gate
- 更新 `AGENTS.md`，將 `docs/tjg-agent-operating-system.md` 設為 Taiwan Jackpot Genius development operating system。
- 更新 high-risk repo-local skills，加入 Operating System Gate：
  - `tjg-lottery-domain`
  - `tjg-api-tdd`
  - `tjg-ml-backtesting`
  - `tjg-frontend-design-system`
  - `tjg-security-privacy-review`
  - `tjg-release-check`
- 更新 `docs/project-skills-profile.md`、`docs/agent-productivity-stack.md`、`docs/skill-registry.md`、`docs/agent-foundation-layer.md`、`README.md`、`docs/wbs-master-backlog.md` 與 `docs/99-project-state.md`。

來源：

```text
https://app.notion.com/p/37dbaa9ca5ec8026a8c5cfce76c9b1df
```

驗證方式：

```text
AI Agent 頂級生產力簡報已轉成 Taiwan Jackpot Genius 的開發作業系統；後續任務需使用最小必要 Project Skills 作為 gate，而不是累積泛用技能。
```

### WBS-00.21 完成 WBS-00 工程驗收與收斂報告

Status: Done

已完成項目：

- 建立 WBS-00 completion report：
  - `docs/wbs-00-completion-report.md`
- 收斂 `WBS-00：專案初始化與工程工作區建置` 的工程驗收狀態。
- 建立 task packet：
  - goal
  - non-goals
  - affected modules
  - required skill gates
  - acceptance criteria
  - verification
- 建立 WBS-00.01 到 WBS-00.20 的 acceptance matrix。
- 記錄 engineering baseline：
  - workspace path
  - Git
  - monorepo
  - backend / frontend placeholder / shared package
  - Docker Compose local infrastructure
  - runtime version sources
  - local ports
- 記錄 verification snapshot：
  - Docker Compose config passed。
  - `tjg-postgres` healthy。
  - `tjg-redis` healthy。
  - `.\scripts\codex-check.ps1 -SkipInstall` 通過。
  - pytest 43 passed。
- 明確標註 deferred work 不屬於 WBS-00 closure：
  - frontend scaffold。
  - DB migrations。
  - official import pipeline。
  - recommendation persistence / result checking / notifications。
  - auth / RBAC。
  - backtesting runtime。
  - deployment / monitoring。
  - EPIC-021 security hardening。
- 更新 `README.md`、`docs/agent-productivity-stack.md`、`docs/wbs-master-backlog.md` 與 `docs/99-project-state.md`。

驗證方式：

```text
WBS-00 已完成目前階段的工程初始化驗收；後續工程工作應依 `docs/wbs-numbering-policy.md` 使用 canonical Master WBS，例如 WBS-02 Database & Persistence、WBS-03 Data Import Pipeline、WBS-04 Backend Core API、WBS-06 Frontend System、WBS-07 Membership、WBS-08 Security/Privacy、WBS-09 AI/ML、WBS-11 Recommendation Records/Result Checking 或 WBS-15 Deployment/Operations 的 vertical slice 接續。
```

### WBS-00.22 建立 CodeGraph Codex Workflow Priority Trial

Status: Done

已完成項目：

- 從 Notion「CodeGraph：高度建議納入 Codex 開發工作流」建立 repo 版 workflow：
  - `docs/codegraph-codex-workflow.md`
- 將 CodeGraph-style repository intelligence 納入 Codex 開發流程：
  - cross-file impact analysis。
  - API route / handler / service tracing。
  - shared schema usage discovery。
  - frontend component relationship mapping，待 `apps/web` scaffold。
  - ML pipeline dependency discovery，待 ML runtime 建立。
  - test selection hints。
- 採用分層決策：
  - Adopt：CodeGraph-style workflow。
  - Trial：具體 CodeGraph tooling。
  - Hold：未審查 remote installer、未鎖版本、未審核 telemetry、未審核 MCP config。
- 補強安全與 supply-chain gate：
  - version / commit lock。
  - telemetry off or explicit approval。
  - MCP config review。
  - `.codegraph/` 不進 Git。
  - no secrets / no member data / no production dumps。
  - uninstall / uninit rollback path。
- 更新：
  - `.gitignore`
  - `AGENTS.md`
  - `README.md`
  - `docs/agent-development-workflow.md`
  - `docs/agent-productivity-stack.md`
  - `docs/skill-registry.md`
  - `docs/security-review-checklist.md`
  - `docs/tech-radar/2026-week115-agent-infra.md`
  - `docs/wbs-epics.md`
  - `docs/wbs-master-backlog.md`
  - `docs/99-project-state.md`

驗證方式：

```text
CodeGraph 已納入 Codex 開發工作流作為 priority trial；本次未安裝或執行外部 CodeGraph CLI / MCP。後續若啟用具體 tooling，需先完成版本鎖定、telemetry、MCP config、安全審查與本地代表性任務評估。
```

### WBS-00.23 建立 Agent 可操作工具層候選治理

Status: Done

已完成項目：

- 從 Notion「CLI-Anything：適合列為 Agent 可操作工具層候選」建立 repo 版治理文件：
  - `docs/agent-operable-tool-layer.md`
- 將 CLI-Anything / CLI-Hub / generated harnesses 列為候選能力：
  - 不安裝。
  - 不自動啟用。
  - 不允許 Codex 自動安裝未知 CLI-Hub package。
- 定義 Agent 可操作工具層定位：
  - structured commands over screenshots。
  - explicit state over pixel guessing。
  - deterministic feedback over coordinate clicks。
  - reviewed harnesses over ad hoc desktop automation。
- 定義 Taiwan Jackpot Genius 優先候選用途：
  - PDF 報告匯出。
  - 圖表截圖匯出。
  - release note 文件格式化。
  - demo assets 產生。
  - LibreOffice 報表操作。
- 定義禁止預設用途：
  - production / admin / member data。
  - secrets。
  - authenticated browser sessions。
  - external publishing。
  - browser protection bypass。
- 更新：
  - `.gitignore`
  - `AGENTS.md`
  - `README.md`
  - `docs/tjg-agent-operating-system.md`
  - `docs/agent-development-workflow.md`
  - `docs/agent-productivity-stack.md`
  - `docs/skill-registry.md`
  - `docs/security-review-checklist.md`
  - `docs/tech-radar/2026-week115-agent-infra.md`
  - `docs/wbs-epics.md`
  - `docs/wbs-master-backlog.md`
  - `docs/99-project-state.md`

驗證方式：

```text
CLI-Anything 已登錄為 Agent 可操作工具層候選；本次未安裝或執行 CLI-Anything、CLI-Hub、Codex skill 或 generated harness。後續若啟用，需先完成 source、license、version、script review、sandbox、filesystem/network scope、artifact review 與 rollback gate。
```

### WBS-00.24 建立 Agent 工具導入優先級矩陣

Status: Done

已完成項目：

- 從 Notion「對 Taiwan Jackpot Genius 的導入優先級」建立 repo 版導入優先級矩陣：
  - `docs/agent-tool-adoption-priority.md`
- 將 Agent 工具導入分為：
  - A 級：CodeGraph。
  - B 級：CLI-Anything。
  - Personal Assess：OpenHuman。
- 明確標註 CodeGraph：
  - 建議優先試行。
  - 導入時機為 Milestone 1 Project Foundation 後。
  - 對應 WBS-00、WBS-04、WBS-06、WBS-14、WBS-16。
  - 具體 tooling 仍需 version、telemetry、MCP、安全審查與本地 POC。
- 明確標註 CLI-Anything：
  - 建議 v1.0 之後小規模 sandbox trial。
  - 只用於報表、PDF、圖表素材與 agent-native internal tooling 等非敏感開發支援。
  - 不接 production data、member/admin data、secrets 或 external publishing。
- 明確標註 OpenHuman：
  - 個人環境可評估。
  - 不列為團隊標準工具。
  - 不接正式資料、secrets、會員資料、production context 或 authenticated sessions。
- 更新：
  - `AGENTS.md`
  - `README.md`
  - `docs/tjg-agent-operating-system.md`
  - `docs/agent-productivity-stack.md`
  - `docs/skill-registry.md`
  - `docs/security-review-checklist.md`
  - `docs/tech-radar/2026-week115-agent-infra.md`
  - `docs/codegraph-codex-workflow.md`
  - `docs/agent-operable-tool-layer.md`
  - `docs/wbs-epics.md`
  - `docs/wbs-master-backlog.md`
  - `docs/99-project-state.md`

來源：

```text
https://app.notion.com/p/Taiwan-Jackpot-Genius-37ebaa9ca5ec80a2b6ddfac6c1887309
```

驗證方式：

```text
Agent 工具導入優先級矩陣已建立；本次未安裝或執行 CodeGraph、CLI-Anything、CLI-Hub、OpenHuman、MCP server、Codex skill 或 generated harness。後續若提升任何工具狀態，需同步 priority matrix、Skill Registry、安全審查、WBS 與 project state。
```

### WBS-00.25 建立 Headroom Context Compression 與 Token Cost Governance

Status: Done

已完成項目：

- 從 Notion「GitHub 上的 Project Headroom」建立 repo 版 context compression governance：
  - `docs/agent/headroom-context-compression-layer.md`
- 建立 token / cost / latency / quality benchmark schema：
  - `docs/engineering/token-cost-benchmark.md`
- 將 Headroom 納入 Agent 工具導入優先級矩陣：
  - A 級 Priority PoC candidate。
  - 具體 proxy / SDK / MCP / wrap / memory tooling 仍是 candidate，不是 active dependency。
- 建立 Layer 6：Context Compression & Cost Optimization：
  - context budget。
  - protected fields。
  - no-compression zones。
  - original retrieval。
  - benchmark evidence。
  - rollback gate。
- 建立 3 個 repo-local Project Skills：
  - `.agents/skills/tjg-context-budget/SKILL.md`
  - `.agents/skills/tjg-headroom-evaluation/SKILL.md`
  - `.agents/skills/tjg-token-cost-benchmark/SKILL.md`
- 將 Headroom PoC 與 token-cost governance 接入：
  - `AGENTS.md`
  - `README.md`
  - `docs/tjg-agent-operating-system.md`
  - `docs/agent-development-workflow.md`
  - `docs/agent-productivity-stack.md`
  - `docs/agent-four-layer-skills.md`
  - `docs/agent-foundation-layer.md`
  - `docs/project-skills-profile.md`
  - `docs/skill-registry.md`
  - `docs/security-review-checklist.md`
  - `docs/tech-radar/2026-week115-agent-infra.md`
  - `docs/wbs-epics.md`
  - `docs/wbs-master-backlog.md`
  - `docs/codex-workflow.md`
  - `docs/99-project-state.md`
- 更新 `.gitignore`，排除未來 Headroom PoC 可能產生的本機虛擬環境、cache、DB 與 benchmark output。

來源：

```text
https://app.notion.com/p/GitHub-Project-Headroom-37ebaa9ca5ec802dbd80ff3d9e99ac31
```

驗證方式：

```text
Headroom 已加入 Taiwan Jackpot Genius Codex Agent 技能體系，定位為 context compression 與 token-cost optimization 的 A 級 Priority PoC candidate；本次未安裝、未執行、未啟用 Headroom proxy、SDK、MCP、wrap、memory 或 learn feature。後續若要提升為 active tooling，需先完成 source/license/version、telemetry/cache、Windows reliability、protected-field preservation、benchmark、security review、rollback 與 WBS/registry/project-state 同步。
```

### WBS-00.26 建立 Codex Agent Memory Layer

Status: Done

已完成項目：

- 將 Codex Agent 架構升級為 Memory-first 五層架構：
  - Layer 1：Memory Layer。
  - Layer 2：Skills Layer。
  - Layer 3：Tools Layer。
  - Layer 4：Agents Layer。
  - Layer 5：Projects Layer。
- 建立 Memory Layer governance：
  - `docs/agent/memory-layer.md`
- 建立 repo-local Project / Task Memory：
  - `.agents/memory/README.md`
  - `.agents/memory/project.md`
  - `.agents/memory/tasks/phase-0-project-foundation.md`
- 定義 memory scope：
  - Global Memory：跨專案開發習慣、程式風格、提案格式、報價策略、客戶溝通模式；存放於 repo 外，不 commit。
  - Project Memory：Taiwan Jackpot Genius 專案決策、限制、pitfalls、validated lessons。
  - Task Memory：Phase 0 PoC、Phase 1、Phase 2 或 vertical slice handoff。
- 定義 Dreaming-style consolidation 規則：
  - 產生 reviewable output。
  - 不自動覆寫或刪除 source memory。
  - 不把 managed memory store 或外部 API 視為已啟用依賴。
- 將 Memory Layer 接入：
  - `AGENTS.md`
  - `README.md`
  - `docs/codex-workflow.md`
  - `docs/agent-development-workflow.md`
  - `docs/agent-productivity-stack.md`
  - `docs/tjg-agent-operating-system.md`
  - `docs/agent-foundation-layer.md`
  - `docs/agent-four-layer-skills.md`
  - `docs/skill-registry.md`
  - `docs/security-review-checklist.md`
  - `docs/wbs-epics.md`
  - `docs/wbs-master-backlog.md`
  - `docs/99-project-state.md`
- 更新 `.gitignore`，排除 private / draft / review memory 與 local `.codex-memory`。

來源：

```text
User request: Memory Layer / Dreaming-style Codex architecture upgrade, 2026-06-15 Asia/Taipei.
Anthropic Dreams documentation: https://platform.claude.com/docs/en/managed-agents/dreams
```

驗證方式：

```text
Memory Layer 已建立為 Taiwan Jackpot Genius Codex Agent 的 Layer 1。Project / Task Memory 採 repo-local Markdown；Global Memory 保持 repo 外；managed Dreaming / external memory store 僅列為 candidate，尚未安裝、啟用或串接。後續 session 應先讀 AGENTS.md、.agents/memory/project.md 與相關 task memory，再選擇 skills 與 tools。
```

### WBS-00.27 建立 Loop Engineering Orchestration Governance

Status: Done

已完成項目：

- 將 Notion「循環工程（Loop Engineering）」正式納入 Taiwan Jackpot Genius Agent methodology。
- 建立 Loop Engineering governance：
  - `docs/agent/loop-engineering-orchestration-layer.md`
- 建立 loop registry、runbook 與 safety policy：
  - `docs/agent/loop-registry.md`
  - `docs/agent/loop-runbook.md`
  - `docs/agent/loop-safety-policy.md`
- 建立 repo-local Project Skill：
  - `.agents/skills/tjg-loop-engineering/SKILL.md`
- 建立 tech radar note：
  - `docs/tech-radar/2026-loop-engineering-agent-methodology.md`
- 將 Loop Engineering 接入：
  - `AGENTS.md`
  - `README.md`
  - `docs/codex-workflow.md`
  - `docs/agent-development-workflow.md`
  - `docs/agent-productivity-stack.md`
  - `docs/tjg-agent-operating-system.md`
  - `docs/agent-foundation-layer.md`
  - `docs/agent-four-layer-skills.md`
  - `docs/project-skills-profile.md`
  - `docs/skill-registry.md`
  - `docs/security-review-checklist.md`
  - `docs/agent-tool-adoption-priority.md`
  - `docs/wbs-epics.md`
  - `docs/wbs-master-backlog.md`
  - `docs/99-project-state.md`
- 建立 EPIC-035、EPIC-036、EPIC-037，分別追蹤 orchestration governance、safe loop PoC、loop safety/audit system。
- 修正 dependency scan gate：
  - 將 `fastapi` 升級至 `0.137.1`。
  - 將 `starlette` 直接 pin 至 `1.3.1`。
  - 移除 `pip-audit` Starlette ignore rule。
  - 更新 `docs/security/dependency-scan-exceptions.md`，目前無 active exceptions。

來源：

```text
https://app.notion.com/p/382baa9ca5ec808f9befceb5659c6f09
```

驗證方式：

```text
Loop Engineering 已納入方法論與治理文件；目前所有 loop 皆為 proposed，尚未啟用 unattended loop runner、heartbeat automation、auto-fix、auto-merge、auto-deploy、production DB write、external notification 或 public publishing loop。
`.\scripts\codex-check.ps1` 已通過；pytest 43 passed，dependency scan 回報 no known vulnerabilities。
```

### WBS-00.28 建立 Loop Engineering Formal Adoption ADR

Status: Done

已完成項目：

- 從 Notion「正式納入結論」建立正式 Agent Methodology Decision Record：
  - `docs/adr/ADR-Agent-001-loop-engineering-governance.md`
- 將決策登記為：

```text
ADR-Agent-001: Adopt Loop Engineering as Governance-First Agent Orchestration Layer
Status: Accepted
```

- 明確生效範圍：
  - Taiwan Jackpot Genius Agent Methodology。
  - Codex Workflow。
  - Skill Registry。
  - Agent Governance。
  - Tech Radar。
  - WBS / Epics。
  - Project State / Memory。
- 明確目前執行狀態：
  - Governance adopted。
  - Registry proposed。
  - Runner disabled。
  - Unattended loops not enabled。
  - Production-impacting loops forbidden。
- 將 loop registry 狀態語彙收斂為：
  - `proposed`
  - `approved-for-poc`
  - `active`
  - `paused`
  - `disabled`
  - `rejected`
- 同步更新：
  - `AGENTS.md`
  - `README.md`
  - `docs/codex-workflow.md`
  - `docs/agent-development-workflow.md`
  - `docs/agent-productivity-stack.md`
  - `docs/tjg-agent-operating-system.md`
  - `docs/agent-foundation-layer.md`
  - `docs/agent-four-layer-skills.md`
  - `docs/agent-tool-adoption-priority.md`
  - `docs/agent/loop-engineering-orchestration-layer.md`
  - `docs/agent/loop-registry.md`
  - `docs/agent/loop-runbook.md`
  - `docs/agent/loop-safety-policy.md`
  - `docs/tech-radar/2026-loop-engineering-agent-methodology.md`
  - `docs/skill-registry.md`
  - `docs/wbs-00-completion-report.md`
  - `docs/wbs-epics.md`
  - `docs/wbs-master-backlog.md`
  - `docs/99-project-state.md`
  - `.agents/memory/project.md`
  - `.agents/memory/tasks/phase-0-project-foundation.md`

來源：

```text
https://app.notion.com/p/382baa9ca5ec8013a108c23882f0fc49
```

驗證方式：

```text
本次為 governance / documentation update；未啟用 unattended loop runner、heartbeat automation、auto-fix、auto-merge、auto-deploy、production DB write、member data access、external notification 或 public publishing loop。
```

### WBS-00.29 建立 Traceable Verification Evidence

Status: Done

Canonical mapping:

- WBS-14.01：unit test evidence。
- WBS-14.07：non-functional verification evidence。
- WBS-16.02：release checklist / verification evidence workflow。

已完成項目：

- 建立 traceable verification evidence policy：
  - `docs/verification/README.md`
- 建立第一份 local baseline evidence：
  - `docs/verification/2026-06-17-local-baseline.md`
- 建立 local evidence skeleton generator：
  - `scripts/verification-evidence.ps1`
- 將 `codex-check` 的 Python test step 升級為 pytest-cov coverage summary：
  - line coverage。
  - branch coverage。
  - `coverage.xml` local artifact。
- 將 GitHub Actions Python test step 同步為 coverage command。
- 將 coverage artifacts 排除提交：
  - `.coverage`
  - `coverage.xml`
  - `htmlcov/`
- 將 completion evidence 從單純 `43 passed` 升級為必須包含：
  - commit hash。
  - CI run URL 或 local-only status。
  - test command。
  - Python version。
  - Node / npm version。
  - dependency lockfile / manifest hash。
  - coverage summary。
  - lint / type / test / migration / security / dependency scan result。
  - residual-risk notes。
- 同步更新：
  - `AGENTS.md`
  - `README.md`
  - `docs/codex-workflow.md`
  - `docs/agent-productivity-stack.md`
  - `docs/wbs-master-backlog.md`
  - `docs/99-project-state.md`
  - `.agents/memory/project.md`
  - `.agents/memory/tasks/phase-0-project-foundation.md`

驗證方式：

```powershell
.\scripts\codex-check.ps1
```

### WBS-00.30 建立 Project State Snapshot

Status: Done

Canonical mapping:

- WBS-16.02：release / handoff 狀態文件。
- WBS-16.03：Issue / milestone / Codex task 狀態對齊。
- WBS-16.04：驗收與治理狀態快照。

已完成項目：

- 建立 dated project state snapshot：
  - `docs/project-state/2026-06-17-progress-and-governance.md`
- Snapshot 內容包含：
  - current commit。
  - completed WBS。
  - active WBS。
  - deferred work。
  - test status。
  - security status。
  - agent governance status。
  - loop runner status。
  - next recommended tasks。
  - known risks。
- 同步更新：
  - `README.md`
  - `docs/agent-productivity-stack.md`
  - `docs/99-project-state.md`
  - `.agents/memory/project.md`
  - `docs/wbs-master-backlog.md`

驗證方式：

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

### WBS-00.31 建立 StraTA-Inspired Strategy-First Agent Methodology

Status: Done

Canonical mapping:

- WBS-14.07：Agent workflow / loop PoC verification。
- WBS-16.02：開發流程、review checklist、release handoff。
- WBS-16.03：Epic、Issue、Codex task 拆解與驗收。

已完成項目：

- 建立 formal ADR：
  - `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md`
- 建立 Strategy-First 方法論文件：
  - `docs/agent/strategic-trajectory-abstraction.md`
  - `docs/agent/strategy-first-agent-pattern.md`
  - `docs/agent/strategy-brief-template.md`
  - `docs/agent/strategy-self-review-template.md`
- 建立 tech radar：
  - `docs/tech-radar/2026-strata-strategic-trajectory-abstraction.md`
- 建立 repo-local Project Skills：
  - `.agents/skills/tjg-strategy-planner/SKILL.md`
  - `.agents/skills/tjg-strategy-self-review/SKILL.md`
- 同步更新：
  - `AGENTS.md`
  - `README.md`
  - `docs/tjg-agent-operating-system.md`
  - `docs/agent-development-workflow.md`
  - `docs/agent-productivity-stack.md`
  - `docs/project-skills-profile.md`
  - `docs/skill-registry.md`
  - `docs/agent/loop-engineering-orchestration-layer.md`
  - `docs/agent/loop-registry.md`
  - `docs/agent/loop-runbook.md`
  - `docs/agent/loop-safety-policy.md`
  - `docs/wbs-master-backlog.md`
  - `docs/wbs-epics.md`
  - `docs/99-project-state.md`
  - `docs/project-state/2026-06-17-progress-and-governance.md`
  - `.agents/memory/project.md`
  - `.agents/memory/tasks/phase-0-project-foundation.md`

明確不採用：

- 不導入 full StraTA RL training。
- 不導入 Qwen / GRPO training pipeline。
- 不新增 GPU rollout infrastructure。
- 不啟用 unattended strategy optimizer。
- 不把 StraTA 用於彩券號碼預測或中獎機率宣稱。

驗證方式：

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

驗證證據：

- `docs/verification/2026-06-17-strata-methodology.md`

### WBS-00.32 建立 Goal-Oriented Agent Management Methodology

Status: Done

Canonical mapping:

- WBS-14.07：Agent workflow / loop PoC verification。
- WBS-16.02：開發流程、review checklist、release handoff。
- WBS-16.03：Epic、Issue、Codex task 拆解與驗收。

已完成項目：

- 建立 formal ADR：
  - `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md`
- 建立 Goal-Oriented Agent Management governance：
  - `docs/agent/goal-oriented-agent-management-layer.md`
- 建立 Goal Prompt template：
  - `docs/agent/goal-prompt-template.md`
- 建立 rubric library：
  - `docs/agent/rubrics/backend-feature-rubric.md`
  - `docs/agent/rubrics/frontend-ui-rubric.md`
  - `docs/agent/rubrics/data-import-rubric.md`
  - `docs/agent/rubrics/recommendation-rubric.md`
  - `docs/agent/rubrics/security-review-rubric.md`
  - `docs/agent/rubrics/docs-quality-rubric.md`
  - `docs/agent/rubrics/rubric-judge-report-template.md`
- 建立 repo-local Project Skills：
  - `.agents/skills/tjg-goal-mode/SKILL.md`
  - `.agents/skills/tjg-rubric-judge/SKILL.md`
- 建立 task memory：
  - `.agents/memory/tasks/phase-0-goal-oriented-agent-management.md`
- 同步更新：
  - `AGENTS.md`
  - `docs/tjg-agent-operating-system.md`
  - `docs/agent-development-workflow.md`
  - `docs/agent-productivity-stack.md`
  - `docs/project-skills-profile.md`
  - `docs/skill-registry.md`
  - `docs/agent/loop-engineering-orchestration-layer.md`
  - `docs/agent/loop-registry.md`
  - `docs/agent/loop-runbook.md`
  - `docs/wbs-master-backlog.md`
  - `docs/wbs-epics.md`
  - `docs/99-project-state.md`
  - `docs/project-state/2026-06-17-progress-and-governance.md`
  - `.agents/memory/project.md`

正式定位：

```text
Goal-Oriented Agent Management is a scoped completion contract for long-running or high-impact Codex work.
It is not unattended production automation permission.
```

明確不採用：

- 不啟用 unattended runner。
- 不啟用 active automation。
- 不允許 auto-merge、auto-deploy、production DB write、member-data export、external notification 或 public publishing。
- 不用 Goal Mode 繞過 Loop Engineering、Security Review、Release Check、Skill Registry 或 human approval gates。
- 不把 Codex `/goal` 視為 production automation approval；它只是可選且受限的 Codex execution surface。

驗證方式：

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

驗證證據：

- `docs/verification/2026-06-17-goal-oriented-agent-management.md`

## WBS-01: 產品需求、規格文件與資訊架構

### WBS-01.01 建立產品需求文件 PRD

Status: Done

已完成項目：

- 建立產品需求文件：
  - `docs/prd.md`
- 定義產品目標：
  - 使用者目標
  - 產品目標
  - 工程目標
- 定義 MVP 範圍：
  - 首頁
  - 遊戲頁
  - 歷史查詢
  - 趨勢分析
  - AI 推薦
  - 推薦紀錄
  - 對獎狀態
  - 會員系統
  - 免責聲明
  - RWD
- 定義 v1.0 範圍：
  - 模型回測
  - 策略比較
  - 圖表儀表板
  - 進階推薦
  - 通知系統
  - 匯出功能
  - 管理後台
  - Responsible Gaming
- 定義不做事項：
  - 不販售彩券
  - 不代購彩券
  - 不保證中獎
  - 不提供投資報酬承諾
  - 不宣稱精準預測
  - 不暗示官方授權
- 定義支援遊戲：
  - 大樂透
  - 威力彩
  - 今彩 539

驗證方式：

```text
PRD 已建立並與 docs/00-project-brief.md、docs/01-roadmap.md、docs/05-compliance-and-responsible-gaming.md 保持一致。
```

### WBS-01.02 建立使用者角色

Status: Done

已完成項目：

- 建立使用者角色文件：
  - `docs/user-roles.md`
- 定義角色：
  - 訪客
  - 一般會員
  - 管理員
  - 系統維運人員
  - 內容／資料審核人員
- 定義各角色：
  - 可執行事項
  - 不可執行事項
  - 資料存取邊界
  - MVP / v1.0 實作切分
- 建立權限矩陣。
- 更新 `docs/prd.md` 的使用者角色摘要。

驗證方式：

```text
角色文件已建立，並與 PRD、合規邊界、管理後台與資料審核需求保持一致。
```

### WBS-01.03 建立核心使用者流程

Status: Done

已完成項目：

- 建立核心使用者流程文件：
  - `docs/core-user-flows.md`
- 定義訪客流程：
  - 訪客查看歷史開獎。
  - 訪客查看趨勢分析。
  - 訪客產生一次性推薦。
- 定義會員流程：
  - 會員登入後產生推薦。
  - 會員保存推薦紀錄。
  - 開獎後自動對獎。
  - 會員查看命中結果。
- 定義管理員流程：
  - 管理員匯入資料。
  - 管理員查看資料更新狀態。
  - 管理員查看模型版本與回測結果。
- 每個流程包含入口、前置條件、主要步驟、主要資料/API、例外處理與驗收條件。
- 更新 `docs/prd.md` 的核心使用者流程摘要。
- 更新 `README.md` 與 `docs/99-project-state.md` 的文件入口與狀態。

驗證方式：

```text
核心流程已對齊 PRD、使用者角色、合規邊界與後續 API / UI vertical slice 拆分需求。
```

### WBS-01.04 建立功能規格文件

Status: Done

已完成項目：

- 建立功能規格文件：
  - `docs/feature-specifications.md`
- 收斂以下產品功能規格：
  - 首頁。
  - 遊戲詳情。
  - 歷史查詢。
  - 趨勢分析。
  - AI 推薦。
  - 推薦紀錄。
  - 回測中心。
  - 會員與帳號。
  - 管理後台。
  - 理性投注。
  - 隱私權政策。
  - 服務條款。
- 每個功能定義：
  - 目標。
  - 主要角色。
  - 入口路由。
  - 主要工作。
  - 主要資料 / API。
  - 驗收條件。
  - deferred work。
- 明確保留產品邊界：
  - 不販售彩券。
  - 不代購彩券。
  - 不兌獎。
  - 不保證中獎。
  - 不提供投資報酬承諾。
  - 不宣稱精準預測或破解開獎。

驗證方式：

```text
功能規格已對齊 PRD、使用者角色、核心流程、v1.0 開發計畫與目前 API vertical slice 狀態，後續 WBS-06 frontend、WBS-11 recommendation records、WBS-12 admin、WBS-13 compliance pages 可依此拆 implementation tasks。
```

### WBS-01.05 建立 UX Sitemap 與資訊架構

Status: Done

已完成項目：

- 建立資訊架構文件：
  - `docs/information-architecture.md`
- 定義 route inventory：
  - `/`
  - `/games`
  - `/games/lotto649`
  - `/games/super-lotto638`
  - `/games/daily-cash`
  - `/history`
  - `/analytics`
  - `/recommend`
  - `/dashboard`
  - `/dashboard/recommendations`
  - `/backtesting`
  - `/account`
  - `/responsible-gaming`
  - `/privacy`
  - `/terms`
  - `/admin`
  - `/admin/data-import`
  - `/admin/models`
  - `/admin/users`
  - `/admin/system`
- 定義資訊層級：
  - Public Data Layer。
  - Recommendation Layer。
  - Member Layer。
  - Admin / Ops Layer。
  - Compliance Layer。
- 定義 primary navigation、mobile navigation、access matrix、user-flow route mapping、page-level content rules 與 SEO/public route 策略。

驗證方式：

```text
UX sitemap 已對齊核心使用者流程與角色權限邊界；`apps/web` 已於 WBS-06.01 建立 frontend scaffold，後續資料驅動 routes、layout、navigation 與 protected route behavior 仍需依此文件實作。
```

### WBS-01.06 完成 WBS-01 產品需求與資訊架構驗收

Status: Done

已完成項目：

- 建立 WBS-01 completion report：
  - `docs/wbs-01-completion-report.md`
- 收斂 WBS-01.01 到 WBS-01.05 的 acceptance matrix。
- 更新 master backlog，將 WBS-01 標記為 Done。
- 更新 README、Agent productivity stack、v1.0 source snapshot 與 project state。
- 明確標註 deferred work：
  - frontend scaffold。
  - DB migrations。
  - official import pipeline。
  - recommendation save/list/check APIs。
  - auth / RBAC。
  - admin dashboard。
  - backtesting runtime。
  - production compliance pages。

驗證方式：

```text
WBS-01 已完成目前階段的產品需求、功能規格與資訊架構驗收；後續 implementation work 應依 `docs/wbs-numbering-policy.md` 使用 canonical Master WBS，例如 WBS-02 Database & Persistence、WBS-03 Data Import Pipeline、WBS-04 Backend Core API、WBS-05 API Contract、WBS-06 Frontend System、WBS-07 Membership、WBS-08 Security/Privacy、WBS-09 AI/ML、WBS-11 Recommendation Records/Result Checking 或 WBS-13 Compliance Content 的 narrow vertical slice 接續。
```

## WBS-02: 資料庫設計與建置任務

### WBS-02.03 建立 Alembic Migration 與開獎資料持久化 Vertical Slice

Status: Partial

Goal-002 slice status:

- Slice 1 accepted as pure domain result-checking service only.
- Goal-002 is not fully complete yet.
- Local/test persistence is implemented in Slice 3.
- Local/test check-and-persist orchestration is implemented in Slice 4.
- Draft-only API contract and owner-boundary planning are implemented in Slice 5.
- Local/test owner-scoped `POST /api/recommendations/{recommendation_id}/check` is implemented in Slice 6.
- Local/test owner-scoped `GET /api/recommendations/{recommendation_id}/result` is implemented in Slice 7.
- Member integration, batch checking, notifications, automation, auth/RBAC hardening, frontend code, production release, and production DB writes remain deferred or pending explicit scope approval.
- Slice 2 implementation commit: `f37ae5d feat(domain): harden result checking validation`.
- Slice 3 implementation commit: `7da38e3 feat(db): add recommendation results persistence`.
- Slice 4 implementation commit: `d96a8dc feat(service): add recommendation result check-and-persist service`.
- Slice 6 implementation commit: `1dd2150 feat(api): add recommendation result checking endpoint`.
- Slice 7 implementation commit: `934e187 feat(api): add recommendation result read endpoint`.

Canonical mapping:

- WBS-02.01：資料模型。
- WBS-02.02：遊戲設定 seed data。
- WBS-02.03：migration 系統與初始 schema。
- WBS-02.05：資料完整性約束。
- WBS-04.03：歷史開獎服務。
- WBS-05.02 / WBS-05.03：開獎與統計 API。

已完成項目：

- 新增 SQLAlchemy 2.x persistence layer：
  - `apps/api/src/tjg_api/db/models.py`
  - `apps/api/src/tjg_api/db/session.py`
  - `apps/api/src/tjg_api/persistence/draw_repository.py`
- 新增 Alembic scaffold：
  - `apps/api/alembic.ini`
  - `apps/api/alembic/env.py`
  - `apps/api/alembic/script.py.mako`
  - `apps/api/alembic/versions/20260617_0001_initial_persistence.py`
- 建立初始 persistence schema：
  - `lottery_games`
  - `lottery_draws`
  - `draw_numbers`
- 建立資料完整性約束：
  - `lottery_games.code` unique。
  - `lottery_draws (game_id, draw_no)` unique。
  - `draw_numbers (draw_id, number_type, number_value)` unique。
  - `lottery_draws (game_id, draw_date)` index。
- 建立 idempotent seed / import boundary：
  - shared game rules seed。
  - development draw history fixture persist。
  - repeated import 不重複新增期別或號碼。
- 將 `GET /api/games/{code}/draws` 與 `GET /api/games/{code}/stats` 接上可注入 repository seam。
- 新增 opt-in backend switch：
  - `TJG_DRAW_HISTORY_BACKEND=fixture` by default。
  - `TJG_DRAW_HISTORY_BACKEND=database` 使用 DB-backed repository。
- 更新 migration dry-run：
  - `scripts/migration-dry-run.ps1` 現在會執行 Alembic SQL generation。

未包含項目：

- 尚未建立 users、recommendations、recommendation_results、import_jobs、model_versions、audit_logs 等後續 tables。
- 尚未建立官方資料下載或 scheduled sync。
- 尚未建立 auth / RBAC / member recommendation persistence。
- 尚未建立 production migration rollback runbook。

驗證指令：

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_persistence.py apps/api/tests/test_api.py -q
.\scripts\codex-check.ps1
```

目前結果：

```text
Targeted persistence/API tests: 24 passed
Full Codex check: passed; 49 Python tests, Alembic migration dry-run passed
Verification evidence: docs/verification/2026-06-17-persistence-alembic.md
```

## WBS-03 / WBS-09：官方資料導入與 ML 回測 Automation Baseline

### WBS-03.01 / WBS-03.02 / WBS-03.03 / WBS-03.06 + WBS-09.02 / WBS-09.05 / WBS-09.07 建立 Local Official Import 與 Backtesting Vertical Slice

Status: Partial

Canonical mapping:

- WBS-03.01：官方資料來源盤點。
- WBS-03.02：資料匯入格式、欄位 mapping、民國年轉西元年。
- WBS-03.03：single-file import、dry-run、報告、錯誤列、idempotent import。
- WBS-03.06：資料品質報告 baseline。
- WBS-04.02：backtesting domain service。
- WBS-09.02：walk-forward split baseline。
- WBS-09.05：uniform random baseline。
- WBS-09.07：模型評估 baseline。
- WBS-14.02 / WBS-14.07：資料匯入與安全測試。

已完成項目：

- 建立官方來源 registry：
  - `data/source-registry/official-lottery-sources.json`
- 建立官方資料導入 runbook：
  - `docs/data/official-import-pipeline.md`
- 建立官方開獎資料格式 v1：
  - `docs/data/official-draw-format-v1.md`
  - `taiwan-lottery-official-draws-v1`
- 建立 runtime format definition：
  - `OFFICIAL_DRAW_FORMAT`
  - `OfficialDrawFormatDefinition`
  - `OfficialColumnDefinition`
- 建立 local CSV importer：
  - `apps/api/src/tjg_api/domain/official_import.py`
- 支援三款 MVP 遊戲 mapping：
  - 大樂透：`lotto649`
  - 威力彩：`super-lotto638`
  - 今彩 539：`daily-cash`
- 支援日期格式：
  - 民國年：`113/01/09`、`113年1月9日`
  - 民國前綴：`民國113年1月9日`
  - 西元 ISO：`2024-01-09`
- 支援資料清洗：
  - UTF-8 BOM。
  - delimiter 後空白。
  - header 內空白。
  - 全形數字與全形標點。
  - `第...期` 期別 wrapper。
  - 數字千分位。
- 接受但忽略官方 metadata：
  - `銷售總額`
  - `銷售注數`
  - `總獎金`
- 建立 rejected-row report：
  - invalid range。
  - missing required column。
  - unsupported game。
  - duplicate `gameCode + drawNo`。
- 建立 import report provenance：
  - format version。
  - SHA-256 source checksum。
  - total / accepted / rejected row counts。
  - deferred data-quality checks。
- 建立 import job persistence：
  - `import_jobs`
  - `import_job_rows`
  - dry-run / persist mode。
  - started / finished timestamps。
  - accepted / rejected row audit。
  - 不保存 raw row payload。
- 接上既有 DB persistence boundary：
  - `persist_draw_history`
  - 重複匯入不重複新增。
- 建立 local import CLI：
  - `scripts/import-official-draws.ps1`
- 建立 walk-forward backtesting domain：
  - `apps/api/src/tjg_api/domain/backtesting.py`
- 建立 backtesting discipline 文件：
  - `docs/ml/backtesting-discipline.md`
- 建立 ML backtesting workspace placeholder：
  - `ml/backtesting/README.md`
- 建立 backtest CLI：
  - `scripts/run-backtest.ps1`
- 回測輸出固定包含：
  - `modelVersion`
  - `uniform-random` baseline。
  - 每期 target draw 的 `trainingDrawNos`。
  - strategy 與 baseline 命中數。
  - 不保證中獎 / 非投資報酬聲明。
- 新增測試：
  - `apps/api/tests/test_official_import.py`
  - `apps/api/tests/test_backtesting.py`
  - `apps/api/tests/fixtures/official-lottery-sample.csv`

未包含項目：

- 尚未啟用遠端官方下載。
- 尚未啟用排程同步。
- 尚未建立 XLSX parser。
- 尚未實作 missing period / future-date / yearly completeness data-quality checks；目前只在 quality report 中標示 deferred。
- 尚未建立 admin data import UI。
- 尚未建立 model version table 或 persisted backtest run table。
- 尚未建立完整 ML feature engineering / training pipeline。

驗證指令：

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_official_import.py apps/api/tests/test_backtesting.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_official_import.py apps/api/tests/test_persistence.py
.\scripts\import-official-draws.ps1 -Path apps\api\tests\fixtures\official-lottery-sample.csv
.\scripts\run-backtest.ps1 -GameCode lotto649
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
Targeted official import/backtesting tests: 7 passed
Targeted official import/persistence tests: 12 passed
Import CLI smoke: 3 accepted rows, 1 rejected row, persisted=false
Backtest CLI smoke: uniform-random baseline and trainingDrawNos returned
Full Codex check: passed; 71 Python tests, 88% total coverage, Alembic migration dry-run passed through 20260618_0003
Verification evidence: docs/verification/2026-06-17-official-format-normalization.md
Goal-001 verification evidence: docs/verification/2026-06-18-official-import-pipeline.md
```

## WBS-07：會員系統開發任務

### WBS-07.01 / WBS-07.02 / WBS-07.04 建立 Auth/RBAC 與會員推薦紀錄 Vertical Slice

Status: Partial

Canonical mapping:

- WBS-02.01：users / recommendations data model。
- WBS-02.03：auth and recommendation record migration。
- WBS-04.02：users、auth、recommendations domain services。
- WBS-05.04：recommendation API save/list。
- WBS-05.06：會員 API。
- WBS-07.01：會員註冊與年齡/條款同意。
- WBS-07.02：會員登入與 bearer token。
- WBS-07.04：會員推薦紀錄。
- WBS-08.02 / WBS-08.03：authentication and RBAC boundary。
- WBS-11.01 / WBS-11.02：recommendation save/list。
- WBS-14.01 / WBS-14.07：auth/member data tests and security scan。

已完成項目：

- 新增 auth domain：
  - PBKDF2-HMAC password hashing。
  - HMAC signed bearer token with expiration。
  - email normalization。
  - role validation。
- 新增 SQLAlchemy models：
  - `users`
  - `recommendations`
- 新增 Alembic migration：
  - `apps/api/alembic/versions/20260617_0002_auth_recommendation_records.py`
- 新增 member persistence repository：
  - register member。
  - authenticate member。
  - load current user by token subject。
  - save recommendation batch for authenticated member。
  - list current member recommendation records。
- 新增 API endpoints：
  - `POST /api/auth/register`
  - `POST /api/auth/login`
  - `GET /api/me`
  - `GET /api/recommendations/me`
- 更新 `POST /api/recommendations`：
  - guest requests remain one-time and unsaved。
  - requests with a valid bearer token save one record per generated recommendation item。
  - invalid bearer token returns 401 and is not silently downgraded to guest。
- 保存推薦紀錄時保留：
  - `strategy`
  - `modelVersion`
  - `targetDrawNo`
  - `mainNumbers`
  - `specialNumbers`
  - `score`
  - `explanation`
  - `disclaimer`
  - `disclaimerAccepted`
  - `feature_snapshot`
- 更新 shared TypeScript API contracts：
  - auth request/response。
  - user profile。
  - recommendation record response。

未包含項目：

- 尚未實作 OAuth / SSO。
- 尚未實作 email verification delivery。
- 尚未實作 refresh token、logout token revocation、password reset。
- 尚未實作 production rate limiting / abuse controls。
- 尚未實作 account deletion、data export、retention policy、full consent history。
- 尚未實作 admin UI 或 managed RBAC screens。
- 尚未實作 frontend member login/dashboard pages。

驗證指令：

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_auth_recommendations.py -q
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
Targeted auth/recommendation tests: 7 passed
Backend tests: 56 passed
Alembic migration dry-run: passed through 20260617_0002
Verification evidence: docs/verification/2026-06-17-auth-recommendation-records.md
```

## WBS-11：推薦紀錄、對獎與通知任務

### WBS-11.03 / WBS-04.05 建立推薦結果核對 Domain Service Vertical Slice

Status: Partial

Canonical mapping:

- WBS-04.02：result checking domain service。
- WBS-04.05：對獎服務。
- WBS-11.03：自動對獎 domain baseline。
- WBS-14.01 / WBS-14.07：domain tests and release checks。

已完成項目：

- 新增 deterministic result-checking domain：
  - `apps/api/src/tjg_api/domain/result_checking.py`
- 新增明名純 domain service：
  - `ResultCheckingService`
  - 保留既有 `check_selection_against_draw` 函式相容。
- 建立獎等資料結構：
  - `PrizeTier`
  - `ResultCheck`
  - `validation_warnings`
- 支援三款 MVP 遊戲對獎：
  - 大樂透：頭獎、貳獎、參獎、肆獎、伍獎、陸獎、柒獎、普獎。
  - 威力彩：頭獎、貳獎、參獎、肆獎、伍獎、陸獎、柒獎、捌獎、玖獎、普獎。
  - 今彩 539：頭獎、貳獎、參獎、肆獎。
- 大樂透特別號依玩家 6 個選號是否包含當期特別號計算。
- 威力彩第二區依玩家第二區選號與開獎第二區比對。
- 今彩 539 依主號命中數給固定獎等。
- 對獎前先走既有 game rule validation：
  - 選號數量。
  - 號碼範圍。
  - 不可重複。
  - 特別號 / 第二區規則。
  - draw game mismatch。
- 回傳非保證與官方公告優先聲明。
- Goal-002 TDD 補強測試：
  - 大樂透 0 命中無獎。
  - 大樂透號碼順序不影響命中數、匹配號碼與獎等。
  - 今彩 539 的 0/1 命中無獎。
  - 推薦或選號超出遊戲範圍時拒絕。
- Goal-002 Slice 2 edge-case 補強：
  - unsupported game code 需包成 `ResultCheckingValidationError`。
  - duplicate recommendation numbers 需拒絕。
  - duplicate draw numbers 需拒絕。
  - invalid special number 需拒絕。
  - invalid second-area number 需拒絕。
  - cross-game draw / recommendation mismatch 需拒絕。
- 完成 `recommendation_results` schema assessment；目前 planning schema 缺少 `game_code`、`is_winning`、`result_source`、matched-number snapshots、model-version / audit context，因此本切片未套用 migration。
- Goal-002 Slice 3 新增 local/test `recommendation_results` persistence vertical slice：
  - Alembic revision `20260618_0004_recommendation_results`。
  - ORM model `RecommendationResultModel`。
  - Repository `RecommendationResultsRepository`。
  - 支援 create、get by id、list by `recommendation_id`、get by `recommendation_id + draw_id`。
  - 保存 `game_code`、`main_hit_count`、`special_hit_count`、`special_hit`、`second_area_hit`、`prize_tier`、`is_winning`、matched-number snapshots、`result_source`、`checked_at`、`created_at`。
  - 以 unique `(recommendation_id, draw_id)` 與 repository pre-check 防止重複對獎結果。
- Goal-002 Slice 4 新增 local/test check-and-persist orchestration：
  - Service `RecommendationResultCheckingService`。
  - 使用 `ResultCheckingService` 計算 `ResultCheck`。
  - 使用 `RecommendationResultsRepository` 寫入本地/test persistence。
  - 不新增 API route、auth/RBAC、member UI、batch checking、notifications、automation、frontend code 或 migration。
- Goal-002 Slice 5 新增 draft-only API contract 與 owner-boundary planning：
  - API contract `docs/api/recommendation-result-checking-api-contract.md`。
  - Owner-boundary test plan `docs/security/recommendation-result-owner-boundary-test-plan.md`。
  - Auth/RBAC readiness assessment `docs/security/auth-rbac-readiness-for-result-checking.md`。
  - 不新增 API route、Pydantic schema、shared TypeScript contract、auth/RBAC implementation、member UI、batch checking、notifications、automation、frontend code、migration 或 production DB write。
- Goal-002 Slice 6 新增 local/test owner-scoped API vertical slice：
  - Strategy brief `docs/goals/goal-002-recommendation-result-checking/slice-6-owner-boundary-api-strategy-brief.md`。
  - API tests `apps/api/tests/test_recommendation_result_checking_api.py`。
  - Endpoint `POST /api/recommendations/{recommendation_id}/check`。
  - Pydantic request / response schemas。
  - Shared TypeScript request / response schemas。
  - Owner-boundary lookup 以 `(recommendation_id, current_user.id)` 執行，cross-user direct ID 回傳 generic `404`。
  - 支援 `drawId` 或 `drawNo` draw selector，reject wrong-game draw、future draw、duplicate result、unsupported `gameCode` 與 number override payload。
  - 不新增 `GET /api/recommendations/{recommendation_id}/result`、member UI、batch checking、notifications、auth/RBAC hardening、frontend code、migration 或 production DB write。
- Goal-002 Slice 7 新增 local/test read-result API vertical slice：
  - Strategy brief `docs/goals/goal-002-recommendation-result-checking/slice-7-read-result-api-strategy-brief.md`。
  - API tests `apps/api/tests/test_recommendation_result_checking_api.py`。
  - Endpoint `GET /api/recommendations/{recommendation_id}/result`。
  - Owner-boundary lookup 以 `(recommendation_id, current_user.id)` 執行，cross-user direct ID 回傳 generic `404`。
  - `drawId` 或 `drawNo` 必填；若兩者同時提供，必須指向同一 draw。
  - GET 只讀 persisted result，不重新對獎、不建立 result、不修改既有 result、不發通知、不呼叫 external tools。
  - Duplicate `POST /check` 維持 `409 Conflict`；owner 可用 `GET /result` 讀回已存在結果。
  - 不新增 member UI、batch checking、notifications、auth/RBAC hardening、frontend code、migration 或 production DB write。
- Goal-002 Slice 8 新增 API polish / error contract hardening / Goal-003 readiness gate：
  - Strategy brief `docs/goals/goal-002-recommendation-result-checking/slice-8-api-polish-readiness-strategy-brief.md`。
  - API error contract regression tests 擴充於 `apps/api/tests/test_recommendation_result_checking_api.py`。
  - Shared TypeScript 新增 `ApiValidationErrorDetail` / `ApiValidationErrorResponse`，以表示 FastAPI/Pydantic validation error shape。
  - API contract 更新於 `docs/api/recommendation-result-checking-api-contract.md`。
  - Goal-003 readiness gate 建立於 `docs/goals/goal-003-frontend-read-only-dashboard/readiness-from-goal-002.md`。
  - 未修改 route implementation；POST /check、GET /result、duplicate 409、generic cross-user 404 均維持不變。
  - 不新增 frontend code、member UI、batch checking、notifications、auth/RBAC hardening、migration、automation、external tools 或 production DB write。
- 新增 result-checking 文件：
  - `docs/domain-result-checking.md`
  - `docs/domain/result-checking-rules.md`
  - `docs/domain/recommendation-results-schema-assessment.md`
  - `docs/goals/goal-002-recommendation-result-checking/slice-2-persistence-strategy-brief.md`
  - `docs/goals/goal-002-recommendation-result-checking/slice-3-persistence-vertical-slice-strategy-brief.md`
  - `docs/goals/goal-002-recommendation-result-checking/slice-4-check-and-persist-strategy-brief.md`
  - `docs/goals/goal-002-recommendation-result-checking/slice-5-api-contract-owner-boundary-strategy-brief.md`
  - `docs/goals/goal-002-recommendation-result-checking/slice-6-owner-boundary-api-strategy-brief.md`
  - `docs/goals/goal-002-recommendation-result-checking/slice-7-read-result-api-strategy-brief.md`
  - `docs/goals/goal-002-recommendation-result-checking/slice-8-api-polish-readiness-strategy-brief.md`
  - `docs/goals/goal-003-frontend-read-only-dashboard/readiness-from-goal-002.md`
  - `docs/api/recommendation-result-checking-api-contract.md`
  - `docs/security/recommendation-result-owner-boundary-test-plan.md`
  - `docs/security/auth-rbac-readiness-for-result-checking.md`
- 新增 task memory：
  - `.agents/memory/tasks/phase-1-result-checking.md`
- 新增 verification evidence：
  - `docs/verification/2026-06-17-result-checking-domain.md`
  - `docs/verification/goal-002-result-checking.md`
- 新增測試：
  - `apps/api/tests/test_result_checking.py`
  - `apps/api/tests/test_recommendation_results_persistence.py`
  - `apps/api/tests/test_recommendation_result_checking_service.py`
  - `apps/api/tests/test_recommendation_result_checking_api.py`

未包含項目：

- 尚未將 result-checking API 升級為 production release。
- 尚未批次掃描會員推薦紀錄。
- 尚未建立通知流程。
- 尚未將 `recommendation_results` migration 套用到 production DB。
- 尚未建立 member result UI。
- 尚未新增 production auth/RBAC hardening、rate limiting 或 audit logging。
- 尚未處理促銷加碼獎、樂合彩、稅務、實際獎金分配或兌獎流程。

驗證指令：

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_result_checking.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_results_persistence.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_result_checking_service.py -q
.\.venv\Scripts\python -m pytest apps/api/tests/test_recommendation_result_checking_api.py -q
npm run typecheck:shared
git diff --check
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
Targeted result-checking tests: 12 passed
Targeted recommendation-result persistence tests: 5 passed
Targeted recommendation-result orchestration tests: 8 passed
Targeted recommendation-result API tests: 29 passed
Shared TypeScript typecheck: passed
Slice 8 documentation validation: git diff --check passed
Full Codex check: passed; 120 Python tests, 89% total coverage, FastAPI route coverage 89%, result-checking domain coverage 95%, recommendation-results repository coverage 85%, Alembic migration dry-run passed through 20260618_0004_recommendation_results
Verification evidence: docs/verification/goal-002-result-checking.md
```

## Legacy Execution WBS-02: Backend API Vertical Slice

Status: Historical execution log only

Numbering note:

- 本節的 `WBS-02.x` 是早期 repo execution ID，不是 canonical Master WBS。
- Canonical Master `WBS-02` 現在固定表示 Database & Persistence。
- 新的 Backend API vertical slices 應使用 Master `WBS-04.x`，若涉及 API contract 則同時標註 `WBS-05.x`。
- Legacy mapping 見 `docs/wbs-numbering-policy.md`。

### WBS-02.01 建立 FastAPI 遊戲規則 Vertical Slice

Status: Done

已完成項目：

- 建立 `apps/api` FastAPI package。
- 建立三款 MVP 遊戲規則設定：
  - `lotto649`：大樂透
  - `super-lotto638`：威力彩
  - `daily-cash`：今彩 539
- 建立遊戲規則驗證：
  - 主號數量檢查
  - 號碼範圍檢查
  - 重複號碼檢查
  - 大樂透特別號不可作為玩家選號
  - 威力彩第二區必填
  - 大樂透開獎特別號不可與主號重複
- 建立 API endpoints：
  - `GET /health`
  - `GET /api/games`
  - `GET /api/games/{code}`
  - `POST /api/games/{code}/validate-selection`
- 建立 pytest 測試，覆蓋 domain validation 與 API 行為。

驗證指令：

```powershell
.\.venv\Scripts\python -m pytest apps/api
```

目前結果：

```text
16 passed
```

### WBS-02.02 建立開獎歷史查詢 Vertical Slice

Status: Done

已完成項目：

- 建立開獎歷史 development fixture：
  - `apps/api/src/tjg_api/fixtures/draw-history.json`
- 建立 draw history domain importer：
  - `apps/api/src/tjg_api/domain/draw_history.py`
- 匯入時套用既有遊戲規則驗證：
  - 主號數量。
  - 主號範圍。
  - 主號不可重複。
  - 特別號 / 第二區數量、範圍與重疊規則。
- 建立 fixture-backed 查詢 endpoint：
  - `GET /api/games/{code}/draws`
- 支援 query parameters：
  - `drawNo`
  - `dateFrom`
  - `dateTo`
  - `limit`
- 建立 importer 與 API 測試：
  - `apps/api/tests/test_draw_history.py`
  - `apps/api/tests/test_api.py`
- 更新 shared TypeScript API schema：
  - `packages/shared/src/api-schemas.ts`
- 更新 API contract 與 API README。

驗證指令：

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
backend lint: passed
Python type check: passed
TypeScript type check: passed
Python tests: 25 passed
migration dry-run: passed for current stage
security scan: passed
dependency vulnerability scan: passed; no known vulnerabilities as of 2026-06-17
```

### WBS-02.03 建立開獎統計查詢 Vertical Slice

Status: Done

已完成項目：

- 建立 draw statistics domain：
  - `apps/api/src/tjg_api/domain/draw_stats.py`
- 直接使用現有 fixture-backed draw repository。
- 建立統計內容：
  - 熱門號 `hotNumbers`
  - 冷門號 `coldNumbers`
  - 全號碼頻率 `frequencies`
  - 遺漏期數 `missingPeriods`
- 支援各遊戲 number pool：
  - 大樂透主號與特別號。
  - 威力彩第一區與第二區。
  - 今彩 539 主號。
- 建立 fixture-backed 統計 endpoint：
  - `GET /api/games/{code}/stats`
- 支援 query parameters：
  - `dateFrom`
  - `dateTo`
  - `limit`
  - `top`
- 回應固定包含非預測聲明，避免將歷史統計解讀為保證或預測。
- 建立 domain 與 API 測試：
  - `apps/api/tests/test_draw_stats.py`
  - `apps/api/tests/test_api.py`
- 更新 shared TypeScript API schema：
  - `packages/shared/src/api-schemas.ts`
- 更新 API contract、API README、README 與 project state。

驗證指令：

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
backend lint: passed
Python type check: passed
TypeScript type check: passed
Python tests: 34 passed
migration dry-run: passed for current stage
security scan: passed
dependency vulnerability scan: passed; no known vulnerabilities as of 2026-06-17
```

### WBS-02.04 建立最小推薦產生 Vertical Slice

Status: Done

已完成項目：

- 建立 rule-based recommendation domain：
  - `apps/api/src/tjg_api/domain/recommendations.py`
- 建立 deterministic `balanced` strategy：
  - 使用 fixture-backed draw statistics。
  - 混合高頻與低頻號碼。
  - 不使用隨機輸出，便於測試與審計。
- 強制推薦請求必須接受風險聲明：
  - `disclaimerAccepted: true`
- 建立模型版本：
  - `rules-v0.1.0`
- 建立 recommendation endpoint：
  - `POST /api/recommendations`
- 回應包含：
  - `mainNumbers`
  - `specialNumbers`
  - `score`
  - `explanation`
  - `modelVersion`
  - `disclaimer`
- 建立 domain 與 API 測試：
  - `apps/api/tests/test_recommendations.py`
  - `apps/api/tests/test_api.py`
- 更新 shared TypeScript API schema：
  - `packages/shared/src/api-schemas.ts`
- 更新 API contract、API README、README 與 project state。

驗證指令：

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
backend lint: passed
Python type check: passed
TypeScript type check: passed
Python tests: 43 passed
migration dry-run: passed for current stage
security scan: passed
dependency vulnerability scan: passed; no known vulnerabilities as of 2026-06-17
```

## WBS-06：前端系統開發任務

### WBS-06.01 建立 Next.js / React Frontend Skeleton

Status: Done

已完成項目：

- 建立 `apps/web` workspace package：
  - Next.js 16 App Router。
  - React 19。
  - TypeScript。
  - Tailwind CSS 4。
  - ESLint frontend lint。
- 建立 frontend app shell：
  - `apps/web/app/layout.tsx`
  - `apps/web/app/page.tsx`
  - `apps/web/app/loading.tsx`
  - `apps/web/app/error.tsx`
  - `apps/web/app/not-found.tsx`
  - `apps/web/app/globals.css`
- 建立 MVP home dashboard：
  - 支援遊戲入口：大樂透、威力彩、今彩 539。
  - 歷史、分析、推薦、管理導覽。
  - 本機 API base URL 狀態區。
  - number-ball 視覺元件基礎。
  - 必要非保證、非投資、非代購、18+ 與量力而為提醒。
- 建立 frontend API client helper：
  - `apps/web/src/lib/env.ts`
  - `apps/web/src/lib/api-client.ts`
- 修正 frontend lint wrapper：
  - `scripts/frontend-lint.mjs` 改為在 `apps/web` cwd 執行 `npm run lint`，避免 Windows path with spaces 與 `--prefix` 交互問題。
- 更新 npm workspace lockfile：
  - 新增 Next.js / React / Tailwind / ESLint dependencies。
  - 釘定 ESLint 9.39.4，避免 ESLint 10 與 Next / React lint plugin 相容性問題。
  - 使用 Next lockfile patch 補齊 SWC optional dependency metadata，消除 build warning。
- 更新 README、Project State、Master WBS、monorepo architecture、project skill profile 與 memory。

驗證指令：

```powershell
npm run lint:frontend
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
frontend lint: passed
frontend TypeScript type check: passed
frontend Next.js build: passed
backend lint: passed
Python type check: passed
TypeScript workspace type check: passed
Python tests: 43 passed
migration dry-run: passed for current stage
security scan: passed
dependency vulnerability scan: passed at high threshold; npm audit reports 2 moderate advisories in Next/PostCSS and recommends a breaking downgrade, so this remains a tracked residual risk
```

### WBS-06.01 / WBS-06.03 建立首頁 Games + Stats API 可視化切片

Status: Partial

Canonical mapping:

- WBS-06.01：既有 Next.js scaffold、API client、responsive home shell 的延伸。
- WBS-06.03：首頁開發的第一個 API-backed vertical slice。
- WBS-05.01 / WBS-05.03：frontend consumes existing Games and Stats API contracts。
- WBS-10.01 / WBS-10.02：首頁呈現熱門號、冷門號、頻率與資料覆蓋狀態。
- WBS-13.01 / WBS-13.02：保留非保證、不代購、不代表官方與 18+ 負責任提醒。
- WBS-14.03 / WBS-14.04：frontend unit/E2E tests remain pending。

已完成項目：

- 將首頁改為 server-rendered API-backed dashboard：
  - `GET /api/games`
  - `GET /api/games/{code}/stats?limit=30&top=6`
- 為三款 MVP 遊戲顯示：
  - 遊戲名稱與 code。
  - 開獎頻率提示。
  - 資料期數。
  - 最新期別與日期。
  - 主號範圍與選號數。
  - 熱門號、冷門號、頻率排行。
  - 威力彩第二區等 secondary pool 熱門號。
- 新增 API unavailable fallback：
  - API 無回應時使用 shared game config 保留遊戲規則展示。
  - 不顯示過期統計資料。
  - card-level stats failure shows empty/error state。
- 更新首頁資料視覺化樣式：
  - API status panel。
  - stats strip。
  - hot/cold number rank。
  - frequency bars。
  - secondary pool display。
  - desktop/mobile responsive layout。
- 收斂首頁文案：
  - 不把歷史統計描述為預測。
  - 不使用保證中獎、投資報酬、官方背書或代購語氣。
  - 保留非保證、不販售、不代購、18+ 與量力而為提醒。
- 更新 README、Project State、Master WBS、memory and verification evidence。

未包含項目：

- 尚未建立 dedicated game detail page。
- 尚未建立 dedicated draw history query page。
- 尚未建立 dedicated trend analytics page。
- 尚未建立 chart library integration、query cache、frontend unit tests or E2E tests。

驗證指令：

```powershell
npm run typecheck -w @taiwan-jackpot-genius/web
npm run lint -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
frontend TypeScript type check: passed
frontend lint: passed
frontend Next.js build: passed
Browser verification: desktop/mobile homepage content, responsive width, non-guarantee copy, and console checks passed through Chrome DevTools Protocol
Full Codex check: passed; 66 backend tests, 86% total coverage, Alembic migration dry-run passed
```

### WBS-06.03 / Goal-003 Slice 1 建立 Read-only Dashboard App Shell

Status: Partial

Canonical mapping:

- WBS-05.01 / WBS-05.02 / WBS-05.03：frontend consumes existing public read-only Games/Stats API contracts.
- WBS-06.01：existing Next.js frontend scaffold and app shell refinement.
- WBS-06.03：public homepage read-only dashboard app shell.
- WBS-10.01 / WBS-10.03：basic stats presentation, hot/cold numbers, frequency, and missing-period display.
- WBS-13.01 / WBS-13.05：non-guarantee, no-ticket-sale, no-ticket-agency, no-official-affiliation, 18+ and responsible-gaming copy.
- WBS-14.03 / WBS-14.04：browser verification recorded; frontend unit/E2E tests remain pending.

已完成項目：

- 建立 Goal-003 Slice 1 strategy brief：
  - `docs/goals/goal-003-frontend-read-only-dashboard/slice-1-app-shell-strategy-brief.md`
- 建立 frontend app-shell assessment：
  - `docs/frontend/frontend-app-shell-assessment.md`
- 建立 read-only dashboard API consumption plan：
  - `docs/frontend/read-only-dashboard-api-consumption-plan.md`
- 將公開首頁定位為 read-only dashboard shell：
  - 支援遊戲。
  - 最新資料日。
  - 熱門號、冷門號、頻率、遺漏期數。
  - 資料服務狀態。
  - 資料範圍與後續頁面提示。
- 公開導覽改為 read-only anchors：
  - 總覽。
  - 遊戲。
  - 資料。
  - 提醒。
- 新增 read-only API helper：
  - `apps/web/src/lib/read-only-api.ts`
  - allowed helpers: `getReadOnlyGames`, `getReadOnlyGameStats`, future `getReadOnlyGameDraws`。
  - 不暴露 bearer token、owner-scoped result-checking、member、admin、import、scheduler、notification 或 mutation endpoints。
- 前端 API client error payload 支援 FastAPI validation error response。
- 收斂產品文案：
  - UI 不顯示 `GET /api/...`、`mutation API`、`owner-scoped` 或 `API Base URL`。
  - 保留「推薦與統計僅供資料分析與娛樂參考，不保證中獎」概念。
- 修正 390px mobile viewport 的導覽與段落 wrapping。

未包含項目：

- 尚未建立 dedicated game detail page。
- 尚未建立 dedicated draw-history query page。
- 尚未建立 dedicated trend/statistics page。
- 尚未建立 frontend unit tests or E2E tests。
- 尚未新增 charting dependency。
- 尚未新增 member result UI、notifications、ML ranker UI、admin/import/scheduler UI。
- 尚未修改 backend result-checking logic、recommendation generator、migration、production DB、deployment 或 external tools。

驗證指令：

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
git diff --check
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
Shared TypeScript typecheck: passed
Frontend lint: passed
Frontend TypeScript type check: passed
Frontend Next.js build: passed
Browser verification: passed through production next start + Chrome DevTools Protocol; desktop and 390px mobile viewport had no horizontal overflow
Full Codex check: passed; 120 Python tests, 89% total coverage, Alembic migration dry-run passed through 20260618_0004_recommendation_results
Residual risk: existing moderate Next/PostCSS advisory GHSA-qx2v-qp2m-jg93 remains advisory under current high-severity gate; breaking forced fix not applied
Verification evidence: docs/verification/goal-003-frontend-read-only-dashboard.md
```

### WBS-06.03 / Goal-003 Slice 2 建立 Read-only Dashboard Data Integration + UI States

Status: Partial

Canonical mapping:

- WBS-05.01 / WBS-05.02 / WBS-05.03：frontend consumes existing public read-only Games / Stats / Draws API contracts.
- WBS-06.01：existing Next.js frontend scaffold and homepage data integration.
- WBS-06.03：public homepage read-only dashboard data states.
- WBS-10.01 / WBS-10.03：basic stats presentation, latest draw summaries, hot/cold numbers, frequency, and missing-period display.
- WBS-13.01 / WBS-13.05：non-guarantee, no-ticket-sale, no-ticket-agency, no-official-affiliation, 18+ and responsible-gaming copy.
- WBS-14.03 / WBS-14.04：frontend lint/type/build and browser CDP verification recorded; frontend unit/E2E tests remain pending.

已完成項目：

- 建立 Goal-003 Slice 2 strategy brief：
  - `docs/goals/goal-003-frontend-read-only-dashboard/slice-2-data-integration-strategy-brief.md`
- 新增 dashboard data adapter：
  - `apps/web/src/lib/dashboard-data.ts`
- 公開首頁透過 view model adapter 讀取：
  - `GET /api/games`
  - `GET /api/games/{code}/stats?limit=30&top=6`
  - `GET /api/games/{code}/draws?limit=1`
- 更新首頁資料區塊：
  - overview stats。
  - latest draw summaries。
  - supported game cards。
  - hot/cold numbers。
  - frequency bars。
  - missing periods。
  - state panels。
- 補齊資料狀態：
  - route loading。
  - ready。
  - partial。
  - empty。
  - error。
  - fallback。
- 更新 read-only dashboard API consumption plan。
- 更新 frontend app-shell assessment、Project State、Master WBS、Roadmap、Task Memory 和 verification evidence。

未包含項目：

- 尚未建立 dedicated game detail page。
- 尚未建立 dedicated draw-history query page。
- 尚未建立 dedicated trend/statistics page。
- 尚未建立 frontend unit tests or E2E tests。
- 尚未新增 charting dependency。
- 尚未新增 member result UI、notifications、ML ranker UI、admin/import/scheduler UI。
- 尚未修改 backend route、backend behavior、recommendation generator、migration、production DB、deployment 或 external tools。

驗證指令：

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
git diff --check
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
Shared TypeScript typecheck: passed
Frontend lint: passed
Frontend TypeScript type check: passed
Frontend Next.js build: passed
Browser CDP verification: passed through production next start; desktop and 390px mobile viewport had no horizontal overflow, required dashboard sections rendered, compliance copy visible, and 3 latest draw cards / 3 game cards present
Full Codex check: passed; 120 Python tests, 89% total coverage, Alembic migration dry-run passed through 20260618_0004_recommendation_results
Rubric Judge: Pass using docs/agent/rubrics/frontend-ui-rubric.md
Verification evidence: docs/verification/goal-003-frontend-read-only-dashboard.md
```

### WBS-06.04 / Goal-003 Slice 3 建立 Read-only Game Detail / Draw History Route

Status: Partial

Canonical mapping:

- WBS-05.01 / WBS-05.02 / WBS-05.03：frontend consumes existing public read-only Games / Draws / Stats API contracts。
- WBS-06.01：existing Next.js frontend scaffold and route loading。
- WBS-06.03：homepage game cards link to read-only detail routes。
- WBS-06.04：first public game detail page vertical slice。
- WBS-06.05：recent draw history is shown as a read-only table; dedicated query/search page remains pending。
- WBS-06.07 / WBS-10.01 / WBS-10.03：basic aggregate stats and trend summary are shown; richer charts remain pending。
- WBS-13.01 / WBS-13.05：non-guarantee, no-ticket-sale, no-ticket-agency, no-official-affiliation, 18+ and responsible-gaming copy。
- WBS-14.03 / WBS-14.04：frontend lint/type/build and browser CDP verification recorded; frontend unit/E2E tests remain pending。

已完成項目：

- 建立 Goal-003 Slice 3 strategy brief：
  - `docs/goals/goal-003-frontend-read-only-dashboard/slice-3-game-detail-draw-history-strategy-brief.md`
- 新增 game detail data adapter：
  - `apps/web/src/lib/game-detail-data.ts`
- 新增 public read-only dynamic route：
  - `apps/web/app/games/[code]/page.tsx`
  - `apps/web/app/games/[code]/loading.tsx`
- 支援 route-code mapping：
  - `/games/lotto649`：大樂透。
  - `/games/super-lotto638`：威力彩。
  - `/games/daily-cash`：今彩 539。
- 未知 game code 使用 safe global not-found。
- 更新 read-only API helper：
  - `getReadOnlyGame`
  - existing `getReadOnlyGameDraws`
  - existing `getReadOnlyGameStats`
- Game detail page 讀取：
  - `GET /api/games/{code}`
  - `GET /api/games/{code}/draws?limit=20`
  - `GET /api/games/{code}/stats?limit=60&top=8`
- Game detail page 顯示：
  - game display name。
  - game rule summary。
  - latest draw summary。
  - recent draw history table。
  - hot/cold/frequency/missing-period trend summary。
  - route/page/widget ready, partial, empty, error, fallback states。
- Homepage game cards link to the detail route。
- 更新 read-only dashboard API consumption plan、Goal Contract、Project State、Master WBS、Roadmap、Task Memory 和 verification evidence。

未包含項目：

- 尚未建立 dedicated draw-history query/search page。
- 尚未建立 richer trend/statistics exploration page。
- 尚未建立 frontend unit tests or E2E tests。
- 尚未新增 charting dependency。
- 尚未新增 member result UI、notifications、ML ranker UI、admin/import/scheduler UI。
- 尚未修改 backend route、backend behavior、recommendation generator、migration、production DB、deployment 或 external tools。

驗證指令：

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
Shared TypeScript typecheck: passed
Frontend lint: passed
Frontend TypeScript type check: passed
Frontend Next.js build: passed
Browser CDP verification: passed through production next start; homepage desktop/mobile, three game detail routes desktop/mobile, and unknown game route mobile had no horizontal overflow; required game detail sections rendered; compliance copy visible on known routes
Full Codex check: passed; 120 backend tests, 89% total coverage, Alembic migration dry-run passed through 20260618_0004_recommendation_results, Bandit and pip-audit passed, npm audit high-severity gate completed with existing moderate PostCSS advisory tracked as residual risk
Rubric Judge: Pass using docs/agent/rubrics/frontend-ui-rubric.md
Verification evidence: docs/verification/goal-003-frontend-read-only-dashboard.md
```

### WBS-14.03 / WBS-14.04 / Goal-003 Slice 4 建立 Frontend Smoke / E2E Route Regression

Status: Partial

Canonical mapping:

- WBS-06.01：existing Next.js frontend scaffold and package scripts。
- WBS-06.03 / WBS-06.04：homepage and game detail routes receive regression coverage。
- WBS-13.01 / WBS-13.05：non-guarantee, no-ticket-sale, no-ticket-agency, no-official-affiliation, 18+ and responsible-gaming copy are asserted。
- WBS-14.03：first frontend route smoke tests。
- WBS-14.04：first explicit local E2E route smoke command。
- WBS-16.02 / WBS-16.04：verification evidence and residual-risk tracking。

已完成項目：

- 建立 Goal-003 Slice 4 strategy brief：
  - `docs/goals/goal-003-frontend-read-only-dashboard/slice-4-frontend-smoke-e2e-strategy-brief.md`
- 建立 frontend smoke test harness assessment：
  - `docs/frontend/frontend-smoke-test-harness-assessment.md`
- 新增最小 Playwright harness：
  - `apps/web/playwright.config.ts`
  - `apps/web/e2e/read-only-dashboard.spec.ts`
- 新增 explicit E2E scripts：
  - `npm run test:e2e -w @taiwan-jackpot-genius/web`
  - `npm run test:e2e:web`
- Smoke coverage 包含：
  - `/`
  - `/games/lotto649`
  - `/games/super-lotto638`
  - `/games/daily-cash`
  - `/games/not-a-game`
  - desktop/mobile no-horizontal-overflow
  - disclaimer / 18+ / responsible-gaming copy
  - forbidden wording absence
  - accessible game-detail links
  - visible ready/partial/empty/error/fallback state text
  - stack-trace absence
- `.gitignore` 排除 Playwright local output。
- 更新 Goal Contract、frontend docs、Project State、Master WBS、Roadmap、Task Memory 和 verification evidence。

未包含項目：

- 尚未建立 frontend unit/component tests。
- 尚未將 E2E 納入 GitHub Actions。
- 尚未將 E2E 納入 `.\scripts\codex-check.ps1`。
- 尚未建立 dedicated draw-history query/search page。
- 尚未建立 richer trend/statistics exploration page。
- 尚未新增 charting dependency。
- 尚未新增 member result UI、notifications、ML ranker UI、admin/import/scheduler UI。
- 尚未修改 backend route、backend behavior、recommendation generator、migration、production DB、deployment 或 external product tools。

驗證指令：

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
Shared TypeScript typecheck: passed
Frontend lint: passed
Frontend TypeScript type check: passed
Frontend Next.js build: passed
Playwright E2E: passed; 7 tests covered homepage, three game detail routes, unknown game route, desktop/mobile overflow, compliance copy, forbidden wording, visible states, and stack-trace absence
Full Codex check: passed; 120 backend tests, 89% total coverage, Alembic migration dry-run passed through 20260618_0004_recommendation_results, Bandit and pip-audit passed, npm audit high-severity gate completed with existing moderate PostCSS advisory tracked as residual risk
Rubric Judge: Pass using docs/agent/rubrics/frontend-ui-rubric.md
Verification evidence: docs/verification/goal-003-frontend-read-only-dashboard.md
```

### WBS-06.04 / WBS-06.05 / WBS-06.07 / WBS-10.03 / WBS-14.03 / Goal-003 Slice 5 建立 Game Detail Draw History Controls + Trend Refinement

Status: Partial

Canonical mapping:

- WBS-05.02：frontend consumes existing public draw-history API `limit` query only。
- WBS-06.04：game detail route refinement。
- WBS-06.05：draw-history display controls inside game detail route；dedicated query/search page remains pending。
- WBS-06.07 / WBS-10.03：aggregate trend/stat wording refinement；dedicated trend/statistics exploration page remains pending。
- WBS-13.01 / WBS-13.05：non-guarantee and historical-only lottery copy。
- WBS-14.03 / WBS-14.04：Playwright route smoke coverage extended。

已完成項目：

- 建立 Goal-003 Slice 5 strategy brief：
  - `docs/goals/goal-003-frontend-read-only-dashboard/slice-5-draw-history-trend-refinement-strategy-brief.md`
- 新增 game detail URL query validation：
  - `drawLimit=10|20|50`，default `20`。
  - `historyView=detailed|compact`，default `detailed`。
- Game detail page 依 validated `drawLimit` 讀取：
  - `GET /api/games/{code}/draws?limit=...`
- 新增 draw-history controls：
  - 10 / 20 / 50 期。
  - 詳細模式 / 精簡模式。
- 新增 compact draw-history list mode，使用同一批已載入 draw rows。
- Refine trend/stat copy：
  - `歷史頻率統計`
  - `遺漏期數觀察`
  - `歷史高頻號`
  - `歷史低頻號`
  - `最近 60 期`
- Invalid query params fall back to safe defaults without crashing。
- Playwright smoke coverage 擴充到：
  - draw-history controls on all known game detail routes。
  - count/mode change behavior。
  - invalid query fallback。
  - mobile control usability。
  - trend labels。
  - no horizontal overflow。
- 更新 API consumption plan、frontend smoke assessment、Project State、Master WBS、Roadmap、Task Memory 和 verification evidence。

未包含項目：

- 尚未建立 dedicated draw-history query/search page。
- 尚未建立 draw-number lookup UI。
- 尚未建立 date-range filtering UI。
- 尚未建立 dedicated trend/statistics exploration page。
- 尚未新增 charting dependency。
- 尚未建立 frontend unit/component tests。
- 尚未將 E2E 納入 CI 或 `.\scripts\codex-check.ps1`。
- 尚未新增 member result UI、notifications、ML ranker UI、admin/import/scheduler UI。
- 尚未修改 backend route、backend behavior、migration、production DB、deployment 或 external product tools。

驗證指令：

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
Shared TypeScript typecheck: passed
Frontend lint: passed
Frontend TypeScript type check: passed
Frontend Next.js build: passed
Playwright E2E: passed; 10 tests covered homepage, three game detail routes, draw-history controls, count/mode changes, invalid query fallback, mobile control usability, unknown game route, desktop/mobile overflow, compliance copy, forbidden wording, visible states, and stack-trace absence
Full Codex check: passed; 120 backend tests, 89% total coverage, Alembic migration dry-run passed through 20260618_0004_recommendation_results, Bandit and pip-audit passed, npm audit high-severity gate completed with existing moderate PostCSS advisory tracked as residual risk
Verification evidence: docs/verification/goal-003-frontend-read-only-dashboard.md
```

### WBS-06.04 / WBS-06.07 / WBS-10.03 / WBS-14.03 / Goal-003 Slice 6 建立 Lightweight Trend Visualization

Status: Partial

Canonical mapping:

- WBS-06.02：frontend design-system components for trend stats, number badges, and states。
- WBS-06.04：game detail route trend section refinement。
- WBS-06.07：aggregate historical trend visualization inside game detail route；dedicated trend page remains pending。
- WBS-10.03：lightweight no-dependency visualization components。
- WBS-14.03 / WBS-14.04：Playwright route smoke coverage for trend visualization labels and mobile no-overflow。

已完成項目：

- 建立 Goal-003 Slice 6 strategy brief：
  - `docs/goals/goal-003-frontend-read-only-dashboard/slice-6-trend-visualization-strategy-brief.md`
- 新增 reusable game detail trend components：
  - `apps/web/src/components/game-detail/TrendSummaryCards.tsx`
  - `apps/web/src/components/game-detail/StatWindowLabel.tsx`
  - `apps/web/src/components/game-detail/HistoricalNumberBadge.tsx`
  - `apps/web/src/components/game-detail/FrequencyRanking.tsx`
  - `apps/web/src/components/game-detail/GapObservationList.tsx`
- Game detail route 改用上述元件呈現：
  - historical summary cards。
  - accessible `資料視窗：最近 60 期` label。
  - historical hot/cold number badges with rank labels。
  - frequency ranking with hit-count and hit-rate labels。
  - missing-period observation list。
- 保持相同 public read-only API boundary：
  - stats 仍為 `GET /api/games/{code}/stats?limit=60&top=8`。
  - 未新增 backend route、API schema、shared TypeScript response shape。
- 未新增 charting dependency。
- Playwright smoke coverage 擴充到：
  - trend visualization accessible labels。
  - `資料視窗` / `最近 60 期`。
  - `出現次數` / `出現率`。
  - visible stats state copy。
  - compact-mode link click stability。
- 更新 API consumption plan、Goal Contract、Project State、Master WBS、Roadmap、Task Memory 和 verification evidence。

未包含項目：

- 尚未建立 dedicated draw-history query/search page。
- 尚未建立 dedicated trend/statistics exploration page。
- 尚未建立 chart-data API contract。
- 尚未新增 heavy charting dependency。
- 尚未建立 frontend unit/component tests。
- 尚未將 E2E 納入 CI 或 `.\scripts\codex-check.ps1`。
- 尚未新增 member result UI、notifications、ML ranker UI、admin/import/scheduler UI。
- 尚未修改 backend route、backend behavior、migration、production DB、deployment 或 external product tools。

驗證指令：

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
Shared TypeScript typecheck: passed
Frontend lint: passed
Frontend TypeScript type check: passed
Frontend Next.js build: passed
Playwright E2E: passed; 10 tests covered homepage, three game detail routes, draw-history controls, count/mode changes, invalid query fallback, mobile control usability, lightweight trend visualization labels, unknown game route, desktop/mobile overflow, compliance copy, forbidden wording, visible states, and stack-trace absence
Full Codex check: passed; 120 backend tests, 89% total coverage, Alembic migration dry-run passed through 20260618_0004_recommendation_results, Bandit and pip-audit passed, npm audit high-severity gate completed with existing moderate PostCSS advisory tracked as residual risk
Verification evidence: docs/verification/goal-003-frontend-read-only-dashboard.md
```

### WBS-06.05 / WBS-05.02 / WBS-14.03 / WBS-14.04 / Goal-003 Slice 7 建立 Dedicated Draw History Explorer

Status: Partial

Canonical mapping:

- WBS-05.02：frontend consumes existing public draw-history API `limit` query only。
- WBS-06.05：dedicated public read-only `/history` explorer route。
- WBS-13.01 / WBS-13.05：non-guarantee, historical-only, 18+, responsible-gaming, no-ticket-sale, no-ticket-agency, and no-official-affiliation copy。
- WBS-14.03 / WBS-14.04：Playwright route smoke coverage extended for the history explorer。

已完成項目：

- 建立 Goal-003 Slice 7 strategy brief：
  - `docs/goals/goal-003-frontend-read-only-dashboard/slice-7-draw-history-explorer-strategy-brief.md`
- 新增 dedicated draw-history data adapter：
  - `apps/web/src/lib/draw-history-data.ts`
- 新增 public read-only route：
  - `apps/web/app/history/page.tsx`
- 新增 draw-history explorer components：
  - `apps/web/src/components/draw-history/DrawHistoryControls.tsx`
  - `apps/web/src/components/draw-history/DrawHistoryTable.tsx`
  - `apps/web/src/components/draw-history/DrawHistoryCards.tsx`
  - `apps/web/src/components/draw-history/DrawHistoryStatusPanel.tsx`
  - `apps/web/src/components/draw-history/DrawHistoryNumberSet.tsx`
- `/history` 支援 safe URL query state：
  - `game=lotto649|super-lotto638|daily-cash`，default `lotto649`。
  - `limit=10|20|50`，default `20`。
  - `view=compact|detailed`，default `detailed`。
  - sanitized `q`，只篩選目前已載入 rows。
- `/history` 只呼叫：
  - `GET /api/games/{code}/draws?limit=...`
- Invalid query params fall back to safe defaults before unsupported API calls。
- Homepage 新增 `/history` navigation。
- Game detail routes 新增 `/history?game=<code>` navigation。
- Playwright smoke coverage 擴充到：
  - `/history` route rendering。
  - default game / limit / view。
  - supported game selector。
  - 10 / 20 / 50 limit selector。
  - compact / detailed display mode selector。
  - invalid query fallback。
  - loaded-row `q` filter。
  - homepage and game-detail history links。
  - desktop/mobile no-horizontal-overflow。
  - compliance copy, forbidden wording absence, and stack-trace absence。
- 更新 API consumption plan、frontend smoke assessment、Goal Contract、
  Project State、Master WBS、Roadmap、Task Memory 和 verification evidence。

未包含項目：

- 尚未建立 draw-number backend lookup。
- 尚未建立 date-range filtering。
- 尚未建立 pagination。
- 尚未建立 full historical search across unloaded rows。
- 尚未建立 dedicated trend/statistics exploration page。
- 尚未建立 chart-data API contract。
- 尚未新增 charting dependency。
- 尚未建立 frontend unit/component tests。
- 尚未將 E2E 納入 CI 或 `.\scripts\codex-check.ps1`。
- 尚未新增 member result UI、notifications、ML ranker UI、admin/import/scheduler UI。
- 尚未修改 backend route、backend behavior、migration、production DB、deployment、
  automation 或 external product tools。

驗證指令：

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
Shared TypeScript typecheck: passed
Frontend lint: passed
Frontend TypeScript type check: passed
Frontend Next.js build: passed; route output includes /history
Playwright E2E: passed; 15 tests covered homepage, three game detail routes, draw-history controls, history explorer defaults, game/limit/view switching, invalid history query fallback, loaded-row q filter, unknown game route, desktop/mobile overflow, compliance copy, forbidden wording, visible states, and stack-trace absence
Full Codex check: passed; 120 Python tests, 89% total coverage, Alembic migration dry-run passed through 20260618_0004_recommendation_results, Bandit and pip-audit passed, npm audit high-severity gate completed with existing moderate PostCSS advisory tracked as residual risk
Verification evidence: docs/verification/goal-003-frontend-read-only-dashboard.md
```

### WBS-06.07 / WBS-05.02 / WBS-10.03 / WBS-14.03 / WBS-14.04 / Goal-003 Slice 8 建立 Dedicated Trend / Statistics Explorer

Status: Partial

Canonical mapping:

- WBS-05.02：frontend consumes existing public stats API `limit` and `top` query only。
- WBS-06.07：dedicated public read-only `/trends` explorer route。
- WBS-10.03：historical frequency, hot/cold, and missing-period observations。
- WBS-13.01 / WBS-13.05：non-guarantee, historical-only, 18+, responsible-gaming, no-ticket-sale, no-ticket-agency, and no-official-affiliation copy。
- WBS-14.03 / WBS-14.04：Playwright route smoke coverage extended for the trend explorer。

已完成項目：

- 建立 Goal-003 Slice 8 strategy brief：
  - `docs/goals/goal-003-frontend-read-only-dashboard/slice-8-trend-statistics-explorer-strategy-brief.md`
- 新增 dedicated trend explorer data adapter：
  - `apps/web/src/lib/trend-explorer-data.ts`
- 新增 public read-only route：
  - `apps/web/app/trends/page.tsx`
- 新增 trend explorer components：
  - `apps/web/src/components/trends/TrendExplorerControls.tsx`
  - `apps/web/src/components/trends/TrendExplorerSections.tsx`
  - `apps/web/src/components/trends/TrendExplorerStatusPanel.tsx`
- `/trends` 支援 safe URL query state：
  - `game=lotto649|super-lotto638|daily-cash`，default `lotto649`。
  - `limit=30|60|100`，default `60`。
  - `top=6|8|10`，default `8`。
  - `view=summary|detailed`，default `summary`。
- `/trends` 只呼叫：
  - `GET /api/games/{code}/stats?limit=...&top=...`
- Invalid query params fall back to safe defaults before unsupported API calls。
- Homepage 新增 `/trends` navigation。
- Game detail routes 新增 `/trends?game=<code>` navigation。
- History explorer route 新增 `/trends?game=<code>` navigation。
- Playwright smoke coverage 擴充到：
  - `/trends` route rendering。
  - default game / limit / top / view。
  - supported game selector。
  - 30 / 60 / 100 limit selector。
  - 6 / 8 / 10 top selector。
  - summary / detailed display mode selector。
  - invalid query fallback。
  - homepage, game-detail, and history trend links。
  - desktop/mobile no-horizontal-overflow。
  - compliance copy, forbidden wording absence, and stack-trace absence。
- 更新 API consumption plan、frontend smoke assessment、Goal Contract、
  Project State、Master WBS、Roadmap、Task Memory 和 verification evidence。

未包含項目：

- 尚未建立 draw-number backend lookup。
- 尚未建立 date-range filtering。
- 尚未建立 pagination。
- 尚未建立 full historical search across unloaded rows。
- 尚未建立 chart-data API contract。
- 尚未新增 charting dependency。
- 尚未建立 frontend unit/component tests。
- 尚未將 E2E 納入 CI 或 `.\scripts\codex-check.ps1`。
- 尚未新增 member result UI、notifications、ML ranker UI、admin/import/scheduler UI。
- 尚未修改 backend route、backend behavior、migration、production DB、deployment、
  automation 或 external product tools。

驗證指令：

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
Shared TypeScript typecheck: passed
Frontend lint: passed
Frontend TypeScript type check: passed
Frontend Next.js build: passed; route output includes /trends
Playwright E2E: passed; 19 tests covered homepage, three game detail routes, draw-history controls, history explorer defaults, trend explorer defaults, game/limit/top/view switching, invalid trend query fallback, history/trend navigation links, unknown game route, desktop/mobile overflow, compliance copy, forbidden wording, visible states, and stack-trace absence
Full Codex check: passed; 120 Python tests, 89% total coverage, Alembic migration dry-run passed through 20260618_0004_recommendation_results, Bandit and pip-audit passed, npm audit high-severity gate completed with existing moderate PostCSS advisory tracked as residual risk
Verification evidence: docs/verification/goal-003-frontend-read-only-dashboard.md
```

### WBS-06.06 / WBS-06.08 建立會員推薦紀錄 Frontend Vertical Slice

Status: Partial

Canonical mapping:

- WBS-05.04：recommendation API integration。
- WBS-05.06：member API integration。
- WBS-06.02：design system components for forms, number balls, tickets, banners, and states。
- WBS-06.06：AI recommendation page behavior。
- WBS-06.08：member dashboard / recommendation records page。
- WBS-07.01 / WBS-07.02：registration and login UI。
- WBS-07.04：member recommendation records UI。
- WBS-08.02 / WBS-08.05：browser auth and privacy residual-risk review。
- WBS-11.01 / WBS-11.02：saved recommendation records workflow。
- WBS-14.03 / WBS-14.04：frontend and E2E tests remain pending。

已完成項目：

- 新增 canonical member recommendation records route：
  - `apps/web/app/dashboard/recommendations/page.tsx`
  - `apps/web/app/dashboard/recommendations/member-recommendations-client.tsx`
- 新增 compatibility redirect：
  - `apps/web/next.config.ts` 將 `/member/recommendations` redirects to `/dashboard/recommendations`。
- 更新首頁導覽：
  - 新增「會員」入口並指向 `/dashboard/recommendations`。
- 建立前端會員流程：
  - login。
  - registration with age and terms / non-guarantee acknowledgement。
  - local MVP session restore from browser `sessionStorage`。
  - logout from browser session state。
  - generate authenticated rule-based recommendation。
  - save authenticated recommendation records through existing backend API。
  - list current member recommendation records。
  - handle empty, loading, error, unauthorized, and expired-token states。
- 更新 frontend API client helper：
  - typed JSON GET helper。
  - typed JSON POST helper。
- 更新 CSS：
  - member page layout。
  - form controls。
  - segmented control。
  - number ticket display。
  - record rows。
  - loading skeleton。
  - responsive mobile layout。
- 更新 security review：
  - documented that browser bearer-token storage is MVP-only。
  - documented production auth, CSRF, XSS, CSP, and E2E follow-up risks。
- 更新 README、Project State、Master WBS、memory and verification evidence。

未包含項目：

- 尚未實作 production auth hardening。
- 尚未實作 refresh token、logout token revocation、password reset、email verification。
- 尚未實作 account deletion/export、consent-history UI、privacy preferences。
- 尚未實作 result checking UI。
- 尚未建立 frontend unit tests or E2E tests。
- 尚未建立 HttpOnly-cookie session、CSRF strategy, CSP hardening, or auth proxy route。

驗證指令：

```powershell
npm run typecheck -w @taiwan-jackpot-genius/web
npm run lint -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
frontend TypeScript type check: passed
frontend lint: passed
frontend Next.js build: passed
Full Codex check: passed; 56 backend tests, 91% total coverage, Alembic migration dry-run passed
Browser verification: desktop/mobile layout passed, /member/recommendations returns 308 redirect to /dashboard/recommendations
Full browser register/save/list E2E: not run because Docker Desktop engine was unavailable locally
```

### WBS-16.03 / WBS-00.32 建立第一批可執行 Goal Contracts

Status: Done

Canonical mapping:

- WBS-16.03：將 roadmap next slices 拆成可執行 Goal Contracts。
- WBS-00.32：沿用 Goal-Oriented Agent Management 的 Goal Prompt、rubric、stop conditions 與 human approval gates。
- WBS-14.07：每個 Goal Contract 必須定義 verification 與 residual-risk evidence。

已完成項目：

- 新增 `docs/goals/` 作為 Goal Contract 目錄。
- 建立第一批可執行契約：
  - Goal-001 Official Data Import Pipeline。
  - Goal-002 Recommendation Result Checking Domain Service。
  - Goal-003 Frontend Read-only Dashboard。
  - Goal-004 Quality Gate Expansion。
- 每份契約定義：
  - outcome。
  - non-goals。
  - scope and forbidden scope。
  - source of truth。
  - required skills。
  - acceptance criteria。
  - verification plan。
  - rubric。
  - iteration policy。
  - stop conditions。
  - human approval gates。
- 同步 Project State、Engineering Roadmap、Master WBS、Task Memory 與 verification evidence。
- Notion confirmation page confirms commit `3a749aa docs(goals): add first executable goal contracts` and preserves the boundary that this is execution-contract work only.

未包含項目：

- 尚未執行 Goal-001 到 Goal-004 的實作。
- 尚未啟用遠端官方資料下載、scheduled sync、active loop runner、production deployment 或外部工具。
- Notion confirmation：`https://app.notion.com/p/382baa9ca5ec808a8228e3c8c1feee6b`
- Notion follow-up confirmation：`https://app.notion.com/p/382baa9ca5ec8030b982c3825d57ab00`
- Notion second-level confirmation record：`https://app.notion.com/p/382baa9ca5ec8032ba7ee9450206c37a`

驗證指令：

```powershell
git diff --check
.\scripts\codex-check.ps1 -SkipInstall
```

目前結果：

```text
git diff --cached --check: passed
Full Codex check: passed; 68 backend tests, 86% total coverage, Alembic migration dry-run passed
Residual risk: existing moderate Next/PostCSS advisory GHSA-qx2v-qp2m-jg93 remains advisory under current high-severity gate
```

### WBS-06.03 / WBS-06.04 / WBS-06.05 / WBS-06.07 / WBS-13.01 / WBS-14.03 / WBS-14.04 / Goal-003 Slice 9 SEO / Metadata / Sitemap / Accessibility Readiness

Status: Done

Canonical mapping:

- WBS-06.03 / WBS-06.04 / WBS-06.05 / WBS-06.07：public read-only route metadata for homepage, game detail, history, and trends.
- WBS-13.01：safe non-guarantee, responsible-gaming, no-affiliation positioning in metadata and public route smoke checks.
- WBS-14.03 / WBS-14.04：frontend route smoke coverage for metadata, sitemap, robots, and accessibility basics.

已完成項目：

- 建立 Goal-003 Slice 9 strategy brief：
  - `docs/goals/goal-003-frontend-read-only-dashboard/slice-9-seo-accessibility-readiness-strategy-brief.md`
- 新增 / 更新 public route metadata：
  - `apps/web/app/layout.tsx`
  - `apps/web/app/page.tsx`
  - `apps/web/app/games/[code]/page.tsx`
  - `apps/web/app/history/page.tsx`
  - `apps/web/app/trends/page.tsx`
- 新增 sitemap / robots：
  - `apps/web/app/sitemap.ts`
  - `apps/web/app/robots.ts`
- sitemap 僅列出 public read-only routes：
  - `/`
  - `/games/lotto649`
  - `/games/super-lotto638`
  - `/games/daily-cash`
  - `/history`
  - `/trends`
- robots 允許 public read-only routes，並排除 dashboard、API、admin、member、recommendation paths。
- 擴充 Playwright route smoke coverage：
  - title / meta description。
  - visible heading。
  - visible `main` landmark。
  - accessible primary navigation。
  - sitemap allow/exclude checks。
  - robots allow/disallow checks。
  - invalid history/trend query safety。
  - unknown game route safety。
  - compliance copy and forbidden wording absence。
  - desktop/mobile no-horizontal-overflow。
- 同步：
  - `docs/frontend/read-only-dashboard-api-consumption-plan.md`
  - `docs/frontend/frontend-smoke-test-harness-assessment.md`
  - `docs/verification/goal-003-frontend-read-only-dashboard.md`
  - `docs/99-project-state.md`
  - `docs/wbs-master-backlog.md`
  - `docs/roadmap/tjg-engineering-development-blueprint.md`
  - `docs/roadmap/next-engineering-task-layers.md`
  - `.agents/memory/project.md`
  - `.agents/memory/tasks/phase-2-goal-003-read-only-dashboard.md`
  - `.agents/memory/tasks/phase-2-frontend-seo-a11y-readiness.md`

未包含項目：

- 未建立 production canonical URL / deployment-domain policy。
- 未宣稱 full SEO certification。
- 未建立 full WCAG audit、keyboard-only audit 或 screen-reader audit。
- 未新增 Open Graph/social preview package。
- 未新增 analytics/telemetry。
- 未新增 backend routes、API schema changes、migrations、member/result/admin UI、automation、production deployment 或 production DB writes。
- 未把 Playwright E2E 加入 CI 或 `codex-check`。

驗證指令：

```powershell
npm run typecheck:shared
npm run lint -w @taiwan-jackpot-genius/web
npm run typecheck -w @taiwan-jackpot-genius/web
npm run build -w @taiwan-jackpot-genius/web
npm run test:e2e -w @taiwan-jackpot-genius/web
.\scripts\codex-check.ps1 -SkipInstall
git diff --check
```

目前結果：

```text
frontend shared TypeScript type check: passed
frontend lint: passed
frontend TypeScript type check: passed
frontend Next.js build: passed; /robots.txt and /sitemap.xml generated
Playwright E2E: passed; 22 tests covered metadata, sitemap, robots, accessibility smoke, public routes, invalid queries, unknown route, compliance copy, forbidden wording, and no-horizontal-overflow
Full Codex check: passed; Ruff, frontend lint, mypy, workspace TypeScript type check, 120 Python tests, 89% total coverage, Alembic migration dry-run, Bandit, pip-audit, and node audit high-severity gate completed
git diff --check: passed
Residual risk: existing moderate Next/PostCSS advisory GHSA-qx2v-qp2m-jg93 remains advisory under current high-severity gate
```
