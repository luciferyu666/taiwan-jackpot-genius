# Taiwan Jackpot Genius Master WBS Backlog

版本：v0.1
狀態：Active
最後更新：2026-06-20

## 1. 目的

本文件將 Notion「Taiwan Jackpot Genius WBS」整理為 repo 內的 canonical master backlog。它用來保存完整產品與工程範圍，並作為後續拆 Epic、Issue、milestone、依賴與驗收標準的唯一 Master WBS 編號來源。

Engineering Roadmap / WBS schedule baseline 另存於 `docs/roadmap/tjg-engineering-development-blueprint.md`，並由 `docs/adr/ADR-Plan-001-tjg-engineering-development-blueprint.md` 接受。Master WBS 保存範圍與編號；Engineering Blueprint 保存優先順序與里程碑排程。

Epic overlay 另存於 `docs/wbs-epics.md`。WBS 保存完整工作分解；Epic 保存跨 WBS 的可交付主題成果。

WBS 編號政策另存於 `docs/wbs-numbering-policy.md`。後續新工作、GitHub Issues、Notion 條目、milestones、PR 標題與 Codex task handoff 必須使用本文件的 Master WBS ID。

`docs/10-wbs.md` 是目前 repo 的 execution log，記錄已實際完成的 WBS 與 implementation slices。由於 repo 早期已將 `WBS-02` 用於 Backend API Vertical Slice，而 canonical Master `WBS-02` 是 Database & Persistence，兩者編號不同。為避免破壞已完成紀錄：

- `docs/wbs-master-backlog.md` 保存 Notion master WBS。
- `docs/10-wbs.md` 保持 execution log。
- 早期 `docs/10-wbs.md` 的 Backend API `WBS-02.x` 僅視為 legacy execution ID。
- 後續新工作應在任務描述中標註 Master WBS ID、Epic ID（若適用）、implementation slice 與 verification。

Canonical split:

- Master `WBS-02` = Database & Persistence。
- Master `WBS-04` = Backend Core API / backend vertical slices。
- Master `WBS-05` = API Contract & Integration。

## 2. Status Legend

| Status | Meaning |
| --- | --- |
| Done | 已在 repo 中完成主要文件或 vertical slice。 |
| Partial | 已完成部分文件、API、測試或基礎設施，但尚未滿足 master WBS 全範圍。 |
| Planned | 尚未開始或只存在高層規劃。 |

## 3. Current Master WBS Summary

| Master WBS | Title | Current Status | Repo Mapping |
| --- | --- | --- | --- |
| WBS-00 | 專案初始化與工程工作區建置 | Done + extended | `docs/10-wbs.md` WBS-00.01 到 WBS-00.32 |
| WBS-01 | 產品需求、規格文件與資訊架構 | Done | PRD、roles、core flows、feature specs、information architecture done |
| WBS-02 | 資料庫設計與建置任務 | Partial | Initial Alembic / SQLAlchemy persistence exists for lottery games, draws, users, recommendation records, import jobs, and local/test recommendation results |
| WBS-03 | 彩券歷史資料蒐集、匯入與處理任務 | Partial | fixture-backed importer, official source registry, format-v1 cleaning/standardization, local CSV dry-run/persist importer, import job persistence, row-level audit, checksum capture, and tests exist；remote download/scheduled sync planned |
| WBS-04 | 後端系統開發任務 | Partial | FastAPI skeleton, games, draws, stats, recommendations done |
| WBS-05 | API 設計與串接任務 | Partial | API contract and first endpoints done；recommendation result-checking `POST /check` and `GET /result` local/test APIs implemented；auth/admin/backtest/frontend consumption APIs planned |
| WBS-06 | 前端系統開發任務 | Partial | `apps/web` Next.js scaffold, API-backed public read-only home stats dashboard/app shell, read-only API helper, read-only game detail / recent draw history route, draw-history display controls, lightweight historical trend visualization, dedicated `/history` draw-history explorer, dedicated `/trends` trend/statistics explorer, public MVP demo packaging routes `/recommendations/today` and `/pricing`, frontend Playwright route smoke harness, and first member recommendation records page done；draw-number/date backend lookup, date-range trend filtering, and chart-data pages planned |
| WBS-07 | 會員系統開發任務 | Partial | MVP register/login/me and member recommendation record save/list implemented |
| WBS-08 | 安全、權限與隱私保護任務 | Partial | security checklist, scans, MVP auth/RBAC boundary done；production hardening planned |
| WBS-09 | AI／機器學習模型開發任務 | Partial | deterministic rule-based recommendation and walk-forward backtesting baseline with uniform-random comparison exist；full ML runtime/model registry planned |
| WBS-10 | 數據分析與圖表功能任務 | Partial | hot/cold/frequency/missing-period stats API done；advanced charts planned |
| WBS-11 | 推薦紀錄、對獎與通知任務 | Partial | authenticated recommendation save/list, result-checking domain service, local/test result persistence, local/test check-and-persist orchestration, and local/test owner-scoped `POST /check` plus `GET /result` APIs exist；batch/notify/member UI planned |
| WBS-12 | 管理後台任務 | Planned | admin roles documented；implementation not started |
| WBS-13 | 理性投注、合規文案與內容頁任務 | Partial | compliance docs, disclaimers, public demo recommendation/pricing boundary copy, and AI wording controls exist；full legal pages planned |
| WBS-14 | 測試與品質保證任務 | Partial | API unit tests, codex checks, explicit frontend Playwright smoke/E2E route tests, local opt-in E2E gate, manual `workflow_dispatch` Playwright dry-run workflow, Agent plan-compliance/deviation governance, minimal-diff / over-engineering gate, Plan Compliance Evidence Template, Plan Compliance Evidence Adoption Pilot, CI evidence / Playwright artifact policies, GitHub Actions proposal, and non-blocking CI dry-run plan exist；frontend unit tests, first manual CI run evidence, PR/push/default E2E promotion, broader E2E, and ML tests planned |
| WBS-15 | 部署、維運與 DevOps 任務 | Partial | local Docker Compose and CI exist；staging/production planned |
| WBS-16 | 文件、開發管理與交付任務 | Partial | docs, epic overlay, Goal Contracts, verification evidence, project presentation brief, detailed implementation blueprint, web app MVP demo scope, plan-compliance gate, and bad-plan escalation docs exist；additional templates/runbooks/acceptance docs planned |

