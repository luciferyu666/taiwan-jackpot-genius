# 核心使用者流程

版本：v0.1
狀態：Draft
最後更新：2026-06-12

## 1. 目的

本文件定義 Taiwan Jackpot Genius 的核心使用者流程，作為後續資訊架構、前端頁面、API、資料模型、測試案例與驗收標準的共同依據。

相關文件：

- PRD：`docs/prd.md`
- 使用者角色：`docs/user-roles.md`
- API contract：`docs/04-api-contract.md`
- 資料模型：`docs/03-data-model.md`

## 2. 流程總覽

| 流程代碼 | 流程名稱 | 主要角色 | MVP |
| --- | --- | --- | --- |
| `GF-01` | 訪客查看歷史開獎 | 訪客 | Yes |
| `GF-02` | 訪客查看趨勢分析 | 訪客 | Yes |
| `GF-03` | 訪客產生一次性推薦 | 訪客 | Yes |
| `MF-01` | 會員登入後產生推薦 | 一般會員 | Yes |
| `MF-02` | 會員保存推薦紀錄 | 一般會員 | Yes |
| `MF-03` | 開獎後自動對獎 | 系統排程 / 一般會員 | Yes |
| `MF-04` | 會員查看命中結果 | 一般會員 | Yes |
| `AF-01` | 管理員匯入資料 | 管理員 / 系統維運人員 / 內容資料審核人員 | MVP: Limited |
| `AF-02` | 管理員查看資料更新狀態 | 管理員 | Yes |
| `AF-03` | 管理員查看模型版本與回測結果 | 管理員 | v1.0 |

## 3. 共通流程規則

- 所有推薦流程都必須顯示非保證中獎聲明。
- 所有推薦流程都不得引導使用者購買、代購或投注。
- 任何推薦結果都必須包含 strategy、model version 與 explanation。
- 會員只能查看自己的推薦紀錄與命中結果。
- 管理員、維運人員與審核人員的後台操作需具備 audit log。
- 資料匯入、資料覆蓋、模型版本切換、手動對獎等高風險操作不可靜默執行。

## 4. 訪客流程

### GF-01 訪客查看歷史開獎

目標：訪客可以不登入查詢公開歷史開獎資料。

入口：

- 首頁近期開獎區塊。
- 遊戲頁 `/games/:code`。
- 歷史查詢頁 `/history`。

前置條件：

- 遊戲設定已存在。
- 對應遊戲已有匯入且驗證通過的開獎資料。

主要步驟：

1. 訪客進入首頁或歷史查詢頁。
2. 系統顯示支援遊戲：大樂透、威力彩、今彩 539。
3. 訪客選擇遊戲。
4. 訪客可輸入期別、日期區間或直接查看近期開獎。
5. 系統回傳符合條件的開獎資料。
6. UI 顯示主號、特別號/第二區、開獎日期、期別與資料來源時間。

主要資料/API：

- `GET /api/games`
- `GET /api/games/{code}/draws`
- `lottery_games`
- `lottery_draws`
- `draw_numbers`

例外處理：

- 查無資料：顯示空狀態，不顯示錯誤頁。
- 遊戲代碼不支援：顯示不支援遊戲提示。
- 資料尚未更新：顯示最後更新時間與資料延遲提示。

驗收條件：

- 訪客不登入即可查詢公開歷史開獎。
- 可依遊戲、日期、期別篩選。
- 號碼顯示符合該遊戲規則。

### GF-02 訪客查看趨勢分析

目標：訪客可以查看公開統計趨勢，理解歷史資料分布。

入口：

- 遊戲頁趨勢區塊。
- 趨勢分析頁 `/analytics`。

前置條件：

- 對應遊戲已有足夠歷史資料。
- 統計特徵已建立或可即時計算。

主要步驟：

