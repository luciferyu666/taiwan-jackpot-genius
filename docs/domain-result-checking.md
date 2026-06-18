# 對獎網域服務

Status: Goal-002 domain service with local/test persistence, orchestration, owner-scoped POST API, and owner-scoped read API slices

## 目標

建立 Taiwan Jackpot Genius 的 deterministic result-checking domain service，用於比對使用者選號或推薦號碼與已匯入開獎資料，計算：

- 主號命中數。
- 特別號或第二區命中數。
- 中獎等級。
- 固定獎金欄位。
- 非保證與官方公告優先聲明。

Goal-002 rule specification:

```text
docs/domain/result-checking-rules.md
```

## 目前支援範圍

程式位置：

```text
apps/api/src/tjg_api/domain/result_checking.py
```

主要介面：

- `ResultCheckingService.check(...)`
- `check_selection_against_draw(...)`
- `ResultCheck.validation_warnings`

測試位置：

```text
apps/api/tests/test_result_checking.py
```

支援遊戲：

- 大樂透：`lotto649`
- 威力彩：`super-lotto638`
- 今彩 539：`daily-cash`

最新 Goal-002 測試補強：

- 大樂透 0 命中無獎。
- 大樂透號碼順序不影響命中數、匹配號碼與獎等。
- 今彩 539 的 0/1 命中無獎。
- 推薦或選號超出遊戲範圍時拒絕。
- cross-game checking 與重複號碼仍需拒絕。
- Unsupported game code、duplicate draw numbers、invalid special number、invalid second-area number 均需拒絕。

Goal-002 Slice 2 schema assessment:

```text
docs/domain/recommendation-results-schema-assessment.md
```

Goal-002 Slice 3 local/test persistence:

```text
apps/api/src/tjg_api/persistence/recommendation_results.py
apps/api/tests/test_recommendation_results_persistence.py
apps/api/alembic/versions/20260618_0004_recommendation_results.py
```

狀態：Alembic migration added for local/test persistence only；未開放 public API，未連接會員 UI，未啟用通知、自動化或 production DB writes。

Goal-002 Slice 4 local/test orchestration:

```text
apps/api/src/tjg_api/services/recommendation_result_checking.py
apps/api/tests/test_recommendation_result_checking_service.py
```

狀態：local check-and-persist orchestration only；不新增 API endpoint、不加入 owner-scoped auth/RBAC、不連接會員 UI、不啟用 batch checking、notifications、自動化或 production DB writes。

Goal-002 Slice 5 API contract and owner-boundary planning:

```text
docs/api/recommendation-result-checking-api-contract.md
docs/security/recommendation-result-owner-boundary-test-plan.md
docs/security/auth-rbac-readiness-for-result-checking.md
```

狀態：draft contract and test plan only；不新增 API endpoint、不變更 Auth/RBAC、不新增 migration、不連接會員 UI、不啟用 batch checking、notifications、自動化或 production DB writes。

Goal-002 Slice 6 local/test owner-boundary API:

```text
apps/api/tests/test_recommendation_result_checking_api.py
POST /api/recommendations/{recommendation_id}/check
```

狀態：local/test owner-scoped POST endpoint 已實作並有 API owner-boundary tests；`GET /api/recommendations/{recommendation_id}/result`、member UI、batch checking、notifications、production auth/RBAC hardening、frontend code、production release 與 production DB writes 仍未啟用。

Goal-002 Slice 7 local/test read-result API:

```text
apps/api/tests/test_recommendation_result_checking_api.py
GET /api/recommendations/{recommendation_id}/result
```

狀態：local/test owner-scoped read endpoint 已實作並有 API owner-boundary tests；GET 只讀 persisted result，不重新對獎、不建立 result、不修改既有 result、不發通知、不呼叫 external tools；member UI、batch checking、notifications、production auth/RBAC hardening、frontend code、production release 與 production DB writes 仍未啟用。

## 大樂透獎等

| Code | 獎等 | 條件 | 固定獎金 |
| --- | --- | --- | --- |
| `lotto649-1` | 頭獎 | 主號 6 個 | 依官方當期分配 |
| `lotto649-2` | 貳獎 | 主號 5 個 + 特別號 | 依官方當期分配 |
| `lotto649-3` | 參獎 | 主號 5 個 | 依官方當期分配 |
| `lotto649-4` | 肆獎 | 主號 4 個 + 特別號 | 依官方當期分配 |
| `lotto649-5` | 伍獎 | 主號 4 個 | 2,000 |
| `lotto649-6` | 陸獎 | 主號 3 個 + 特別號 | 1,000 |
| `lotto649-7` | 柒獎 | 主號 2 個 + 特別號 | 400 |
| `lotto649-general` | 普獎 | 主號 3 個 | 400 |

大樂透的特別號不是玩家獨立選號；對獎時以玩家 6 個選號是否包含當期特別號計算 `special_hit_count`。

## 威力彩獎等

| Code | 獎等 | 條件 | 固定獎金 |
| --- | --- | --- | --- |
| `super-lotto638-1` | 頭獎 | 第一區 6 個 + 第二區 1 個 | 依官方當期分配 |
| `super-lotto638-2` | 貳獎 | 第一區 6 個 | 依官方當期分配 |
| `super-lotto638-3` | 參獎 | 第一區 5 個 + 第二區 1 個 | 150,000 |
| `super-lotto638-4` | 肆獎 | 第一區 5 個 | 20,000 |
| `super-lotto638-5` | 伍獎 | 第一區 4 個 + 第二區 1 個 | 4,000 |
| `super-lotto638-6` | 陸獎 | 第一區 4 個 | 800 |
| `super-lotto638-7` | 柒獎 | 第一區 3 個 + 第二區 1 個 | 400 |
| `super-lotto638-8` | 捌獎 | 第一區 2 個 + 第二區 1 個 | 200 |
| `super-lotto638-9` | 玖獎 | 第一區 3 個 | 100 |
| `super-lotto638-general` | 普獎 | 第一區 1 個 + 第二區 1 個 | 100 |

## 今彩 539 獎等

| Code | 獎等 | 條件 | 固定獎金 |
| --- | --- | --- | --- |
| `daily-cash-1` | 頭獎 | 主號 5 個 | 8,000,000 |
| `daily-cash-2` | 貳獎 | 主號 4 個 | 20,000 |
| `daily-cash-3` | 參獎 | 主號 3 個 | 300 |
| `daily-cash-4` | 肆獎 | 主號 2 個 | 50 |

## 邊界

- 已有 local/test `POST /api/recommendations/{recommendation_id}/check` endpoint。
- 已有 local/test `GET /api/recommendations/{recommendation_id}/result` endpoint。
- 已有 local/test `recommendation_results` repository 與 check-and-persist orchestration；尚未開放 production release 或 production write 流程。
- 目前沒有批次掃描會員推薦紀錄。
- 目前沒有通知系統。
- 目前不處理大樂透加碼獎、樂合彩、實際獎金分配、稅務、兌獎期限或兌獎地點。
- 實際中獎與兌獎仍以官方公告為準。

## 來源

- Taiwan Lottery / CTBC 獎號與獎金分配頁：`https://lotto.ctbcbank.com/result_all.htm`
- Taiwan Lottery 遊戲介紹頁：`https://www.taiwanlottery.com/lotto/info/`
- Notion Goal-002 confirmation：`https://app.notion.com/p/383baa9ca5ec80788b78c18743db0888`