## 4. WBS-00：專案初始化與工程工作區建置

| ID | Scope | Current Status |
| --- | --- | --- |
| WBS-00.01 | 建立本地專案工作區、Git repository、`.gitignore`、基本目錄結構。 | Done |
| WBS-00.02 | 建立 `AGENTS.md`、`docs/codex-workflow.md`、任務模板、本機指令、required checks。 | Done |
| WBS-00.03 | 設定 Node.js / Python、`.env.example`、Docker Compose、PostgreSQL、Redis、啟動腳本、README。 | Done |
| WBS-00.04 | 決定 monorepo、多服務架構、共用 TypeScript types、API schema、遊戲設定檔。 | Done |
| WBS-00.05 | 建立 GitHub Actions、frontend/backend lint、Python tests、TS type check、migration dry-run、dependency scan。 | Done |

Repo extension:

- WBS-00.06 到 WBS-00.32 已補充 Agent Foundation、Core Skills、Frontend Design、Content Creation、Global / Project Skills、four-layer routing、repo-local skills、AGENTS mandatory workflow、AI Agent development workflow、productivity stack、skill registry、安全 checklist、Master WBS backlog、WBS Epic overlay、第一批 Agent implementation checklist、Notion v1.0 development plan snapshot、Taiwan Jackpot Genius Agent Operating System、WBS-00 completion report、CodeGraph Codex workflow priority trial、Agent 可操作工具層候選治理、Agent 工具導入優先級矩陣、Headroom context compression / token-cost governance、Memory Layer / Dreaming-style repo-local project memory、Loop Engineering orchestration governance、Loop Engineering formal adoption ADR、traceable verification evidence governance、dated Project State Snapshot、StraTA-inspired Strategy-First Agent methodology、Goal-Oriented Agent Management methodology 與 rubric-based judge governance。

## 5. WBS-01：產品需求、規格文件與資訊架構

| ID | Scope | Current Status |
| --- | --- | --- |
| WBS-01.01 | 建立 PRD，定義產品目標、MVP、v1.0、不做事項、支援遊戲。 | Done |
| WBS-01.02 | 建立使用者角色：訪客、會員、管理員、維運、內容／資料審核。 | Done |
| WBS-01.03 | 建立核心使用者流程。 | Done |
| WBS-01.04 | 建立功能規格文件：首頁、遊戲詳情、歷史查詢、趨勢、AI 推薦、紀錄、回測、會員、後台、合規頁。 | Done |
| WBS-01.05 | 建立 UX sitemap：`/`, `/games/*`, `/history`, `/analytics`, `/recommend`, `/backtesting`, `/dashboard`, `/account`, `/responsible-gaming`, `/privacy`, `/terms`, `/admin`。 | Done |

## 6. WBS-02：資料庫設計與建置任務

