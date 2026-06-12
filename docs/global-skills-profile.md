# Codex AI Agent Global Skills Profile

版本：v0.1
狀態：Active
最後更新：2026-06-12

## 1. 目的

本文件定義 Codex AI Agent 的全域常駐技能配置。Global Skills 只保存跨專案都適用的精簡治理協議，不保存專案品牌、領域知識、技術棧細節或任務型重內容。

原則：

- Global Skills = 輕量、穩定、跨專案、治理導向。
- Project Skills = 專案特定脈絡、品牌、合規、架構與 domain rules。
- Task Skills = 單次任務所需的專業工具或內容生產能力。

## 2. Global Skills Registry

| id | Global Skill | Scope | Always-On Protocol |
| --- | --- | --- | --- |
| `skill-creator` | Skill Creator | Skill lifecycle governance | 將重複且驗證成熟的 workflow 抽取為可版本化、可評估、可維護的 Skill。 |
| `find-skills` | Find Skills | Capability discovery governance | 開發新能力前先搜尋本機、plugin、可信 repo 或 marketplace，避免重複建造。 |
| `superpowers-tdd` | Superpowers / TDD | Engineering quality | 對可測功能預設 Red → Green → Refactor，並保留測試與重構紀錄。 |
| `jstack-framework` | Jstack role framework | Multi-expert decision making | 依風險啟用 Office Hours、CEO Review、Review、QA、Ship 視角。 |
| `review-qa-ship` | Review / QA / Ship | Delivery readiness | 交付前確認 code review、真實測試、build/check、文件與 commit scope。 |
| `security-testing-versioning-registry` | Security, tests, versioning, Skill Registry | Baseline governance | 套用基礎安全審查、測試要求、版本管理與 Skill Registry 規則。 |

## 3. Global Protocol Boundaries

Global Skills 必須保持精簡：

- 不攜帶專案專屬 PRD、品牌規範、資料模型或 API 細節。
- 不攜帶長篇設計指南、內容發布模板或平台發布規則。
- 不自動安裝外部 Skills。
- 不自動執行外部發布、部署、刪除或憑證相關行為。
- 不覆寫專案 `AGENTS.md`、使用者最新指示或 repo-specific workflow。

## 4. Always-On Rules

所有專案預設繼承以下規則：

1. Start clean：先檢查工作樹與任務範圍。
2. Test first when practical：可測行為優先建立失敗測試。
3. Review assumptions：高風險假設需先被挑戰。
4. Prioritize impact：Critical / High / Medium / Low 分級。
5. Verify for real：能執行的測試要實際執行。
6. Ship deliberately：交付前檢查文件、測試、版本與回滾資訊。
7. Register reusable workflows：重複成功的 workflow 才能升級為 Project 或 Global Skill。

## 5. Not Global by Default

以下能力不列為全域常駐，只能作為 Project Skills 或 Task Skills：

- Frontend Design / UIUX Pro Max 的完整設計細節。
- 產品品牌設計規則、Design System、合規文案與技術棧慣例。
- Cover Image、Information Graphic、Xiao Image、Markdown2HTML。
- 出版級翻譯與一鍵發布系統。
- API contract 同步規則與專案 domain rules，例如彩券規則、推薦策略、對獎流程。
- 特定平台 API、品牌素材、發布帳號、私有資料來源。

原因：

- 上下文較重。
- 平台與品牌差異大。
- 容易造成不必要輸出或誤觸外部動作。
- 需要專案或任務授權。

Taiwan Jackpot Genius 的 Project Skills 採用紀錄位於 `docs/project-skills-profile.md`。

## 6. Promotion Rules

Task 或 Project Skill 要升級為 Global Skill，需滿足：

- 至少 3 個不同專案或場景成功使用。
- 輸出品質穩定且降低重工。
- 沒有專案專屬耦合。
- 安全審查通過。
- 有清楚版本、owner、review date。
- 常駐 protocol 可壓縮為短規則，不污染上下文。

## 7. Maintenance

- Global Skills 每 6 個月 review 一次。
- 重大 Codex runtime、tooling、security、CI 或 skill ecosystem 變更時提前 review。
- Deprecated Global Skills 需保留遷移說明。
- 新增 Global Skill 需更新 `docs/agent-foundation-layer.md`、`AGENTS.md`、`docs/codex-workflow.md` 與 WBS。
