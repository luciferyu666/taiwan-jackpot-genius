# ML 回測紀律

Status: first executable baseline

## 目標

建立 Taiwan Jackpot Genius 的最小可執行回測環境，確保推薦策略在進入產品前至少能用 walk-forward evaluation 與 uniform random baseline 進行比較。

## 目前支援

- Domain backtesting：`apps/api/src/tjg_api/domain/backtesting.py`
- 本機 CLI：`scripts/run-backtest.ps1`
- 策略：`balanced`
- 模型版本：`rules-v0.1.0`
- Baseline：`uniform-random`
- 方法：walk-forward validation

## 執行方式

使用 development fixture：

```powershell
.\scripts\run-backtest.ps1 -GameCode lotto649
```

使用官方 CSV dry-run 後的 accepted rows：

```powershell
.\scripts\run-backtest.ps1 `
  -GameCode lotto649 `
  -OfficialCsvPath C:\path\to\official.csv
```

輸出為 JSON，包含：

- `strategy`
- `modelVersion`
- `baselineStrategy`
- `evaluationDrawCount`
- `strategyAverageMainHits`
- `baselineAverageMainHits`
- 每期 target draw 的 `trainingDrawNos`
- 每期 strategy 與 baseline 的選號及命中數

## 必守規則

- 回測不可使用 target draw 或未來 draw 作為 training window。
- 每個策略都必須與 uniform random baseline 比較。
- 回測結果不得被寫成保證中獎、精準預測或投資報酬。
- 每次新增推薦策略都必須保留 `modelVersion`。
- 若策略使用外部模型、資料集或特徵工程，必須先更新資料來源、版本、訓練視窗與安全審查文件。

## 後續工作

- 建立 model version table。
- 建立 backtest run table 與 artifact storage。
- 加入多期、多遊戲、多 seed summary。
- 加入 hit distribution、prize-tier simulation 與信賴區間，但仍不得宣稱保證或投資報酬。
- 建立管理後台模型版本與回測結果頁面。
