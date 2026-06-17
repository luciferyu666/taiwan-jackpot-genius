# Taiwan Jackpot Genius WBS Numbering Policy

版本：v0.1
狀態：Active
最後更新：2026-06-17

## 1. 目的

本文件統一 Taiwan Jackpot Genius 的 WBS 編號語意，避免 Notion、GitHub Issues、milestones、Codex tasks、repo 文件與歷史執行紀錄使用不同的 `WBS-02` 意義。

## 2. Canonical Source

`docs/wbs-master-backlog.md` 是唯一 canonical Master WBS 編號來源。

`docs/10-wbs.md` 是 repo execution log，用來保留已完成實作紀錄。它可以包含早期 legacy execution IDs，但不得作為新 WBS 編號來源。

後續新任務、GitHub Issues、Notion 條目、milestones、PR 標題與 Codex task handoff 必須使用 `docs/wbs-master-backlog.md` 的 Master WBS ID。

## 3. Canonical Master WBS Map

| Master WBS | Canonical Meaning | 使用範圍 |
| --- | --- | --- |
| WBS-00 | 專案初始化與工程工作區建置 | repo foundation、Agent governance、CI、local dev environment |
| WBS-01 | 產品需求、規格文件與資訊架構 | PRD、roles、flows、feature specs、information architecture |
| WBS-02 | Database & Persistence | data model、migrations、seed data、indexes、DB-backed repositories |
| WBS-03 | Data Import Pipeline | official draw history import、normalization、validation、ETL |
| WBS-04 | Backend Core API | FastAPI services、domain logic、backend vertical slices |
| WBS-05 | API Contract & Integration | public API schema、shared TypeScript contract、API docs、client integration |
| WBS-06 | Frontend System | Next.js app、pages、components、dashboard UX |
| WBS-07 | Membership System | auth、profiles、member flows |
| WBS-08 | Security, Permission & Privacy | RBAC、privacy controls、security review、Agent supply-chain review |
| WBS-09 | AI / ML Model Development | recommendation strategy、model versions、backtesting discipline |
| WBS-10 | Analytics & Charts | statistics, charts, trend analysis |
| WBS-11 | Recommendation Records, Result Checking & Notifications | saved recommendations、auto result matching、notifications |
| WBS-12 | Admin Console | data import admin、status dashboard、model/backtest admin |
| WBS-13 | Responsible Gaming, Compliance Copy & Content Pages | disclaimers、age 18+ notice、privacy/terms/responsible gaming copy |
| WBS-14 | Test & Quality Assurance | unit、integration、E2E、contract、security、ML tests |
| WBS-15 | Deployment, Operations & DevOps | environments、deploy、monitoring、backup、runbooks |
| WBS-16 | Documentation, Development Management & Delivery | docs、task templates、handoff、acceptance records |

## 4. Legacy Execution ID Mapping

早期 repo execution log 已使用 `WBS-02` 表示 Backend API vertical slices。這些紀錄保留作為歷史執行紀錄，不再代表 canonical Master `WBS-02`。

| Legacy Execution ID | Historical Title | Canonical Master Mapping |
| --- | --- | --- |
| `docs/10-wbs.md` `WBS-02.01` | FastAPI 遊戲規則 Vertical Slice | `WBS-04` Backend Core API, `WBS-05` API Contract, `WBS-14` Tests |
| `docs/10-wbs.md` `WBS-02.02` | 開獎歷史查詢 Vertical Slice | `WBS-03` Data Import Pipeline, `WBS-04` Backend Core API, `WBS-05` API Contract, `WBS-14` Tests |
| `docs/10-wbs.md` `WBS-02.03` | 開獎統計查詢 Vertical Slice | `WBS-04` Backend Core API, `WBS-05` API Contract, `WBS-10` Analytics, `WBS-14` Tests |
| `docs/10-wbs.md` `WBS-02.04` | 最小推薦產生 Vertical Slice | `WBS-04` Backend Core API, `WBS-05` API Contract, `WBS-09` AI / ML, `WBS-13` Compliance Copy, `WBS-14` Tests |

不可再建立新的 Backend API 任務使用 legacy `WBS-02.x`。新的後端 vertical slice 應使用 `WBS-04.x`；若同時改 API contract，必須加註 `WBS-05.x`；若新增 DB persistence，必須加註 `WBS-02.x`。

## 5. Required Task Label Format

每個新 task / issue / handoff 應包含：

- Master WBS ID：來自 `docs/wbs-master-backlog.md`。
- Epic ID：若屬於 `docs/wbs-epics.md` 的 cross-WBS epic。
- Implementation slice：用文字描述，不重用 legacy WBS 編號。
- Verification：列出測試、lint、type check、migration check、security scan 或文件驗證。

Example:

```text
Master WBS: WBS-04.05, WBS-05.04, WBS-14.01
Epic: EPIC-019
Implementation slice: recommendation result-checking API vertical slice
Verification: .\scripts\codex-check.ps1 -SkipInstall
```

## 6. Migration Rule

不要為了重新編號而改寫已完成 commit、歷史 release note 或 execution log 的舊標題。若歷史文件使用 legacy ID，應補上 mapping 或 warning，而不是刪除紀錄。

若 Notion 或簡報內容提到「WBS-02 後端核心 API 的垂直切片開發」，repo 內應解讀為 legacy execution ID；canonical 寫法應改為「WBS-04 Backend Core API vertical slices，並關聯 WBS-05 API Contract 與 WBS-14 Tests」。
