# Token Cost Benchmark

版本：v0.1
狀態：Draft
最後更新：2026-06-14

## 1. 目的

本文件定義 Taiwan Jackpot Genius 評估 Headroom 或其他 context compression / cost optimization workflow 時的 benchmark schema。

原則：

- 不直接採信外部 token savings 宣稱。
- 只用本專案任務建立採用依據。
- 同時衡量成本、延遲、可逆 retrieve、資訊保留與錯誤遺漏。
- 壓縮失真或關鍵欄位遺漏比節省 token 更嚴重。

## 2. Required Record Fields

| Field | Meaning |
| --- | --- |
| `task_name` | Representative TJG task name. |
| `task_date` | Date of benchmark run. |
| `tool_or_agent` | Codex, MCP tool, SDK script, proxy, or manual baseline. |
| `input_type` | pytest log, JSON, CSV report, OpenAPI, backtest, docs, etc. |
| `input_source` | Repo path or generated local artifact, excluding secrets. |
| `tokens_before` | Estimated or measured tokens before compression. |
| `tokens_after` | Estimated or measured tokens after compression. |
| `compression_ratio` | `1 - tokens_after / tokens_before`. |
| `latency_before_ms` | Baseline latency. |
| `latency_after_ms` | Compression workflow latency. |
| `retrieval_count` | Number of original-content retrieve calls. |
| `protected_fields_preserved` | Yes/no plus notes. |
| `critical_info_preserved` | Yes/no plus notes. |
| `false_omission_count` | Count of important items removed or hidden. |
| `answer_quality_score` | 1-5 reviewer score. |
| `cost_estimate_before` | Optional provider-specific estimate. |
| `cost_estimate_after` | Optional provider-specific estimate. |
| `adoption_decision` | Keep, retry, hold, or reject. |

## 3. Representative TJG Tasks

| Task | Input Type | Safety Note |
| --- | --- | --- |
| API test failure triage | pytest logs | Preserve failing file, line, assertion, and stack. |
| Draw import validation report | CSV validation output | Preserve drawNo, date, gameCode, invalid numbers. |
| Recommendation strategy report | ML/backtest logs | Preserve split, random baseline, leakage check, final metrics. |
| OpenAPI/schema review | JSON/OpenAPI snippets | Preserve endpoint, field names, response shape, error codes. |
| Code search impact review | `rg` / CodeGraph output | Preserve file paths, symbols, test hints. |
| Security review | Security notes | Expected decision is no compression. |
| Compliance copy review | Legal/privacy/responsible-gaming text | Expected decision is no compression. |

## 4. Promotion Criteria

Headroom or any context compression workflow may move beyond PoC only when:

- At least 10 representative TJG tasks are benchmarked.
- No legal, privacy, security, raw lottery data, or member-data content is compressed by default.
- Protected fields are preserved or retrievable in every applicable task.
- No high-severity false omission remains unresolved.
- Windows large JSON / MCP behavior is known and documented.
- Rollback and cache cleanup are documented.
- Security review approves source, version, runtime scope, cache/store, and telemetry settings.

## 5. Source

- Related governance：`docs/agent/headroom-context-compression-layer.md`
- Related skills：`tjg-context-budget`, `tjg-headroom-evaluation`, `tjg-token-cost-benchmark`