| ID | Scope | Current Status |
| --- | --- | --- |
| WBS-02.01 | 建立資料模型：users, profiles, lottery games/draws/numbers, recommendations/results, model versions, strategies, backtests, audit logs, import jobs, notifications, consents, responsible gaming settings。 | Partial |
| WBS-02.02 | 建立遊戲設定資料與 seed data。 | Partial |
| WBS-02.03 | 建立 migration 系統、初始 schema、seed migration、rollback、migration tests、DB versioning。 | Partial |
| WBS-02.04 | 建立索引與查詢效能設計。 | Planned |
| WBS-02.05 | 建立資料完整性約束：期別唯一、號碼唯一/range/count、模型版本、正式開獎綁定。 | Partial |
| WBS-02.06 | 建立資料備份與還原策略。 | Planned |

## 7. WBS-03：彩券歷史資料蒐集、匯入與處理任務

| ID | Scope | Current Status |
| --- | --- | --- |
| WBS-03.01 | 盤點台灣彩券官方資料、歷史查詢、政府開放資料、手動備援匯入。 | Partial |
| WBS-03.02 | 建立資料匯入格式規格、標準化欄位、民國年轉西元年、不同遊戲欄位 mapping、缺漏值規則。 | Partial - format v1 + cleaning tests done |
| WBS-03.03 | 建立資料下載／匯入工具、source config、批次匯入、single-file import、dry-run、報告、錯誤列、idempotent import。 | Partial - local single-file import, checksum, job persistence, row audit, and idempotent draw persistence done |
| WBS-03.04 | 建立資料清理流程：空白、千分位、日期、遊戲名稱、號碼格式、主號/特別號/第二區拆分、原始資料保留。 | Partial |
| WBS-03.05 | 建立資料驗證規則：數量、範圍、不可重複、不可未來日期、期別唯一、連續性與年度缺漏。 | Partial |
| WBS-03.06 | 建立資料品質報告。 | Partial - row counts, duplicate-row count, checksum, and deferred-check summary done |
| WBS-03.07 | 建立定期資料更新排程、匯入後統計重建、對獎、管理員通知、失敗告警。 | Planned |

## 8. WBS-04：後端系統開發任務

| ID | Scope | Current Status |
| --- | --- | --- |
| WBS-04.01 | 建立後端骨架、模組分層、health endpoint、OpenAPI、錯誤處理、request/response validation。 | Partial |
| WBS-04.02 | 建立核心 domain services：games, draws, stats, recommendations, backtesting, result checking, users, auth, notification, admin。 | Partial |
| WBS-04.03 | 建立歷史開獎服務。 | Partial |
| WBS-04.04 | 建立推薦服務。 | Partial |
| WBS-04.05 | 建立對獎服務。 | Partial |
| WBS-04.06 | 建立回測服務。 | Planned |
| WBS-04.07 | 建立快取與效能優化。 | Planned |

## 9. WBS-05：API 設計與串接任務

| ID | Scope | Current Status |
| --- | --- | --- |
| WBS-05.01 | 建立 API 設計規範：REST naming、response envelope、error codes、pagination、dates、game codes、auth/rate-limit headers、OpenAPI、collection。 | Partial |
| WBS-05.02 | 遊戲與開獎 API：games、draws、latest、draw detail、calendar、rules。 | Partial |
| WBS-05.03 | 統計分析 API：frequency、gaps、odd-even、low-high、sum、pairs、triples、recent trends。 | Partial |
| WBS-05.04 | 推薦 API：create/list/detail/delete/check/batch-check/strategies/model versions。 | Partial |
| WBS-05.05 | 回測 API。 | Planned |
| WBS-05.06 | 會員 API。 | Planned |
| WBS-05.07 | 管理後台 API。 | Planned |
| WBS-05.08 | API 文件與契約測試、examples、snapshots、shared types、breaking-change checks。 | Partial |

## 10. WBS-06：前端系統開發任務

| ID | Scope | Current Status |
| --- | --- | --- |
| WBS-06.01 | 建立 Next.js / React frontend skeleton、TypeScript、Tailwind、lint/format、routing、API client、env、error/loading/responsive layout。 | Done |
| WBS-06.02 | 建立 design system：tokens、inputs、modal、tabs、table、chart container、number ball、ticket、alert/disclaimer。 | Partial - number balls, badges, state panels, disclaimer banner, draw-history controls, lightweight trend stat components, and MVP demo cards exist |
| WBS-06.03 | 首頁開發。 | Partial - Games/Stats/Latest Draw API-backed read-only dashboard app shell, UI states, MVP demo narrative, and demo navigation done |
| WBS-06.04 | 遊戲詳情頁開發。 | Partial - public read-only `/games/{code}` route with game rules, latest draw, recent draw history, draw-history controls, and lightweight aggregate stats visualization done |
| WBS-06.05 | 歷史查詢頁開發。 | Partial - game detail draw-history count/display controls and dedicated `/history` explorer with safe query state done; draw-number/date backend lookup, pagination, and full historical search planned |
| WBS-06.06 | AI 推薦頁開發。 | Partial - public static `/recommendations/today` demo page shows deterministic sample recommendations and disclaimer; real recommendation generation UI, member result UI, and ML Ranker remain planned |
| WBS-06.07 | 趨勢分析頁開發。 | Partial - game detail aggregate trend section and dedicated `/trends` trend/statistics explorer with safe query state done; date-range filtering, chart-data API, and heavier charting evaluation planned |
| WBS-06.08 | 會員儀表板開發。 | Partial |
| WBS-06.09 | 回測中心頁開發。 | Planned |
| WBS-06.10 | 會員帳號頁開發。 | Planned |
| WBS-06.11 | 管理後台前端開發。 | Planned |

