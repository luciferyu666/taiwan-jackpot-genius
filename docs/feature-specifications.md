# Feature Specifications

版本：v0.1
狀態：Active
最後更新：2026-06-13

## 1. 目的

本文件是 `WBS-01.04 建立功能規格文件` 的 repo 版規格基準。它把 PRD、使用者角色、核心使用者流程、v1.0 開發計畫與目前 API vertical slices 收斂成可實作、可測試、可拆票的產品功能規格。

後續前端頁面、API endpoint、資料模型、測試案例與驗收標準若和本文件衝突，需先更新本文件或在對應實作任務中明確記錄取捨。

相關文件：

- PRD：`docs/prd.md`
- 使用者角色：`docs/user-roles.md`
- 核心使用者流程：`docs/core-user-flows.md`
- 資訊架構：`docs/information-architecture.md`
- v1.0 開發計畫 snapshot：`docs/development-plan-v1.0.md`
- API contract：`docs/04-api-contract.md`
- 合規與理性投注：`docs/05-compliance-and-responsible-gaming.md`

## 2. 產品邊界

所有功能都必須遵守下列邊界：

- 不販售彩券。
- 不代購彩券。
- 不兌獎或代領獎金。
- 不保證中獎。
- 不提供投資報酬承諾。
- 不宣稱精準預測、破解開獎或提高中獎保證。
- 不暗示與台灣彩券或主管機關有官方合作、代理、授權或背書，除非取得正式授權。

推薦、統計、回測與圖表功能都只能表述為「歷史資料、統計特徵與娛樂參考」，不得包裝成未來結果承諾。

## 3. 功能階段與狀態

| Stage | Meaning |
| --- | --- |
| MVP | 需要支撐第一版端到端產品核心流程。 |
| v1.0 | 建立可信度、營運能力、會員長期使用與後台管理。 |
| Later | 不屬於 MVP / v1.0，需另開產品決策。 |

| Status | Meaning |
| --- | --- |
| API partial | 已有部分 API 或 domain 行為，但尚未有完整產品 UI / persistence。 |
| Planned | 規格已定義，尚未實作。 |
| Deferred | 本階段不做，保留後續評估。 |

## 4. 共通驗收規則

- 每個公開頁面需可讓使用者理解本產品不是售彩券或保證中獎服務。
- 推薦相關功能必須要求使用者接受風險聲明後才可產生或保存推薦。
- 所有推薦結果必須保留 `strategy`、`modelVersion`、`explanation` 與 disclaimer。
- 會員資料與推薦紀錄只能由資料擁有者存取；後台只能在最小權限下查看必要摘要。
- 管理、資料匯入、模型版本、對獎與高風險操作需具備 audit log 設計。
- API response shape 變更需同步 `docs/04-api-contract.md` 與 `packages/shared`。
- 回測與策略比較必須包含 random baseline，且不得使用未來資料。

## 5. 功能總覽

| ID | Feature | Primary Route | Stage | Current Status |
| --- | --- | --- | --- | --- |
| FS-01 | 首頁 | `/` | MVP | Planned |
| FS-02 | 遊戲詳情 | `/games/[code]` | MVP | API partial |
| FS-03 | 歷史查詢 | `/history` | MVP | API partial |
| FS-04 | 趨勢分析 | `/analytics` | MVP | API partial |
| FS-05 | AI 推薦 | `/recommend` | MVP | API partial |
| FS-06 | 推薦紀錄 | `/dashboard/recommendations` | MVP | Planned |
| FS-07 | 回測中心 | `/backtesting` | v1.0 | Planned |
| FS-08 | 會員與帳號 | `/account` | MVP | Planned |
| FS-09 | 管理後台 | `/admin` | v1.0, MVP limited | Planned |
| FS-10 | 理性投注 | `/responsible-gaming` | MVP | Planned |
| FS-11 | 隱私權政策 | `/privacy` | MVP | Planned |
| FS-12 | 服務條款 | `/terms` | MVP | Planned |

## 6. FS-01 首頁

目標：

