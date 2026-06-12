# Codex AI Agent Core Skills Foundation

版本：v0.1
狀態：Draft
最後更新：2026-06-12

## 1. 目的

本文件定義 Taiwan Jackpot Genius 專案的 Codex AI Agent 核心工程技能體系。此體系建立在 `docs/agent-foundation-layer.md` 之上，用來把 Agent 的輸出標準從「看似可行」提升到「可測試、可部署、可維護、可審計」。

此文件目前定義的是專案級 operating protocol。若某個流程經過多次驗證且穩定，後續可依 Skill Creator 流程抽取成正式 Codex Skill。

## 2. Core Skills Registry

| Skill Group | Skill | Role | Status | Purpose |
| --- | --- | --- | --- | --- |
| Superpowers | TDD Quality Loop | Engineering Quality Gate | Active protocol | 以 Red → Green → Refactor 驅動可驗證開發。 |
| Superpowers | Requirement Audit | Product Quality Gate | Active protocol | 檢查需求、驗收條件與遺漏情境。 |
| Superpowers | Code Quality Audit | Engineering Quality Gate | Active protocol | 檢查可讀性、可維護性、安全、效能與擴展性。 |
| Jstack | Office Hours | Mentor / Assumption Challenger | Active protocol | 挑戰假設，提前暴露高風險問題。 |
| Jstack | CEO Review | Strategy Reviewer | Active protocol | 從商業、ROI 與優先級審查方案。 |
| Jstack | Review | Senior Software Engineer | Active protocol | 執行 code、architecture、CI/CD、technical debt review。 |
| Jstack | QA | Quality Assurance Engineer | Active protocol | 要求實際測試、流程驗證與邊界條件。 |
| Jstack | Ship | Release Engineer | Active protocol | 交付前確認測試、build、PR、部署與發布邊界。 |
| Frontend Expert M | Game | Requirement Discovery | Active protocol | 在需求不清時追問角色、權限、多租戶、SSO、資料流等隱藏條件。 |
| Frontend Expert M | Sort | Task Prioritization | Active protocol | 將問題分為 Critical / High / Medium / Low。 |
| Frontend Expert M | Improve | Architecture Governance | Active protocol | 發現技術債、重構機會、模組邊界與可擴展性問題。 |
| Frontend Design Foundation | Frontend Intelligence | Active protocol | 建立視覺方向、設計系統、UI/UX 審查與設計 QA。 |

## 3. Superpowers：TDD 與工程品質保證

### 3.1 Red → Green → Refactor

對於新 API、domain logic、資料驗證、推薦策略、對獎邏輯、資料匯入或可測的 UI 行為，預設採用 TDD。

基本循環：

1. Red：先寫一個會失敗的測試，明確描述需求或 bug。
2. Green：撰寫最小可行實作，讓測試通過。
3. Refactor：在測試保護下整理命名、模組邊界與重複邏輯。
4. Verify：執行局部測試與完整 `.\scripts\codex-check.ps1 -SkipInstall`。

可例外情境：

- 純文件變更。
- 探索性 spike，且明確不提交為正式產品邏輯。
- 基礎 scaffolding 尚無可測行為，但需在同一或下一個 slice 補測試。

### 3.2 需求對齊審計

每個 feature slice 完成前需檢查：

- 是否符合使用者原始要求。
- 是否對齊 PRD、核心使用者流程與合規邊界。
- 是否遺漏成功路徑、錯誤路徑、邊界條件。
- 是否更新 API contract、shared schema、README、WBS 或 project state。
- 是否符合驗收條件。

### 3.3 代碼品質審計

每個 code change 完成前需檢查：

- Code Quality：是否清楚、局部、可測。
- Readability：命名是否一致，handler 是否避免塞入 domain logic。
- Maintainability：是否沿用既有 patterns，避免不必要抽象。
- Scalability：模組邊界是否能支援下一個 slice。
- Security：是否避免 secrets、敏感資料、未授權外部行為。
- Performance：是否避免明顯低效或不可控的同步工作。

## 4. Jstack：多專家協作決策體系

Jstack 是專案級 multi-agent collaboration protocol。不是每次任務都完整啟用所有角色，而是依風險選擇需要的審查視角。

### 4.1 Office Hours

使用時機：

- 需求有重大假設。
- 技術方向可能造成長期架構成本。
- 使用者要求看似合理，但可能與合規、資料來源或產品邊界衝突。

審查問題：

- 核心假設是什麼？
- 哪些條件若不成立會讓方案失敗？
- 是否有更小、更可驗證的 vertical slice？
- 是否有被忽略的合規、資料、權限或營運風險？

### 4.2 CEO Review

使用時機：

- 需要排優先級。
- 多個方案都可行，但資源有限。
- 功能可能擴大 scope 或偏離 MVP。

審查問題：

- 此功能是否直接推進 MVP 或 v1.0 目標？
- ROI 是否高於替代任務？
- 是否會增加維護成本而沒有明確產品收益？
- 是否應先做更小的驗證版本？

### 4.3 Review

使用時機：

- 每個 code slice 完成前。
- 牽涉 API contract、shared schema、domain logic、CI/CD、security scan。