## 11. WBS-07：會員系統開發任務

| ID | Scope | Current Status |
| --- | --- | --- |
| WBS-07.01 | 會員註冊、Email 驗證、條款/隱私/年齡同意。 | Partial |
| WBS-07.02 | 會員登入、OAuth、rate limit、session、refresh token、logout。 | Partial |
| WBS-07.03 | 密碼管理。 | Planned |
| WBS-07.04 | 會員推薦紀錄。 | Partial |
| WBS-07.05 | 會員通知設定。 | Planned |
| WBS-07.06 | 會員資料權利：查看、修改、下載、刪除、同意紀錄、隱私偏好。 | Planned |

## 12. WBS-08：安全、權限與隱私保護任務

| ID | Scope | Current Status |
| --- | --- | --- |
| WBS-08.01 | 建立安全基準：OWASP Top 10、ASVS、secure coding、review checklists、dependency review。 | Partial |
| WBS-08.02 | 身分驗證安全。 | Partial |
| WBS-08.03 | 權限控管與 RBAC。 | Partial |
| WBS-08.04 | 輸入驗證與輸出防護。 | Partial |
| WBS-08.05 | 隱私保護、資料分類、最小化、遮罩、保留、刪除、匯出。 | Planned |
| WBS-08.06 | 稽核與監控。 | Planned |
| WBS-08.07 | 安全測試。 | Partial |

## 13. WBS-09：AI／機器學習模型開發任務

| ID | Scope | Current Status |
| --- | --- | --- |
| WBS-09.01 | 建立 ML project structure。 | Partial |
| WBS-09.02 | 建立 dataset generation、splits、walk-forward、dataset version。 | Partial |
| WBS-09.03 | 建立 feature engineering。 | Planned |
| WBS-09.04 | 建立推薦策略。 | Partial |
| WBS-09.05 | 建立基準模型。 | Partial |
| WBS-09.06 | 建立模型訓練流程。 | Planned |
| WBS-09.07 | 建立模型評估。 | Partial |
| WBS-09.08 | 建立模型服務化。 | Planned |
| WBS-09.09 | 建立模型解釋功能。 | Partial |
| WBS-09.10 | 建立 AI 安全與產品限制。 | Partial |

## 14. WBS-10：數據分析與圖表功能任務

| ID | Scope | Current Status |
| --- | --- | --- |
| WBS-10.01 | 統計資料計算服務。 | Partial |
| WBS-10.02 | 圖表資料 API。 | Planned |
| WBS-10.03 | 前端圖表元件。 | Partial - lightweight no-dependency historical frequency, hot/cold, and missing-period visualization exists on game detail routes; richer chart components planned |
| WBS-10.04 | 圖表互動功能。 | Planned |
| WBS-10.05 | 統計說明與教育內容。 | Planned |

## 15. WBS-11：推薦紀錄、對獎與通知任務

| ID | Scope | Current Status |
| --- | --- | --- |
| WBS-11.01 | 推薦紀錄保存。 | Partial |
| WBS-11.02 | 推薦紀錄管理。 | Partial |
| WBS-11.03 | 自動對獎。 | Partial |
| WBS-11.04 | 通知系統。 | Planned |

## 16. WBS-12：管理後台任務

| ID | Scope | Current Status |
| --- | --- | --- |
| WBS-12.01 | 管理員登入與權限。 | Planned |
| WBS-12.02 | 資料匯入管理。 | Planned |
| WBS-12.03 | 模型版本管理。 | Planned |
| WBS-12.04 | 使用者管理。 | Planned |
| WBS-12.05 | 系統監控管理。 | Planned |

## 17. WBS-13：理性投注、合規文案與內容頁任務