- 讓訪客快速理解產品定位、支援遊戲、近期開獎、統計入口與推薦入口。
- 明確傳達非保證中獎、非售彩券、非代購服務的邊界。

主要角色：

- 訪客。
- 一般會員。

入口：

- `/`

主要工作：

- 顯示三款 MVP 遊戲入口：大樂透、威力彩、今彩 539。
- 顯示近期開獎摘要。
- 提供歷史查詢、趨勢分析、產生推薦的主要入口。
- 顯示固定風險聲明摘要與理性投注入口。

主要資料 / API：

- `GET /api/games`
- `GET /api/games/{code}/draws?limit=1`
- 未來可加入統計摘要 API。

驗收條件：

- 首頁第一屏可辨識產品是臺灣彩券資料分析與推薦參考平台。
- 支援遊戲入口連到對應 `/games/[code]`。
- CTA 不使用保證或收益承諾文案。
- 即使資料尚未載入，也能顯示可理解的空狀態與資料延遲提示。

Deferred：

- 行銷型 landing animation。
- 個人化首頁。

## 7. FS-02 遊戲詳情

目標：

- 讓使用者在單一遊戲上下文中查看規則、近期開獎、統計摘要與推薦入口。

主要角色：

- 訪客。
- 一般會員。

入口：

- `/games/lotto649`
- `/games/super-lotto638`
- `/games/daily-cash`

主要工作：

- 顯示該遊戲規則、號碼範圍、選號數與特別號 / 第二區規則。
- 顯示近期開獎列表。
- 顯示熱門號、冷門號、頻率與遺漏期數摘要。
- 引導至完整歷史查詢、趨勢分析與推薦頁。

主要資料 / API：

- `GET /api/games/{code}`
- `GET /api/games/{code}/draws`
- `GET /api/games/{code}/stats`

驗收條件：

- 遊戲頁不得硬寫規則；需以 shared config / API 資料為準。
- 號碼顯示符合該遊戲規則。
- 威力彩第二區、大樂透特別號、今彩 539 無特別號差異需清楚呈現。
- 頁面需顯示歷史統計不代表未來結果。

Deferred：

- SEO 長文內容。
- 遊戲規則異動歷史。

## 8. FS-03 歷史查詢

目標：

- 讓使用者依遊戲、期別與日期區間查詢公開開獎資料。

主要角色：

- 訪客。
- 一般會員。
- 內容 / 資料審核人員，僅作公開資料檢視。

入口：

- `/history`
- 遊戲頁歷史區塊。

主要工作：

- 選擇遊戲。
- 輸入期別或日期區間。
- 控制筆數與排序。
- 查看主號、特別號 / 第二區、開獎日期、期別與資料來源狀態。

主要資料 / API：

- `GET /api/games`
- `GET /api/games/{code}/draws`

驗收條件：

- 訪客不登入即可查詢公開歷史開獎。
- 查無資料時顯示空狀態，不顯示系統錯誤。
- 日期、期別與號碼格式需一致。
- 未來 DB-backed import 上線後，需保留來源追蹤與資料更新時間。

Deferred：

- CSV 匯出。
- 跨遊戲進階搜尋。

## 9. FS-04 趨勢分析

目標：

- 讓使用者以資料產品方式理解歷史號碼分布，而不是將統計解讀為預測承諾。

主要角色：

- 訪客。
- 一般會員。
- 資料分析型使用者。

入口：

- `/analytics`
- 遊戲頁趨勢區塊。

主要工作：

- 選擇遊戲與時間範圍。
- 查看熱門號、冷門號、全號碼頻率與遺漏期數。
- v1.0 擴充奇偶比、大小比、總和分布、pair / triple co-occurrence。

主要資料 / API：

- `GET /api/games/{code}/stats`
- 未來 chart data API。

驗收條件：

- MVP 至少提供 hot / cold / frequency / missing-periods。
- 所有圖表需有資料範圍、樣本期數與非預測提醒。
- 資料不足時顯示資料不足提示。
- 圖表不得用誤導性文案暗示未來開獎方向。