1. 訪客進入遊戲頁或趨勢分析頁。
2. 訪客選擇遊戲與時間範圍。
3. 系統載入統計摘要。
4. UI 顯示熱門號、冷門號、遺漏期數、出現頻率。
5. UI 顯示奇偶比、大小比、總和分布等圖表。
6. UI 顯示提醒：歷史統計不代表未來必然開出。

主要資料/API：

- `GET /api/games/{code}/stats`
- `lottery_draws`
- `draw_numbers`
- feature/statistics cache

例外處理：

- 資料量不足：顯示資料不足提示與目前可用期數。
- 統計計算失敗：顯示可重試狀態並記錄錯誤。

驗收條件：

- 至少提供熱門號、冷門號、遺漏期數、頻率圖。
- 所有趨勢頁都顯示非預測性提示。

### GF-03 訪客產生一次性推薦

目標：訪客可以產生一次不保存的 AI 輔助推薦，降低首次使用門檻。

入口：

- 首頁 CTA。
- 遊戲頁推薦區塊。
- AI 推薦頁 `/recommend`。

前置條件：

- 訪客已選擇遊戲。
- 訪客已確認風險聲明。
- 推薦服務可用。

主要步驟：

1. 訪客選擇遊戲。
2. 訪客選擇策略或使用預設策略。
3. 訪客選擇產生組數，範圍為 1-10。
4. 系統顯示風險聲明並要求確認。
5. 系統產生推薦組合。
6. UI 顯示號碼、策略、model version、explanation。
7. UI 提示登入後可保存紀錄。

主要資料/API：

- `POST /api/recommendations`
- `lottery_games`
- feature snapshot
- recommendation strategy config

資料保存規則：

- 訪客推薦預設不保存為會員紀錄。
- 可保存匿名 telemetry，但不可包含可識別個資。

例外處理：

- 未確認風險聲明：拒絕產生推薦。
- 組數超過上限：顯示表單驗證錯誤。
- 推薦服務失敗：顯示重試提示，不顯示保證性文案。

驗收條件：

- 訪客可完成一次性推薦。
- 推薦結果包含 explanation 與非保證聲明。
- 未登入狀態不產生會員推薦紀錄。

## 5. 會員流程

### MF-01 會員登入後產生推薦

目標：會員登入後可產生推薦，並可選擇保存。

入口：

- `/recommend`
- `/games/:code`
- `/dashboard/recommendations`

前置條件：

- 使用者已登入。
- 使用者帳號狀態正常。
- 使用者已確認推薦風險聲明。

主要步驟：

1. 會員登入。
2. 會員選擇遊戲、策略與組數。
3. 系統驗證遊戲規則與請求參數。
4. 系統產生推薦組合。
5. UI 顯示推薦、explanation、model version 與保存選項。
6. 若會員選擇保存，進入 `MF-02`。

主要資料/API：

- `POST /api/auth/login`
- `GET /api/me`
- `POST /api/recommendations`
- `users`
- `recommendations`

例外處理：

- 未登入或 session 過期：導向登入。
- 帳號停用：拒絕操作並顯示聯絡提示。
- 風險聲明未確認：拒絕產生或保存。

驗收條件：

- 會員可登入後產生推薦。
- 推薦回應包含 strategy、model version、explanation。

### MF-02 會員保存推薦紀錄

目標：會員可以保存推薦紀錄，日後查看與對獎。

入口：

- 推薦結果頁。
- 會員推薦紀錄頁。

前置條件：

- 會員已登入。
- 已產生推薦結果。
- 會員已確認風險聲明。

主要步驟：

1. 會員在推薦結果頁點選保存。
2. 系統保存 game、numbers、strategy、model version、feature snapshot、explanation、target draw。
3. 系統標記 result status 為未開獎或待對獎。
4. UI 顯示保存成功。
5. 會員可在 `/dashboard/recommendations` 查看紀錄。

主要資料/API：

- `POST /api/recommendations`
- `GET /api/recommendations/me`
- `recommendations`
- `recommendation_results`