| ID | Scope | Current Status |
| --- | --- | --- |
| WBS-13.01 | 免責聲明元件。 | Partial - homepage, game/detail explorers, member recommendation page, `/recommendations/today`, and `/pricing` include non-guarantee / non-ticket-sale boundary copy |
| WBS-13.02 | 理性投注頁。 | Planned |
| WBS-13.03 | 服務條款。 | Planned |
| WBS-13.04 | 隱私權政策。 | Planned |
| WBS-13.05 | AI 推薦文案控管。 | Partial - demo recommendation copy is constrained to historical/statistical/rule-based reference and avoids winning-guarantee / ROI wording |

## 18. WBS-14：測試與品質保證任務

| ID | Scope | Current Status |
| --- | --- | --- |
| WBS-14.01 | 單元測試。 | Partial |
| WBS-14.02 | 整合測試。 | Planned |
| WBS-14.03 | 前端測試。 | Partial - public read-only dashboard route smoke tests now cover homepage, game detail, draw-history controls, history explorer, trend explorer, static recommendation demo, pricing demo, invalid query fallback, lightweight trend visualization labels, and mobile usability; frontend unit/component tests planned |
| WBS-14.04 | E2E 測試。 | Partial - explicit local Playwright route smoke command passes with 26 tests after Goal-005 Slice 1, covering the public history explorer, dedicated trend explorer, static recommendation demo, pricing demo, lightweight trend visualization, public metadata, sitemap, robots, accessibility smoke, and mobile usability; `codex-check -IncludeE2E` local opt-in blocking gate exists; `.github/workflows/playwright-e2e-manual.yml` provides Stage 1 manual `workflow_dispatch` Playwright dry-run with Chrome provisioning and failure-only 14-day artifacts; first manual run checklist and pending evidence doc exist, but the real GitHub Actions run is blocked / not run because the local repo has no Git remote; PR/push/default E2E promotion, real first-run evidence, and broader E2E planned |
| WBS-14.05 | ML 測試。 | Planned |
| WBS-14.06 | 資料品質測試。 | Partial |
| WBS-14.07 | 非功能測試。 | Partial - Agent plan-compliance/deviation gate, minimal-diff / over-engineering gate, Plan Compliance Evidence Template, Plan Compliance Evidence Adoption Pilot, CI evidence capture policy, Playwright artifact policy, and non-blocking CI dry-run plan exist as docs-only governance; automated scoring and broader non-functional tests planned |

## 19. WBS-15：部署、維運與 DevOps 任務

| ID | Scope | Current Status |
| --- | --- | --- |
| WBS-15.01 | 建立部署架構。 | Planned |
| WBS-15.02 | Docker 化。 | Partial |
| WBS-15.03 | CI/CD。 | Partial |
| WBS-15.04 | 背景任務與排程。 | Planned |
| WBS-15.05 | 監控與告警。 | Planned |
| WBS-15.06 | 日誌管理。 | Planned |
| WBS-15.07 | 備份與災難復原。 | Planned |

## 20. WBS-16：文件、開發管理與交付任務

| ID | Scope | Current Status |
| --- | --- | --- |
| WBS-16.01 | 技術文件：README、architecture、system design specification、database schema、api spec、data import、ML pipeline、security、deployment、testing、runbook。 | Partial; `docs/architecture/tjg-system-design-spec.md` is proposed baseline, `docs/presentation/tjg-project-brief.md` is the docs-only project presentation brief, `docs/product/web-app-mvp-demo-scope.md` records MVP demo scope, and `docs/roadmap/tjg-detailed-engineering-implementation-blueprint.md` is the detailed implementation blueprint |
| WBS-16.02 | 開發流程文件：branch strategy、commit convention、PR/issue templates、review checklists、release checklist、verification evidence、incident response。 | Partial - verification evidence, Goal/Rubric governance, Goal-004 Slice 2, Slice 3, Slice 4, Slice 5, and Slice 6 strategy briefs, Plan Compliance Gate, Plan Compliance Evidence Template, adoption pilot, CI evidence / Playwright artifact policies, Playwright GitHub Actions proposal, non-blocking CI dry-run plan, Bad Plan Escalation Policy, and Karpathy-style Minimal AI Coding Rules exist |
| WBS-16.03 | 專案管理任務拆票：Epic、Issue、priority、dependency、milestone、owner、estimate、acceptance criteria。 | Partial - detailed implementation blueprint now includes recommended Goal Contracts and GitHub issue packs |
| WBS-16.04 | 驗收標準文件：MVP、v1.0、data correctness、security、UX、API、ML、deployment。 | Partial - Goal-005 MVP demo scope and verification evidence define the first presentation-readiness acceptance slice |

## 20.1 Engineering Roadmap / WBS Schedule Baseline

`docs/roadmap/tjg-engineering-development-blueprint.md` is the accepted roadmap schedule baseline.

Priority order:

