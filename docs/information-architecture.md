# Information Architecture

版本：v0.1
狀態：Active
最後更新：2026-06-13

## 1. 目的

本文件是 `WBS-01.05 建立 UX sitemap 與資訊架構` 的 repo 版基準。它定義 Taiwan Jackpot Genius 的 route inventory、資訊層級、導航規則、角色存取邊界與核心使用者流程對應。

本文件不代表前端已 scaffold；`apps/web` 仍屬 WBS-06。後續建立 Next.js / React frontend 時，應以本文件拆 routes、layout、navigation、權限 guard、SEO 與驗收測試。

相關文件：

- PRD：`docs/prd.md`
- 功能規格：`docs/feature-specifications.md`
- 使用者角色：`docs/user-roles.md`
- 核心使用者流程：`docs/core-user-flows.md`
- 前端設計規則：`docs/frontend-design-foundation.md`

## 2. IA 原則

- 先讓使用者完成資料查詢、趨勢查看與推薦產生，不建立純行銷 landing page。
- 公開資料與會員資料分層清楚。
- 推薦流程必須在產生前顯示並要求確認 disclaimer。
- 後台入口需和一般會員流程分離。
- 合規內容不是頁尾裝飾，需能從推薦、回測、註冊與會員流程直接抵達。
- Mobile 主要推薦流程需控制在三個主要步驟內：選遊戲、確認設定與聲明、查看結果。

## 3. 資訊層級

| Layer | Purpose | Primary Routes |
| --- | --- | --- |
| Public Data Layer | 不登入也能理解遊戲、歷史開獎與統計。 | `/`, `/games/*`, `/history`, `/analytics` |
| Recommendation Layer | 產生一次性或會員推薦，強制風險聲明。 | `/recommend`, `/games/*` |
| Member Layer | 保存推薦、查看對獎、管理帳號與偏好。 | `/dashboard`, `/dashboard/recommendations`, `/account` |
| Admin / Ops Layer | 管理資料匯入、模型、使用者與系統狀態。 | `/admin`, `/admin/*` |
| Compliance Layer | 服務條款、隱私、理性投注與免責說明。 | `/responsible-gaming`, `/privacy`, `/terms` |

## 4. Route Inventory

| Route | Page / Area | Primary Roles | Stage | Notes |
| --- | --- | --- | --- | --- |
| `/` | 首頁 | guest, member | MVP | 近期開獎、遊戲入口、查詢、推薦 CTA、風險聲明。 |
| `/games` | 遊戲總覽 | guest, member | MVP | 可由首頁區塊取代；若建立需列出三款遊戲。 |
| `/games/lotto649` | 大樂透詳情 | guest, member | MVP | 規則、近期開獎、統計、推薦入口。 |
| `/games/super-lotto638` | 威力彩詳情 | guest, member | MVP | 需呈現第一區 / 第二區差異。 |
| `/games/daily-cash` | 今彩 539 詳情 | guest, member | MVP | 無特別號，號碼池 1-39。 |
| `/history` | 歷史查詢 | guest, member | MVP | 遊戲、日期、期別篩選。 |
| `/analytics` | 趨勢分析 | guest, member | MVP | hot/cold/frequency/missing-periods，v1.0 擴充圖表。 |
| `/recommend` | AI 推薦 | guest, member | MVP | disclaimer gate，推薦結果與保存 CTA。 |
| `/dashboard` | 會員儀表板 | member | MVP | 會員首頁，可導向推薦紀錄與帳號。 |
| `/dashboard/recommendations` | 推薦紀錄 | member | MVP | 保存推薦、對獎狀態、model version。 |
| `/backtesting` | 回測中心 | guest, member, admin | v1.0 | random baseline 與策略比較；需顯示非未來保證。 |
| `/account` | 帳號與偏好 | member | MVP | profile、通知、隱私、理性投注偏好。 |
| `/responsible-gaming` | 理性投注 | guest, member | MVP | 18+、預算提醒、自我檢測、求助資訊。 |
| `/privacy` | 隱私權政策 | guest, member | MVP | 資料蒐集、使用、刪除、匯出與第三方服務。 |
| `/terms` | 服務條款 | guest, member | MVP | 非售彩券、非代購、非保證、使用規則。 |
| `/admin` | 管理後台首頁 | admin, ops, reviewer | MVP limited | 資料狀態與系統摘要，需 RBAC。 |
| `/admin/data-import` | 資料匯入 | admin, ops, reviewer | v1.0 | dry-run validation、匯入報告、audit log。 |
| `/admin/models` | 模型與回測管理 | admin, ops, reviewer | v1.0 | model version、strategy、baseline、backtest status。 |
| `/admin/users` | 使用者管理 | admin | v1.0 | 帳號狀態與角色；個資需遮罩。 |
| `/admin/system` | 系統狀態 | admin, ops | v1.0 | job、queue、cache、error、audit summary。 |

## 5. Primary Navigation

桌面版主導航建議：

| Label | Route | Reason |
| --- | --- | --- |
| 首頁 | `/` | 回到產品總覽與近期開獎。 |
| 遊戲 | `/games` or menu | 進入三款遊戲頁。 |
| 歷史 | `/history` | 高頻查詢入口。 |
| 趨勢 | `/analytics` | 高頻資料分析入口。 |
| 推薦 | `/recommend` | 主要轉換流程。 |
| 紀錄 | `/dashboard/recommendations` | 會員功能；未登入導向登入。 |