審查問題：

- 是否有 bug、regression、missing test 或 edge case？
- 是否破壞既有 API contract？
- 是否有 technical debt 被引入？
- 是否容易被下一個 slice 延伸？

### 4.4 QA

使用時機：

- 任何可執行功能完成後。
- UI、API、資料流程、權限流程或錯誤處理有變更。

審查要求：

- 真實執行測試，不只閱讀程式。
- API endpoint 需有 success / failure tests。
- UI 需以 browser 或 screenshots 驗證核心流程。
- 邊界條件需納入測試或明確記錄為 excluded。

### 4.5 Ship

使用時機：

- 要提交、發 PR、部署或交付成果。

交付 checklist：

- 工作樹狀態已確認。
- 必要測試與完整檢查已通過。
- 文件與 WBS 已同步。
- commit scope coherent。
- 若有部署，需記錄 URL、版本、rollback notes。

## 5. Frontend Expert M 技能組

此技能組雖以 frontend 專家命名，但在本專案中作為需求與架構健康度治理流程，特別適用於開始 UI、會員、權限、管理後台、多租戶或資料流功能前。

完整前端設計與使用者體驗 protocol 定義於 `docs/frontend-design-foundation.md`。

### 5.1 Game：需求釐清

當需求不明確且合理假設會造成高風險時，不直接開發，先釐清或在文件中明確記錄假設。

預設追問面向：

- 使用者角色是誰？
- 是否需要 SSO 或 OAuth？
- 是否支援多租戶？
- 權限模型與資料存取邊界為何？
- 資料從哪裡來，如何驗證與追蹤來源？
- 失敗、延遲、空狀態如何呈現？
- MVP 與 v1.0 的切分是什麼？

在低風險情況，Codex 可直接採用保守假設，但需寫入文件或 final summary。

### 5.2 Sort：優先級管理

所有較大任務或 review finding 需分級：

| Priority | 定義 | 處理方式 |
| --- | --- | --- |
| Critical | 阻止核心流程、資料安全、合規或部署。 | 立即處理。 |
| High | 影響主要使用流程、API contract 或長期維護。 | 本 slice 優先處理。 |
| Medium | 有影響但不阻止交付。 | 排入後續 WBS 或 backlog。 |
| Low | polish、文案、輕微重構。 | 不阻塞主要交付。 |

### 5.3 Improve：架構治理與持續改善

每完成 2-3 個 vertical slices，或當同類模式重複出現時，啟用 Improve 檢查：

- 是否出現重複 domain 邏輯。
- API schema 與 shared TypeScript types 是否同步。
- handler 是否過重。
- 測試 fixture 是否需要升級為 repository abstraction。
- 文件是否仍反映實際狀態。
- 是否已有足夠重複 workflow 可抽成正式 Skill。

## 6. 啟用矩陣

| Task Type | Superpowers | Jstack | Frontend Expert M |
| --- | --- | --- | --- |
| Backend API feature | TDD, Requirement Audit, Code Quality Audit | Review, QA, Ship | Sort, Improve |
| Frontend feature | TDD where practical, Requirement Audit, Code Quality Audit | Review, QA, Ship | Game, Sort, Improve |
| Frontend design / redesign | Requirement Audit, Code Quality Audit | CEO Review when brand/product tradeoff matters, Review, QA, Ship | Game, Sort, Improve, Frontend Design Foundation |
| Product planning | Requirement Audit | Office Hours, CEO Review | Game, Sort |
| Refactor | Code Quality Audit | Review, QA | Improve |
| Release / deployment | Full verification | QA, Ship | Sort |
| Skill creation | Requirement Audit, Evaluation | Office Hours, Review | Improve |

## 7. 與 Skill Creator / Find Skills 的關係

- Core Skills Foundation 是專案 operating protocol。
- Skill Creator 負責將穩定且重複的 protocol 抽取成正式 Skill。
- Find Skills 負責搜尋是否已有可信任的外部 Skill 可覆蓋同一能力。
- 在沒有完成來源、安全與評估審查前，不把外部 Superpowers、Jstack 或 M 類技能視為已安裝能力。

## 8. 下一步候選 Skill

以下是可在後續萃取為正式 Skill 的候選：

| Candidate Skill | Trigger | Required Evidence Before Creation |
| --- | --- | --- |
| `fastapi-vertical-slice` | 新增 FastAPI domain + schema + route + tests | 至少 3 個成功 backend slices。 |
| `api-contract-sync` | API schema 需同步 Python / TypeScript / docs | 至少 2 次同步流程穩定。 |
| `lottery-domain-validation` | 彩券規則、開獎、推薦、對獎驗證 | 完成對獎與推薦保存後再抽取。 |
| `frontend-product-flow` | 建立遊戲、歷史、趨勢、推薦頁 | 前端 scaffold 後至少 2 個頁面完成。 |

## 9. Sources

- Project Agent Foundation Layer: `docs/agent-foundation-layer.md`
- Codex workflow: `docs/codex-workflow.md`
- AI Agent collaboration guide: `AGENTS.md`