1. P1 Data and Display Foundation.
2. P2 Statistics and Baseline Recommendation.
3. P3 Member and Result Checking.
4. P4 Advanced AI, Backtesting, and Admin.
5. P5 v1.0 Production Readiness.

Milestone sequence:

1. M1 Project Foundation.
2. M2 Lottery Data Core.
3. M3 Analytics Dashboard.
4. M4 Recommendation MVP.
5. M5 Member System.
6. M6 Backtesting & Model Versioning.
7. M7 Admin, Security, Production Readiness.

## 21. Epic Overlay

Detailed epic backlog lives in `docs/wbs-epics.md`.

| Epic | Title | Status | Master WBS Mapping |
| --- | --- | --- | --- |
| EPIC-019 | AI Agent Productivity Stack | Done | WBS-00.15, WBS-16.02, WBS-16.03 |
| EPIC-020 | Project-specific Codex Skills | Done | WBS-00.13, WBS-16.01, WBS-16.03 |
| EPIC-021 | Agent Security & Skill Governance | Partial | WBS-00.06, WBS-00.15, WBS-08.01, WBS-08.07, WBS-16.02, WBS-16.03 |
| EPIC-022 | Codebase Intelligence with CodeGraph | Partial | WBS-00.22, WBS-08.01, WBS-14.07, WBS-16.02, WBS-16.03 |
| EPIC-023 | Agent Operable Tool Layer | Partial | WBS-00.23, WBS-08.01, WBS-14.07, WBS-16.02, WBS-16.03 |
| EPIC-024 | Agent Tool Adoption Priority Matrix | Done | WBS-00.24, WBS-16.02, WBS-16.03 |
| EPIC-031 | Context Budgeting & Token Cost Optimization | Partial | WBS-00.25, WBS-14.07, WBS-16.02, WBS-16.03 |
| EPIC-032 | Headroom PoC & Evaluation | Planned | WBS-08.01, WBS-14.07, WBS-16.03 |
| EPIC-033 | Agent Context Observability | Planned | WBS-14.07, WBS-16.02, WBS-16.03 |
| EPIC-034 | Agent Memory Layer | Done | WBS-00.26, WBS-16.02, WBS-16.03 |
| EPIC-035 | Loop Engineering Orchestration Layer | Done | WBS-00.27, WBS-00.28, WBS-14.07, WBS-16.02, WBS-16.03 |
| EPIC-036 | Safe Agent Loop PoC | Planned | WBS-14.07, WBS-16.02, WBS-16.03 |
| EPIC-037 | Loop Safety & Audit System | Planned | WBS-08.01, WBS-14.07, WBS-16.02, WBS-16.03 |
| EPIC-038 | Strategic Trajectory Abstraction for Agent Decisions | Done | WBS-00.31, WBS-14.07, WBS-16.02, WBS-16.03 |
| EPIC-039 | StraTA-Inspired Project Skills | Done | WBS-00.31, WBS-16.01, WBS-16.03 |
| EPIC-040 | Strategy-First Loop PoC | Planned | WBS-14.07, WBS-16.02, WBS-16.03 |
| EPIC-041 | Goal-Oriented Agent Management | Done | WBS-00.32, WBS-14.07, WBS-16.02, WBS-16.03 |
| EPIC-042 | Rubric-Based Agent Evaluation | Done | WBS-00.32, WBS-14.07, WBS-16.02, WBS-16.03 |
| EPIC-043 | Goal Mode PoC | Planned | WBS-14.07, WBS-16.02, WBS-16.03 |

## 22. Suggested Next Master WBS Work

Given the current repo state, the next narrow implementation slices should follow the layered task routing in `docs/roadmap/next-engineering-task-layers.md`.

The first four slices are now captured as executable Goal Contracts under `docs/goals/`.

