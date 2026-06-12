# Taiwan Jackpot Genius WBS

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

### WBS-00.02 建立 FastAPI 遊戲規則 Vertical Slice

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
