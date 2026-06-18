# 官方開獎資料格式 v1

Status: active local import format
Format version: `taiwan-lottery-official-draws-v1`

## Scope

本格式定義 Taiwan Jackpot Genius 目前可接受的官方開獎來源資料標準化邊界。它用於管理者手動下載官方來源檔案後，在本機 dry-run 清洗、驗證與產生 rejected-row report。

本格式不代表已啟用遠端自動下載、排程同步、production database write、官方授權關係或兌獎流程。

## Sources

| Source ID | Status | Notes |
| --- | --- | --- |
| `taiwanlottery-result-download` | manual download approved for local dry-run | Official history result download page, remote automation not enabled |
| `data-gov-tw-dataset-72921` | candidate source | Metadata source only until download reliability and terms review are completed |

## File Rules

| Field | Value |
| --- | --- |
| Encoding | `utf-8-sig` |
| Delimiter | comma |
| CSV parser option | skip spaces immediately after delimiters |
| Raw data policy | large raw official files are not committed |
| Import mode | dry-run first, persist only after operator review |

## Canonical Columns

| Canonical field | Required | Aliases | Notes |
| --- | --- | --- | --- |
| `game_name` | yes | `遊戲名稱`, `彩券名稱`, `遊戲`, `game`, `gameName` | Mapped to `lotto649`, `super-lotto638`, or `daily-cash` |
| `draw_no` | yes | `期別`, `第期別`, `期號`, `第期號`, `期數`, `drawNo`, `draw_no` | Removes `第` and `期` wrappers |
| `draw_date` | yes | `開獎日期`, `日期`, `drawDate`, `draw_date` | ROC dates are converted to Gregorian dates |
| `main_number_1` to `main_number_5` | yes | `獎號N`, `號碼N`, `中獎號碼N`, `主號N`, `第一區N`, `numberN`, `mainNumberN`, `main_number_N` | Required for all MVP games |
| `main_number_6` | conditional | same pattern as above | Required for 大樂透 and 威力彩 |
| `special_number` | conditional | `特別號`, `特別號碼`, `special`, `specialNumber`, `special_number` | Required for 大樂透 |
| `second_area_number` | conditional | `第二區`, `第二區號碼`, `第二區獎號`, `secondArea`, `second_area` | Required for 威力彩 |

## Accepted But Ignored Metadata

These columns may appear in official exports. The draw-history importer accepts them but does not persist or analyze them in the current WBS slice:

- `銷售總額`
- `銷售金額`
- `銷售注數`
- `總獎金`
- `獎金總額`
- `salesAmount`
- `salesCount`
- `totalPrize`

## Cleaning Rules

1. Strip UTF-8 BOM, leading/trailing whitespace, and repeated inner whitespace.
2. Normalize Unicode with NFKC so full-width digits and punctuation become ASCII.
3. Normalize headers by removing whitespace and lowercasing ASCII field names.
4. Normalize draw numbers by removing `第` and `期`.
5. Support ROC date formats such as `113/01/09`, `113年1月9日`, `民國113年1月9日`, and ISO dates such as `2024-01-09`.
6. Strip thousands separators from numeric cells before integer parsing.
7. Validate every accepted row through game-specific lottery rules.
8. Reject duplicate `gameCode + drawNo` within the same import report.
9. Report rejected rows with row number, parsed game code when available, parsed draw number when available, and reason.

## Game Mapping

| Input aliases | Game code |
| --- | --- |
| `大樂透`, `大樂透649`, `lotto6/49`, `lotto649` | `lotto649` |
| `威力彩`, `威力彩638`, `superlotto6/38`, `superlotto638`, `super-lotto638` | `super-lotto638` |
| `今彩539`, `今彩5/39`, `dailycash`, `daily-cash` | `daily-cash` |

## Validation Boundaries

Current validation covers:

- missing required columns or cells
- unsupported game name
- unsupported date format
- non-integer number values
- wrong main-number count
- number outside game-specific range
- duplicate main numbers
- invalid special number or second-area number
- duplicate game/draw number in one import batch
- source checksum capture in the import report
- import job persistence for local dry-run or persist mode when a database URL is provided
- row-level accepted/rejected audit rows without storing raw source row payloads

Deferred validation:

- missing period continuity report
- future-date policy
- yearly completeness report
- remote download failure handling