1. Latest completed mainline: WBS-11.03 / WBS-04.05 / WBS-02.01 / WBS-05.04 - Goal-002 Recommendation Result Checking Domain Service is complete through Slice 8; WBS-06 / WBS-05 / WBS-10 / WBS-14 - Goal-003 Slice 9 SEO / metadata / sitemap / accessibility readiness is complete; WBS-14 / WBS-16 - Goal-004 Slice 1 frontend E2E gate readiness is complete as local opt-in only; WBS-14 / WBS-16 - Goal-004 Slice 2 Agent plan compliance / execution deviation gate is complete as docs-only governance; WBS-14 / WBS-16 - Goal-004 Slice 3 Plan Compliance Evidence Template / Rubric Judge integration is complete as docs-only governance; WBS-14 / WBS-16 - Goal-004 Slice 4 Plan Compliance Evidence Adoption Pilot is complete as docs-only governance; WBS-14 / WBS-16 - Goal-004 Slice 5 CI evidence capture / Playwright artifact policy is complete as docs-only governance; WBS-14 / WBS-16 - Goal-004 Slice 6 CI Playwright workflow proposal / non-blocking dry-run plan is complete as docs-only governance; WBS-14 / WBS-16 - Goal-004 Slice 7 manual `workflow_dispatch` Playwright CI dry-run is complete as Stage 1 advisory CI; WBS-14 / WBS-16 - Goal-004 Slice 8 first manual GitHub Actions run evidence is prepared but blocked pending human run; WBS-06 / WBS-13 / WBS-14 / WBS-16 - Goal-005 Slice 1 Web App MVP Demo Packaging is complete as public demo readiness. Do not treat this as full Goal-003 completion, full Goal-004 completion, PR/push/default E2E implementation, completed first GitHub Actions run evidence, branch-protection readiness, automated plan scoring, external automation, real billing, production auth, member result UI, ML Ranker, or production deployment.
2. Parallel hardening: WBS-03.05 / WBS-03.06 / WBS-12.02 - Goal-001 data-quality, parser, admin-review, and import hardening backlog.
3. Parallel hardening: WBS-02.01 / WBS-02.03 / WBS-14 - import-job schema review, repository tests, migration policy, and quality-gate preparation.
4. Next explicit implementation choice: WBS-06.05 draw-number/date backend lookup hardening, WBS-06.07 date-range trend filtering / chart-data contract planning, WBS-13 / WBS-14 production SEO/a11y hardening, WBS-07 / WBS-08 auth hardening, WBS-11 member result UI, or WBS-14 / WBS-16 - Goal-004 CI Playwright browser provisioning / artifact upload implementation.
5. Later start: release evidence expansion, issue/milestone templates, dependency advisory review, default/CI E2E promotion, automated plan-compliance scoring, and frontend unit/component tests.
6. Deferred until separate approval: remote official download, scheduled import, member result-checking UI, notifications, ML ranker, unattended automation, and production deployment.

| Goal | Primary WBS | Execution contract |
| --- | --- | --- |
| Goal-001 Official Data Import Pipeline | WBS-03.03 / WBS-03.06 / WBS-02.03 / WBS-12.02 | `docs/goals/goal-001-official-data-import-pipeline.md` |
| Goal-002 Recommendation Result Checking Domain Service | WBS-11.03 / WBS-04.05 / WBS-02.01 / WBS-05.04 | `docs/goals/goal-002-recommendation-result-checking-domain-service.md` |
| Goal-003 Frontend Read-only Dashboard | WBS-06.04 / WBS-06.05 / WBS-06.07 / WBS-10.03 / WBS-14.03 | `docs/goals/goal-003-frontend-read-only-dashboard.md`；Slice 1 app shell complete; Slice 2 homepage data states complete; Slice 3 game detail / recent draw history route complete; Slice 4 frontend smoke/E2E route regression complete; Slice 5 draw-history controls / trend refinement complete; Slice 6 lightweight trend visualization complete; Slice 7 dedicated draw-history explorer complete; Slice 8 dedicated trend/statistics explorer complete; Slice 9 SEO / metadata / sitemap / accessibility readiness complete |
| Goal-004 Quality Gate Expansion | WBS-14.03 / WBS-14.04 / WBS-14.07 / WBS-16.02 / WBS-16.04 | `docs/goals/goal-004-quality-gate-expansion.md`; Slice 1 frontend E2E gate readiness complete as local opt-in only; Slice 2 Agent plan compliance / execution deviation gate complete as docs-only governance with strategy brief; Slice 3 Plan Compliance Evidence Template / Rubric Judge integration complete as docs-only governance; Slice 4 Plan Compliance Evidence Adoption Pilot complete as docs-only governance; Slice 5 CI evidence capture / Playwright artifact policy complete as docs-only governance; Slice 6 CI Playwright workflow proposal / non-blocking dry-run plan complete as docs-only governance; Slice 7 manual `workflow_dispatch` Playwright CI dry-run complete as Stage 1 advisory CI; Slice 8 first manual GitHub Actions run evidence prepared but blocked pending human run |
| Goal-005 Web App MVP Demo Packaging | WBS-06.03 / WBS-06.06 / WBS-13.01 / WBS-13.05 / WBS-14.03 / WBS-14.04 / WBS-16.01 / WBS-16.04 | `docs/goals/goal-005-web-app-mvp-demo/slice-1-demo-packaging-strategy-brief.md`; Slice 1 adds presentation-ready homepage narrative, public `/recommendations/today`, public `/pricing`, metadata/sitemap/robots coverage, demo scope doc, and Playwright route smoke coverage |

## 23. Source