Deferred：

- 高互動圖表儀表板。
- 策略疊圖與個人化視圖。

## 10. FS-05 AI 推薦

目標：

- 讓訪客或會員產生具備說明理由的參考號碼組合。

主要角色：

- 訪客。
- 一般會員。

入口：

- `/recommend`
- `/games/[code]`
- 首頁 CTA。

主要工作：

- 選擇遊戲。
- 選擇策略，MVP 預設 `balanced`。
- 選擇產生組數，範圍 1-10。
- 必須接受風險聲明。
- 顯示推薦號碼、策略、model version、score、explanation 與 disclaimer。
- 會員可接續保存紀錄。

主要資料 / API：

- `POST /api/recommendations`
- `GET /api/games`
- `GET /api/games/{code}/stats`

驗收條件：

- `disclaimerAccepted` 不為 `true` 時不得產生推薦。
- 推薦結果不得使用隨機難以測試的輸出作為核心策略，除非策略明確標示並可重現。
- 推薦文案必須使用娛樂與資料分析參考語氣。
- 會員保存功能未完成前，UI 需清楚標示訪客推薦不保存。

Deferred：

- 多策略 ensemble。
- 個人偏好輸入。
- 分享連結。

## 11. FS-06 推薦紀錄

目標：

- 讓會員保存、查看、管理推薦紀錄，並在開獎後查看命中狀態。

主要角色：

- 一般會員。

入口：

- `/dashboard/recommendations`
- 推薦結果頁保存動作。

主要工作：

- 保存推薦批次與每組號碼。
- 查看 game、numbers、strategy、modelVersion、explanation、generatedAt、targetDraw。
- 查看 pending / checked 狀態。
- 對獎後顯示主號命中數與特別號 / 第二區命中數。
- 支援會員刪除或匯出自己的紀錄，v1.0。

主要資料 / API：

- `GET /api/recommendations/me`，planned。
- `POST /api/recommendations/{id}/check`，planned。
- `recommendations`
- `recommendation_results`

驗收條件：

- 會員只能讀取自己的推薦紀錄。
- 每筆紀錄需保存 `modelVersion`、`strategy`、`disclaimerAccepted` 與產生時間。
- 對獎結果可重跑且不得產生重複結果。
- 不得顯示獎金保證或下注引導。

Deferred：

- 通知中心。
- 批次匯出與完整資料下載。

## 12. FS-07 回測中心

目標：

- 讓使用者與管理角色理解策略在歷史資料中的表現與限制。

主要角色：

- 資料分析型使用者。
- 管理員。
- 系統維運人員。
- 內容 / 資料審核人員。

入口：

- `/backtesting`
- `/admin/models`

主要工作：

- 選擇遊戲、策略與歷史區間。
- 顯示 random baseline、rule-based strategy 與未來 AI strategy 的比較。
- 顯示 Hit@K、Prize Tier Hit Rate、Coverage、Diversity 等摘要。
- 顯示 leakage check 與資料版本。

主要資料 / API：

- `GET /api/backtests/{strategy}`，planned。
- model registry / backtest results，planned。

驗收條件：

- 所有回測必須和 random baseline 比較。
- 回測不得使用未來資料。
- 頁面需明確說明歷史表現不代表未來結果。
- 模型版本與資料版本需可追蹤。

Deferred：

- 自訂策略回測。
- 互動式策略參數調整。

## 13. FS-08 會員與帳號

目標：

- 讓使用者建立會員狀態、管理基本帳號、偏好、隱私與資料權利。

主要角色：

- 一般會員。

入口：

- `/account`
- login / register flow，route 待前端 scaffold 時確認。

主要工作：

- 註冊與登入。
- 登出。
- 忘記密碼。
- 管理通知與理性投注偏好。
- 匯出或刪除個人資料，v1.0。

主要資料 / API：

- `POST /api/auth/register`，planned。
- `POST /api/auth/login`，planned。
- `POST /api/auth/logout`，planned。
- `GET /api/me`，planned。
- `DELETE /api/me`，planned。

