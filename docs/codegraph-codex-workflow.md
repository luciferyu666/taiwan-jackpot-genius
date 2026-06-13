# CodeGraph Codex Workflow

版本：v0.1
狀態：Priority Trial
最後更新：2026-06-13

## 1. 目的

本文件將 Notion「CodeGraph：高度建議納入 Codex 開發工作流」落地為 Taiwan Jackpot Genius 的 Codex workflow 補強規則。

結論：

- Adopt：CodeGraph-style repository intelligence 工作流。
- A 級 Priority Trial：具體 CodeGraph 工具導入。
- Hold：未審查的 remote installer、未關閉或未審核 telemetry、未鎖版本的自動 MCP 配置。

CodeGraph 的價值不是取代 `rg`、測試或工程 review，而是讓 Codex 在大型 monorepo 中先透過本地 code knowledge graph 理解 API route、service dependency、frontend component、ML pipeline 與 test impact，再決定要讀哪些檔案。

導入優先級以 `docs/agent-tool-adoption-priority.md` 為準：CodeGraph 是 A 級 priority trial，建議在 Milestone 1 Project Foundation 後優先執行本地 POC；在 version、telemetry、MCP、安全審查與 evaluation 完成前，不得升級為 active tooling。

## 2. Scope

適用範圍：

- `apps/api` FastAPI routes、domain services、fixtures、tests。
- `apps/web` routes、components、hooks、API client，前端 scaffold 後適用。
- `packages/shared` TypeScript schemas、shared game config。
- `ml` feature engineering、strategy、backtesting pipeline，ML runtime 建立後適用。
- `docs` workflow / WBS / contract impact analysis，僅作導航輔助。

不適用範圍：

- 不用 CodeGraph 取代 lint、type check、unit tests、migration dry-run、security scan。
- 不把 CodeGraph 回答視為事實來源；涉及行為變更仍需讀原始碼與測試。
- 不允許 CodeGraph 或 MCP server 存取 secrets、`.env`、production dumps、會員資料或未授權 source documents。
- 不將官方 benchmark 當成 Taiwan Jackpot Genius 的實測結果。

## 3. Source Review

| Source | Finding | TJG Decision |
| --- | --- | --- |
| Notion CodeGraph recommendation | 建議優先導入，適合 monorepo、API route、service dependency、database repository、frontend component、ML pipeline、test coverage。 | 接受為 priority trial。 |
| Official GitHub README | 宣稱支援 Codex 等 agent，提供本地 code knowledge graph、route detection、impact analysis、20+ languages、17 類 web framework routes，benchmark 約 16% cheaper、47% fewer tokens、22% faster、58% fewer tool calls。 | 只作導入假設，需本專案 POC 驗證。 |
| Official telemetry doc | 有匿名 telemetry，可用 `codegraph telemetry off`、`CODEGRAPH_TELEMETRY=0` 或 `DO_NOT_TRACK=1` 關閉。 | TJG trial 預設需關閉 telemetry 或完成明確審核。 |
| Repository license | GitHub repository 顯示 MIT license。 | 可進入 trial，但仍需版本鎖定與 executable review。 |

## 4. Workflow Placement

### 4.1 Codex Default Sequence 補強

當 CodeGraph 已完成安全審查、安裝與本地初始化後，Codex 的探索順序改為：

1. 讀 `AGENTS.md`、確認 task packet 與 required skills。
2. 檢查 `git status --short --branch`。
3. 對需要跨檔理解的任務，先使用 CodeGraph 查：
   - affected modules。
   - route / handler / service links。
   - caller / callee / impact radius。
   - likely tests。
4. 用 `rg` 與原始檔讀取驗證 CodeGraph 結果。
5. 進入 TDD / implementation / docs sync / release check。

### 4.2 When to Use

Use CodeGraph for:

- API route impact analysis。
- service dependency tracing。
- large-file symbol lookup。
- frontend component relationship mapping。
- shared schema usage discovery。
- ML pipeline dependency discovery。
- test selection hints。
- refactor planning。

Do not use CodeGraph as the only source for:

- security decisions。
- privacy boundaries。
- lottery rules correctness。
- migration safety。
- compliance copy。
- final verification。

## 5. Installation Gate

CodeGraph may not be installed or connected to Codex until all checks below are complete:

| Gate | Requirement |
| --- | --- |
| Source | Confirm official repository URL and package identity. |
| License | Confirm license is acceptable for development tooling. |
| Version | Pin exact CLI/package version or commit before project use. |
| Installer | Do not use `curl | sh` or PowerShell `irm | iex` as default project guidance. Prefer reviewed, pinned install method. |
| Telemetry | Disable telemetry by default or document an explicit approval. |
| Secrets | Verify `.env`, credentials, local DB dumps, and private data are ignored or inaccessible. |
| Git hygiene | `.codegraph/` must be ignored and never committed. |
| Scope | Use local workspace only; no production data or member data. |
| MCP | Review generated MCP config before enabling it globally. |
| Evaluation | Run a representative TJG task with and without CodeGraph and record observed impact. |
| Rollback | Confirm uninstall / uninit path before trial. |

## 6. Trial Evaluation Plan

Representative tasks:

| Task | Baseline Measurement | CodeGraph Measurement |
| --- | --- | --- |
| Find FastAPI route -> domain -> test path for `POST /api/recommendations`. | Number of file reads / searches, elapsed time, missed files. | Same metrics after graph query. |
| Trace draw history fixture -> importer -> API response -> shared TypeScript schema. | Search count and correctness. | Same metrics after graph query. |
| Identify impacted tests for stats or recommendation refactor. | Selected test list and misses. | Selected test list and misses. |
| After `apps/web` exists, trace route -> component -> API client -> shared schema. | Search count and correctness. | Same metrics after graph query. |

Acceptance criteria:

- Reduces exploratory reads or searches on at least two representative tasks.
- Does not hide required source reads before edits.
- Does not produce stale graph results without warning.
- Telemetry state is explicitly known.
- `.codegraph/` remains untracked.
- No secrets, member data, or production data are indexed.

## 7. Operating Rules

- Use CodeGraph as a navigation accelerator, not an authority.
- Verify graph output against source before editing.
- Keep `rg` as the fallback and truth-discovery tool.
- Continue to use tests and `.\scripts\codex-check.ps1 -SkipInstall` for completion.
- If graph output conflicts with source files, source files win and the graph must be refreshed or disabled.
- If telemetry state is unknown, stop using CodeGraph until it is confirmed.
- If a task is small and localized, do not add graph overhead.

## 8. WBS / Epic Mapping

- Epic: `EPIC-022 Codebase Intelligence with CodeGraph`
- Master WBS:
  - WBS-00：Agent Foundation extension。
  - WBS-08：Agent supply-chain security review。
  - WBS-14：test impact and QA acceleration。
  - WBS-16：development workflow and tooling documentation。

## 9. Source

- Notion source：CodeGraph：高度建議納入 Codex 開發工作流，`https://app.notion.com/p/37dbaa9ca5ec802da4d4fa8bfaa30eca`
- Official repository：`https://github.com/colbymchenry/codegraph`
- Official telemetry doc：`https://github.com/colbymchenry/codegraph/blob/main/TELEMETRY.md`
- Fetched / checked on 2026-06-13 Asia/Taipei.