次導航與頁尾：

- `/responsible-gaming`
- `/privacy`
- `/terms`
- `/backtesting`，v1.0 或資料分析入口。
- `/admin`，僅授權角色可見。

Mobile bottom / compact navigation 建議只保留：

- 首頁。
- 歷史。
- 趨勢。
- 推薦。
- 我的。

## 6. Access Matrix

| Route Group | guest | member | admin | ops | reviewer |
| --- | --- | --- | --- | --- | --- |
| `/`, `/games/*`, `/history`, `/analytics` | Read | Read | Read | Read | Read |
| `/recommend` | Generate one-time | Generate and save candidate | Generate | Generate | Generate |
| `/dashboard/*` | No | Own data only | No by default | No by default | No by default |
| `/account` | No | Own account only | No by default | No by default | No by default |
| `/backtesting` | Public summary | Public summary | Admin summary | Ops summary | Review summary |
| `/admin` | No | No | Yes | Limited | Limited |
| `/admin/data-import` | No | No | Yes | Yes | Review / approve |
| `/admin/models` | No | No | Yes | Limited | Review |
| `/admin/users` | No | No | Yes | No by default | No by default |
| `/admin/system` | No | No | Limited | Yes | Limited |
| `/responsible-gaming`, `/privacy`, `/terms` | Read | Read | Read | Read | Read |

`Limited` 表示只能在職責範圍內查看摘要或遮罩資料，並需留存操作紀錄。

## 7. User Flow Mapping

| Flow | Primary Routes | Required API / Data |
| --- | --- | --- |
| `GF-01` 訪客查看歷史開獎 | `/`, `/games/[code]`, `/history` | `GET /api/games`, `GET /api/games/{code}/draws` |
| `GF-02` 訪客查看趨勢分析 | `/games/[code]`, `/analytics` | `GET /api/games/{code}/stats` |
| `GF-03` 訪客產生一次性推薦 | `/recommend`, `/games/[code]` | `POST /api/recommendations` |
| `MF-01` 會員登入後產生推薦 | `/recommend`, login flow | auth API planned, `POST /api/recommendations` |
| `MF-02` 會員保存推薦紀錄 | `/recommend`, `/dashboard/recommendations` | recommendation persistence API planned |
| `MF-03` 開獎後自動對獎 | background job, `/dashboard/recommendations` | result checking service/API planned |
| `MF-04` 會員查看命中結果 | `/dashboard/recommendations` | `GET /api/recommendations/me` planned |
| `AF-01` 管理員匯入資料 | `/admin/data-import` | admin import API planned |
| `AF-02` 管理員查看資料更新狀態 | `/admin`, `/admin/data-import` | admin data status API planned |
| `AF-03` 管理員查看模型版本與回測結果 | `/admin/models`, `/backtesting` | backtest/model API planned |

## 8. Page-Level Content Rules

### Public Data Pages

- 優先顯示實際開獎資料、時間範圍、樣本數與資料更新狀態。
- 圖表與統計需帶有「歷史統計不代表未來結果」概念。
- 不使用刺激投注、倒數、錯失恐懼或保證語氣。

### Recommendation Pages

- 產生推薦前必須出現 disclaimer confirmation。
- 產生後先顯示號碼與 explanation，再顯示保存或登入 CTA。
- 訪客結果不得被誤導為已保存。
- 回應需顯示 `modelVersion` 或可查看的策略資訊。

### Member Pages

- 僅顯示自己的資料。
- 空狀態提供「產生推薦」入口，不催促投注。
- 對獎狀態需清楚區分 pending、checked、data delayed。

### Admin Pages

- 需要 RBAC guard。
- 高風險操作二次確認。
- 資料匯入需先 dry-run，並顯示新增、重複、異常與來源。
- 個資預設遮罩。

### Compliance Pages

- 可從 footer、推薦流程、註冊流程、會員帳號頁抵達。
- 內容需維持保守、清楚、非誘導。

## 9. SEO 與公開頁策略

公開可索引候選：

- `/`
- `/games/lotto649`
- `/games/super-lotto638`
- `/games/daily-cash`
- `/history`
- `/analytics`
- `/responsible-gaming`
- `/privacy`
- `/terms`

不建議公開索引：

- `/dashboard/*`
- `/account`
- `/admin/*`
- 使用者特定推薦結果。

SEO 文案不得使用「必中」、「破解」、「穩賺」、「提高中獎保證」等承諾性關鍵字。

## 10. Frontend Scaffold Guidance

WBS-06 開始時，建議 route scaffold 順序：

1. `/games/[code]`：直接串接目前已存在的 games / draws / stats API。
2. `/recommend`：串接 `POST /api/recommendations`，落實 disclaimer gate。
3. `/history`：抽出篩選與開獎表格。
4. `/analytics`：將 stats API 視覺化。
5. `/dashboard/recommendations`：等推薦保存 API 確認後實作。
6. `/admin`：等 auth / RBAC boundary 確認後實作。

驗收條件：

- routes 與本文件一致，或變更時同步更新本文件。
- mobile navigation 不超過主要 5 個入口。
- 推薦流程 mobile 主要步驟不超過 3 步。
- 所有 protected routes 有明確未登入與未授權狀態。