- Notion source：Taiwan Jackpot Genius WBS，`https://app.notion.com/p/37dbaa9ca5ec8043bb8ed002d63feedd`
- Notion source：建議新增到 WBS 的 Epics，`https://app.notion.com/p/37dbaa9ca5ec80128160fb311d1b7974`
- Notion source：Taiwan Jackpot Genius 開發計畫 v1.0，`https://app.notion.com/p/37dbaa9ca5ec80999164d12599604724`
- Notion source：StraTA Agent methodology，`https://app.notion.com/p/382baa9ca5ec800ea829d9c938f6a8bc`
- Notion source：StraTA Taiwan Jackpot Genius adoption note，`https://app.notion.com/p/382baa9ca5ec80c79451f9c7ca0fa16a`
- Notion source：AI Agent 自動化與「目標模式」實務指南，`https://app.notion.com/p/382baa9ca5ec80fda813f89e565ccaf1`
- Notion source：TJG System Design Specification v0.1，`https://app.notion.com/p/382baa9ca5ec801cb6efe87c27f5c89d`
- Notion source：TJG Engineering Roadmap / WBS - TJG Engineering Development Blueprint v0.1，`https://app.notion.com/p/382baa9ca5ec80409830cc05ce0f2c0b`
- Notion source：Taiwan Jackpot Genius 工程開發藍圖，`https://app.notion.com/p/382baa9ca5ec80dc8547d767f6af82b5`
- Notion confirmation：已確認兩個 Notion 頁面，`https://app.notion.com/p/382baa9ca5ec8065a481e66342567589`
- Notion source：下一步，`https://app.notion.com/p/382baa9ca5ec805d91e3c416580391c2`
- Notion confirmation：Goal Contracts 已正式落成到 repo，`https://app.notion.com/p/382baa9ca5ec808a8228e3c8c1feee6b`
- Notion follow-up confirmation：Goal Contracts confirmation 已補進追溯鏈，`https://app.notion.com/p/382baa9ca5ec8030b982c3825d57ab00`
- Notion source：AI 編程效率工具：Andre Karpathy 核心規則簡報 (1)，recorded as Karpathy-style Minimal AI Coding Rules governance; "Andrej Karpathy" spelling correction and unverified 120k-star caveat are documented in `docs/tech-radar/2026-karpathy-ai-coding-rules.md`.
- Notion source：Taiwan Jackpot Genius 專案簡報文件，recorded in `docs/presentation/tjg-project-brief.md` as a docs-only presentation artifact.
- Notion source：Taiwan Jackpot Genius 詳細工程任務拆解實作藍圖，`https://app.notion.com/p/384baa9ca5ec8009b9d2d39f9c379353`，recorded in `docs/roadmap/tjg-detailed-engineering-implementation-blueprint.md` as a docs-only implementation blueprint.
- Notion second-level confirmation record：follow-up confirmation 已補進 Goal Contracts 第二層追溯鏈，`https://app.notion.com/p/382baa9ca5ec8032ba7ee9450206c37a`
- Reference：StraTA arXiv preprint，`https://arxiv.org/abs/2605.06642`
- OpenAI Codex reference：Follow a goal，`https://developers.openai.com/codex/use-cases/follow-goals`
- Notion source：AI Agent 頂級生產力簡報，`https://app.notion.com/p/37dbaa9ca5ec8026a8c5cfce76c9b1df`
- Notion source：CodeGraph：高度建議納入 Codex 開發工作流，`https://app.notion.com/p/37dbaa9ca5ec802da4d4fa8bfaa30eca`
- Notion source：CLI-Anything：適合列為「Agent 可操作工具層」候選，`https://app.notion.com/p/37dbaa9ca5ec80bfae5bd1e7e470bd3f`
- Notion source：對 Taiwan Jackpot Genius 的導入優先級，`https://app.notion.com/p/Taiwan-Jackpot-Genius-37ebaa9ca5ec80a2b6ddfac6c1887309`
- Notion source：GitHub 上的 Project Headroom，`https://app.notion.com/p/GitHub-Project-Headroom-37ebaa9ca5ec802dbd80ff3d9e99ac31`
- Conversation source：Memory Layer / Dreaming-style Codex architecture upgrade, 2026-06-15 Asia/Taipei.
- Reference：Anthropic Dreams documentation，`https://platform.claude.com/docs/en/managed-agents/dreams`
- Notion source：Loop Engineering Agent methodology，`https://app.notion.com/p/382baa9ca5ec808f9befceb5659c6f09`
- Notion source：Loop Engineering formal adoption conclusion，`https://app.notion.com/p/382baa9ca5ec8013a108c23882f0fc49`
- Fetched through Notion connector on 2026-06-14 and 2026-06-17 Asia/Taipei.