驗收條件：

- 密碼需使用 Argon2id 或 bcrypt 雜湊。
- session / token 需使用安全 cookie 或等效保護。
- 錯誤訊息不得洩漏帳號是否存在。
- 個資最小化保存，敏感資料不得寫入 log。

Deferred：

- SSO。
- 多因素驗證。

## 14. FS-09 管理後台

目標：

- 讓授權角色管理資料更新狀態、匯入結果、模型版本、使用者狀態與系統健康。

主要角色：

- 管理員。
- 系統維運人員。
- 內容 / 資料審核人員。

入口：

- `/admin`
- `/admin/data-import`
- `/admin/models`
- `/admin/users`
- `/admin/system`

主要工作：

- 查看資料匯入狀態與資料品質報告。
- 觸發或審核資料匯入，需 dry-run。
- 查看模型版本與回測摘要。
- 管理使用者狀態與角色，v1.0。
- 查看系統健康、job 狀態與 audit log 摘要。

主要資料 / API：

- Admin data status API，planned。
- Admin import API，planned。
- Admin model / backtest API，planned。
- Admin user API，planned。

驗收條件：

- 後台需具備 RBAC。
- 高風險操作需 audit log。
- 匯入前必須 dry-run validation。
- 後台預設遮罩個資。

Deferred：

- 完整 operations console。
- 生產環境手動資料覆蓋。

## 15. FS-10 理性投注

目標：

- 提供年齡提醒、預算提醒、自我檢測、冷靜期提示與求助資源。

主要角色：

- 訪客。
- 一般會員。

入口：

- `/responsible-gaming`
- 推薦與回測頁的提醒連結。

主要工作：

- 顯示 18+ 提醒。
- 顯示非保證中獎與量力而為提醒。
- 提供自我檢測問題。
- 會員可設定預算提醒或冷靜期，v1.0。

主要資料 / API：

- Static content，MVP。
- Member preference API，planned。

驗收條件：

- 推薦相關頁面可連到此頁。
- 文案不得使用恐嚇、羞辱或誘導投注語氣。
- 會員偏好實作時需遵守隱私最小化。

## 16. FS-11 隱私權政策

目標：

- 清楚說明資料蒐集、使用、保存、刪除、匯出、第三方服務與使用者權利。

主要角色：

- 訪客。
- 一般會員。
- 管理角色。

入口：

- `/privacy`

主要工作：

- 說明公開資料與會員資料的差異。
- 說明推薦紀錄、模型版本、偏好與 telemetry 的使用方式。
- 說明資料刪除與匯出權利。
- 說明安全保護與聯絡方式。

驗收條件：

- 會員註冊與推薦保存前可查看隱私政策。
- 不承諾尚未實作的資料處理能力；若屬 planned 需標示或等實作後再發布。
- 不暴露內部安全細節。

## 17. FS-12 服務條款

目標：

- 定義平台使用條件、年齡限制、責任限制、非官方關係、非保證中獎、禁止濫用與內容聲明。

主要角色：

- 訪客。
- 一般會員。

入口：

- `/terms`

主要工作：

- 明確列出不販售、不代購、不兌獎、不保證、不投資承諾。
- 說明推薦與回測只供娛樂與資料分析參考。
- 說明帳號停用、禁止濫用、資料來源與免責範圍。

驗收條件：

- 註冊、推薦保存與頁尾可連到服務條款。
- 文案需經內容 / 資料審核人員或法務類 review。
- 條款不得與 PRD 產品邊界矛盾。

## 18. 下一批實作候選

依目前 API 與產品規格，建議後續 narrow slices：

1. WBS-11.03 / WBS-04.05：推薦對獎服務 vertical slice。
2. WBS-11.01：推薦紀錄保存 boundary，需先決定 auth scope。
3. WBS-06.01 + WBS-06.04：前端 scaffold 與第一個遊戲頁。
4. WBS-03.02 + WBS-03.03：official import format 與 DB-ready importer。
5. WBS-02.03：migration system 與初始 schema。
