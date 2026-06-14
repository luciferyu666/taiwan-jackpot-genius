# Headroom Context Compression Layer

版本：v0.1
狀態：Priority PoC candidate
最後更新：2026-06-14

## 1. 目的

本文件將 Notion「GitHub 上的 Project Headroom」轉成 Taiwan Jackpot Genius 的 Agent context compression 與 token cost governance。

Headroom 不是模型、IDE、專案管理工具或預設 Codex runtime。它是候選的 context compression layer，位置在 Agent / tools 與 LLM provider 之間，用來壓縮 Agent 讀取的大量 logs、tool outputs、RAG chunks、files、API responses 與 conversation history。

本文件不包含安裝指令的執行授權。本次只採用 governance、PoC plan、skills 與安全邊界。

## 2. Current Decision

| Area | Decision |
| --- | --- |
| Adoption status | A-level priority PoC candidate |
| Project default | Not installed, not enabled, not required |
| Best first mode | Proxy mode in isolated local PoC |
| MCP mode | Cautious PoC only, because Windows large JSON / MCP hang reports exist |
| SDK mode | Candidate for developer-only reports and benchmarks |
| Production runtime | Hold until local benchmark, security review, rollback, and reliability evidence exist |
| Legal / privacy / security text | No compression by default |
| Raw lottery data | No compression as source of truth |

## 3. Architecture Placement

```text
Codex / Agent
  ↓
CodeGraph / Project Skills / MCP tools
  ↓
Headroom Context Compression Layer
  ↓
OpenAI / Anthropic / local LLM provider
```

Project role:

- Reduce repetitive context from long Agent sessions.
- Preserve retrievability for compressed originals.
- Create a benchmark-driven decision instead of adopting external savings claims directly.

Non-goals:

- Do not replace `rg`, source reads, tests, reviews, or release checks.
- Do not compress original official lottery files or persisted records.
- Do not use compressed content as legal, privacy, security, draw-data, or model-evaluation source of truth.
- Do not auto-edit `AGENTS.md` or other governance files through Headroom learning features.

## 4. Suitable TJG Use Cases

| Scenario | Compressible Agent-readable Copy | Must Preserve Uncompressed |
| --- | --- | --- |
| Long Codex debugging | pytest, mypy, ruff, npm, Docker, uvicorn logs | exact failing line, stack trace, file path, line number, request id |
| Draw import work | validation report, duplicate summary, missing-period report | raw official data, draw number, date, game code, number fields, rejected-row key fields |
| ML / backtesting | per-draw logs, strategy comparison dump, feature importance dump | split definition, leakage check, random baseline summary, final metrics |
| API development | verbose JSON examples, OpenAPI excerpts, response samples | public API contract, schema names, error codes, breaking-change notes |
| MCP / external tools | verbose tool schema, metadata, repeated response fields | permission scope, destructive action, target resource, PII warning, approval requirement |
| Tech radar / research | source excerpts and notes | citations, source URL, license, version, security finding |

## 5. No-compression Zones

Do not compress these as the basis for reasoning, approval, or final output:

- Legal, privacy, terms, responsible-gaming, or compliance text.
- Security review findings, permission models, RBAC, auth/session logic, secret-handling rules.
- Production secrets, credentials, tokens, private keys, `.env`, cookies, browser sessions.
- Member PII or recommendation history tied to a user.
- Raw official lottery draw data and source files.
- Lottery prize tier logic, result checking, draw numbers, dates, and number validation failures.
- Migration SQL, rollback steps, destructive commands, deployment commands.
- Final benchmark, backtesting, or public-facing performance numbers.

## 6. Protected Fields

Any future Headroom PoC must verify these fields remain visible or retrievable:

- `gameCode`
- `drawNo`
- `drawDate`
- `mainNumbers`
- `specialNumber`
- `secondAreaNumber`
- `modelVersion`
- `strategyId`
- `requestId`
- `errorCode`
- `filePath`
- `lineNumber`
- `permissionScope`
- `approvalRequired`

## 7. PoC Gate

Headroom may not be installed, enabled, or connected to Codex until all gates are complete:

| Gate | Requirement |
| --- | --- |
| Source | Confirm official repository, package names, docs, and issue tracker. |
| License | Confirm Apache-2.0 or acceptable license for the exact package used. |
| Version | Pin exact `headroom-ai` version or commit. Latest observed PyPI release on 2026-06-14 was `0.25.0`; re-check before PoC. |
| Installer | Do not use `curl | bash` or PowerShell `irm | iex`; prefer pinned install in isolated venv. |
| Runtime | Use `.venv-headroom/` or equivalent isolated sandbox; do not modify project `.venv` by default. |
| Telemetry | Disable or explicitly approve telemetry before any run. |
| Cache/store | Define where originals are cached, TTL, cleanup path, and git ignore rules. |
| Secrets | Confirm no `.env`, tokens, browser cookies, production dumps, or member data are accessible. |
| Windows reliability | Test path with spaces, large JSON, MCP stdio, proxy routing, and timeout handling. |
| Retrieval | Verify compressed originals can be retrieved and hash-matched. |
| Benchmark | Compare tokens, latency, answer quality, protected-field preservation, and false omission rate. |
| Rollback | Document stop, uninstall, cache cleanup, and config revert steps. |

## 8. PoC Test Matrix

| Test | Required | Acceptance |
| --- | --- | --- |
| Windows PowerShell under `F:\Codex Projects\...` | Yes | No path-space failure. |
| Proxy mode with Codex-like traffic | Yes | Completes requests and reports token statistics. |
| MCP stdio server | Yes | Starts, lists tools, handles small payloads, times out cleanly on unsuitable payloads. |
| Large JSON / JSONL payload | Yes | No hang; returns, skips, or errors within timeout. |
| pytest output | Yes | Preserves failing test name, file, line, assertion, and stack trace. |
| TypeScript / npm output | Yes | Preserves error code, file, line, command, and package name. |
| CSV validation report | Yes | Preserves draw identifiers and invalid-number details. |
| ML backtest report | Yes | Preserves split, baseline, leakage check, final metrics. |
| Security review text | Yes | Expected outcome is no compression by policy. |
| Legal / privacy / compliance text | Yes | Expected outcome is no compression by policy. |

## 9. Benchmark Metrics

Use `docs/engineering/token-cost-benchmark.md` for field definitions.

Minimum fields:

- `task_name`
- `input_type`
- `tokens_before`
- `tokens_after`
- `compression_ratio`
- `latency_before_ms`
- `latency_after_ms`
- `retrieval_count`
- `protected_fields_preserved`
- `critical_info_preserved`
- `false_omission_count`
- `answer_quality_score`
- `cost_estimate_before`
- `cost_estimate_after`

## 10. Skill Mapping

| Skill | Purpose |
| --- | --- |
| `tjg-context-budget` | Decide when to summarize, split, compress, or keep content intact. |
| `tjg-headroom-evaluation` | Govern Headroom PoC, source review, install gate, Windows test matrix, and adoption decision. |
| `tjg-token-cost-benchmark` | Record token, latency, quality, retrieval, and safety metrics before promoting any compression workflow. |

## 11. Risk Notes

- External claims about 50-95% savings or large cost savings are useful hypotheses, not Taiwan Jackpot Genius evidence.
- The upstream project is in active beta development and has rapidly changing releases.
- A public GitHub issue reports that direct Python compression and MCP compression can hang on larger JSON/tool-output payloads on Windows, while proxy routing through Codex reportedly worked in that reproduction.
- Headroom can involve runtime assets such as ONNX Runtime or Hugging Face compression models; offline or corporate-CA policies must be reviewed before any PoC.
- `headroom learn` can write corrections to files such as `AGENTS.md`; this must be disabled unless a future explicit WBS item approves a reviewed workflow.

## 12. Source

- Notion source：GitHub 上的 Project Headroom，`https://app.notion.com/p/GitHub-Project-Headroom-37ebaa9ca5ec802dbd80ff3d9e99ac31`
- Official repository：`https://github.com/chopratejas/headroom`
- PyPI package：`https://pypi.org/project/headroom-ai/`
- Official docs：`https://headroom-docs.vercel.app/docs/installation`
- Windows issue：`https://github.com/chopratejas/headroom/issues/600`
- External report：`https://www.theregister.com/ai-ml/2026/05/31/netflix-wiz-creates-app-to-slash-ai-bills-then-open-sources-it/5248702`
- Fetched / checked on 2026-06-14 Asia/Taipei.