例外處理：

- 重複保存同一批結果：提示已保存或建立新的推薦批次規則。
- 保存失敗：保留頁面狀態並允許重試。
- target draw 不存在：允許保存但標記待關聯。

驗收條件：

- 每筆保存紀錄包含 user id、game id、numbers、strategy、model version、created at。
- 會員只能看到自己的推薦紀錄。

### MF-03 開獎後自動對獎

目標：官方開獎資料匯入後，系統自動比對未對獎的會員推薦紀錄。

觸發方式：

- Draw result sync job。
- Data import job 完成後觸發。
- 管理員手動觸發對獎，需留 audit log。

前置條件：

- 新開獎資料已匯入並通過驗證。
- 存在 target draw 或可依遊戲/日期/期別關聯的推薦紀錄。
- 對獎規則已依遊戲設定定義。

主要步驟：

1. 系統匯入或同步新開獎資料。
2. 系統驗證號碼範圍、數量、重複、期別唯一性。
3. 系統找出待對獎推薦紀錄。
4. 系統依遊戲規則計算主號命中數與特別號/第二區命中數。
5. 系統建立或更新 `recommendation_results`。
6. 系統更新推薦紀錄 result status。
7. v1.0 可觸發通知。

主要資料/API：

- `POST /api/recommendations/{id}/check`
- `lottery_draws`
- `draw_numbers`
- `recommendations`
- `recommendation_results`
- background jobs

例外處理：

- 開獎資料未通過驗證：不執行對獎，標記資料錯誤。
- 推薦紀錄無法關聯期別：保留待對獎狀態。
- 對獎 job 部分失敗：支援 idempotent retry。

驗收條件：

- 對獎可重跑且不產生重複結果。
- 命中主號與特別號/第二區的計算有單元測試。

### MF-04 會員查看命中結果

目標：會員可在開獎後查看自己的推薦命中狀態。

入口：

- `/dashboard/recommendations`
- 推薦紀錄詳情頁。
- 通知連結，v1.0。

前置條件：

- 會員已登入。
- 推薦紀錄已保存。

主要步驟：

1. 會員進入推薦紀錄頁。
2. 系統載入會員自己的推薦紀錄。
3. UI 顯示每筆紀錄的 game、numbers、strategy、model version、created at。
4. 若已對獎，UI 顯示主號命中數、特別號/第二區命中數、獎項等級。
5. 若尚未開獎，UI 顯示待開獎或待對獎狀態。
6. UI 顯示歷史回測不代表未來績效的提醒。

主要資料/API：

- `GET /api/recommendations/me`
- `recommendations`
- `recommendation_results`

例外處理：

- 沒有推薦紀錄：顯示空狀態與產生推薦入口。
- 尚未對獎：顯示預計開獎期別或等待資料更新。
- 資料載入失敗：顯示重試與錯誤追蹤。

驗收條件：

- 會員只能查看自己的紀錄。
- 已對獎紀錄清楚顯示命中數與非保證提醒。

## 6. 管理員流程

### AF-01 管理員匯入資料

目標：管理員或授權角色可匯入官方歷史開獎資料，並保留驗證與操作紀錄。

入口：

- 管理後台資料匯入頁。
- 維運 CLI / scheduled job。

前置條件：

- 使用者具備管理員、維運或資料審核權限。
- 資料來源格式已定義。
- 匯入前已備份或具備可回復策略。

主要步驟：

1. 管理員進入資料匯入頁。
2. 系統顯示目前資料版本、最後更新時間與匯入狀態。
3. 管理員上傳或選擇官方資料來源。
4. 系統解析資料並執行 dry-run validation。
5. 系統顯示驗證結果：新增期數、重複期數、異常期數。
6. 管理員確認匯入。
7. 系統寫入 `lottery_draws` 與 `draw_numbers`。
8. 系統記錄 import log 與 audit log。
9. 系統觸發統計特徵重建與自動對獎。

