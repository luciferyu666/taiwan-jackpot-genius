# 官方開獎資料導入 Pipeline

Status: auditable local-file slice

## 目標

建立可測試、可審計的官方開獎資料導入邊界，先支援管理者人工下載官方 CSV 後在本機執行 dry-run，再視 rejected rows 與資料審核結果決定是否寫入本機資料庫。

## 目前支援

- 來源 registry：`data/source-registry/official-lottery-sources.json`
- 格式規格：`docs/data/official-draw-format-v1.md`
- Runtime format definition：`OFFICIAL_DRAW_FORMAT` in `apps/api/src/tjg_api/domain/official_import.py`
- Domain importer：`apps/api/src/tjg_api/domain/official_import.py`
- 本機 CLI：`scripts/import-official-draws.ps1`
- Import job persistence：`import_jobs`
- Row-level audit persistence：`import_job_rows`
- 支援遊戲：
  - 大樂透：`lotto649`
  - 威力彩：`super-lotto638`
  - 今彩 539：`daily-cash`
- 支援日期：
  - 民國年格式，例如 `113/01/09`、`113年1月9日`
  - 西元 ISO 日期，例如 `2024-01-09`
- 支援欄位別名：
  - `遊戲名稱`
  - `期別`
  - `開獎日期`
  - `獎號1` 到 `獎號6`
  - `特別號`
  - `第二區`
- 支援清洗規則：
  - UTF-8 BOM。
  - delimiter 後空白。
  - 全形數字與全形標點。
  - header 內多餘空白。
  - `第...期` 期別 wrapper。
  - `民國...年...月...日` 日期前綴。
  - 數字千分位。
- 接受但忽略的官方 metadata 欄位：
  - `銷售總額`
  - `銷售注數`
  - `總獎金`

## 執行方式

Dry-run：

```powershell
.\scripts\import-official-draws.ps1 -Path C:\path\to\official.csv
```

寫入本機資料庫：

```powershell
.\scripts\import-official-draws.ps1 `
  -Path C:\path\to\official.csv `
  -Persist `
  -DatabaseUrl "postgresql+psycopg://postgres:postgres@localhost:15432/taiwan_jackpot_genius"
```

輸出為 JSON，包含：

- `formatVersion`
- `sourceChecksum`
- `totalRows`
- `acceptedCount`
- `rejectedCount`
- `qualityReport`
- `acceptedDraws`
- `rejectedRows`
- `persisted`
- `importJobRecorded`
- `importJobId`

若 CLI 指定 `-DatabaseUrl`，即使未指定 `-Persist` 也會記錄 dry-run import job，方便後續審核。若指定 `-Persist`，CLI 會寫入本機資料庫並記錄 persist import job。兩種模式都不代表 production database write。

## 安全與資料治理

- 目前不啟用遠端自動下載。
- 目前不啟用排程同步。
- 不提交官方原始大量資料檔，只提交小型 synthetic test fixture。
- 每列資料都必須通過既有彩券遊戲規則驗證。
- 重複的 `gameCode + drawNo` 會列入 `rejectedRows`，不得 silent drop。
- 每次記錄到資料庫的匯入作業都保存 source id、format version、dry-run/persist mode、SHA-256 source checksum、row counts、status、started/finished timestamps 與 summary；CLI 的 checksum 以原始檔案 bytes 計算。
- `import_job_rows` 保存 accepted/rejected row number、game code、draw number 與拒絕原因；不保存原始 row payload。
- 寫入資料庫前應先檢查 dry-run JSON。
- 格式版本目前為 `taiwan-lottery-official-draws-v1`；後續如果官方欄位改版，需新增格式版本或更新 alias coverage，不能 silent change。

## 官方來源狀態

- Taiwan Lottery 官方歷史下載頁已確認提供年期別、開獎日期、銷售、獎金與獎號相關欄位，並標示每月 5 日更新至前一月。
- 政府資料開放平台 dataset 72921 已確認提供政府開放資料授權與下載連結 metadata，但直接 CSV resource 在目前環境回傳 request rejected，因此只列為 candidate source。

## 後續工作

- 建立 XLSX parser 與欄位版本偵測。
- 實作 missing period / future date / yearly completeness data-quality checks；目前只在 `qualityReport.deferredChecks` 中明確標示 deferred。
- 建立管理後台 data import UI。
- 建立官方來源遠端下載 PoC，但必須先完成 source terms、rate limit、retry、checksum、rollback 與失敗通知 review。