主要資料/API：

- Admin import API，待定。
- `lottery_draws`
- `draw_numbers`
- import logs
- audit logs

例外處理：

- 欄位缺漏：拒絕匯入。
- 號碼不符合遊戲規則：拒絕該期並顯示錯誤。
- 重複期別：依策略 skip 或 update，但 update 需高風險確認。
- 匯入部分失敗：整批 rollback 或建立可追蹤 partial failure report。

驗收條件：

- 匯入前必須先 dry-run validation。
- 匯入結果可追蹤來源、時間、操作者與驗證結果。

### AF-02 管理員查看資料更新狀態

目標：管理員可確認資料是否更新、是否異常、是否需要人工處理。

入口：

- 管理後台資料狀態頁。

前置條件：

- 使用者具備管理員權限。
- 系統已記錄資料匯入狀態。

主要步驟：

1. 管理員進入資料狀態頁。
2. 系統顯示各遊戲最後匯入時間、最後期別、資料來源與驗證狀態。
3. 系統顯示缺漏偵測、異常筆數、最近匯入 job 狀態。
4. 管理員可查看匯入報告與錯誤原因。
5. 管理員可轉交內容/資料審核人員覆核。

主要資料/API：

- Admin data status API，待定。
- import logs
- job status
- validation reports

例外處理：

- 最近匯入失敗：顯示失敗時間、原因、重試建議。
- 資料延遲：顯示官方資料更新頻率與目前延遲天數。

驗收條件：

- 管理員能看到每款遊戲的資料新鮮度。
- 異常資料可追蹤到原因與處理狀態。

### AF-03 管理員查看模型版本與回測結果

目標：管理員可查看目前推薦模型版本、策略設定與歷史回測表現。

MVP 狀態：

- MVP 可先顯示目前 rule-based model version。
- 完整回測 dashboard 屬於 v1.0。

入口：

- 管理後台模型頁。
- 回測中心 `/backtesting`。

前置條件：

- 模型版本有明確命名。
- 推薦紀錄保存 model version。
- 回測 job 已產生策略結果。

主要步驟：

1. 管理員進入模型版本頁。
2. 系統顯示目前啟用模型版本、策略清單、最後更新時間。
3. 系統顯示各策略回測摘要。
4. 管理員可查看 random baseline 與 AI/rule-based 策略比較。
5. v1.0 可顯示 walk-forward backtest、Hit@K、Prize Tier Hit Rate、Coverage、Diversity。

主要資料/API：

- `GET /api/backtests/{strategy}`
- model registry，待定。
- backtest results，待定。
- recommendation records

例外處理：

- 尚無回測結果：顯示尚未建立回測資料。
- 模型版本與推薦紀錄不一致：標記資料品質警告。
- 回測 job 失敗：顯示失敗原因與重跑入口。

驗收條件：

- 所有推薦紀錄都可追蹤 model version。
- 回測結果必須與 random baseline 比較。
- UI 顯示歷史回測不代表未來績效。

## 7. 跨流程驗收標準

- 訪客可以完成歷史查詢、趨勢查看、一次性推薦。
- 會員可以登入、產生推薦、保存推薦、查看對獎結果。
- 系統可在開獎資料匯入後自動對獎。
- 管理員可以查看資料更新狀態。
- 管理員資料匯入需先 dry-run validation。
- 管理員模型版本與回測結果頁在 MVP 可顯示基本版本資訊，v1.0 補齊完整回測。
- 所有推薦與回測流程都顯示非保證中獎提示。

## 8. 待確認事項

- 訪客一次性推薦是否需要 rate limit 或 CAPTCHA。
- 訪客推薦是否可分享連結，若可分享需避免保存個資。
- 管理員匯入資料是 MVP 必做，還是先由維運 CLI 完成。
- v1.0 的通知通道優先順序。
- 模型版本 registry 使用 MLflow、資料表或簡化設定檔。

