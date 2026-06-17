# Agent Tool Adoption Priority

版本：v0.1
狀態：Active
最後更新：2026-06-17

## 1. 目的

本文件將 Notion「對 Taiwan Jackpot Genius 的導入優先級」轉成 repo 內的 Agent 工具導入優先級矩陣。

它的用途是：

- 決定 CodeGraph、Headroom、CLI-Anything、OpenHuman、managed memory store 等外部 Agent 工具的導入順序。
- 避免每個工具都被視為立即採用。
- 讓 `docs/tech-radar/`、`docs/skill-registry.md`、`docs/security-review-checklist.md` 與 WBS 使用同一套 adoption priority。
- 明確區分 methodology adopted、candidate tooling、sandbox trial、active tooling。

本文件不是安裝指令，也不是允許 Codex 自動下載、安裝或啟用外部工具。

## 2. Priority Model

| Priority | Meaning | Default Action |
| --- | --- | --- |
| A | 建議優先導入。對目前 monorepo / Codex workflow 有直接價值。 | 先完成治理與本地 POC，再考慮 active tooling。 |
| B | 建議小規模試用。對未來工作有價值，但不是 MVP / current foundation blocker。 | 僅在 sandbox、非敏感資料、明確任務下試用。 |
| Personal Assess | 可在個人環境評估，但不列為團隊標準工具。 | 不接正式資料、secrets、會員資料或 production context。 |
| Hold | 暫不導入。風險或關聯性不符合目前階段。 | 保留於 tech radar 或 security risk notes。 |

## 3. Decision Summary

| Tool | Priority | Current TJG Status | Adoption Time | Allowed Uses | Prohibited Uses | Owning Docs | WBS / Epic |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CodeGraph | A | Priority Trial workflow active; concrete tooling candidate | After Milestone 1 Project Foundation; current next step is gated POC | Monorepo repo intelligence, API/service/test impact analysis, route tracing, shared schema discovery | Unreviewed installer, unknown telemetry, unpinned MCP config, indexing secrets/member/production data, replacing source reads/tests | `docs/codegraph-codex-workflow.md`, `docs/tech-radar/2026-week115-agent-infra.md`, `docs/skill-registry.md` | WBS-00, WBS-04, WBS-06, WBS-14, WBS-16; EPIC-022 |
| Headroom | A | Priority PoC candidate; concrete tooling not installed | After governance docs and before any default context-compression workflow | Local context compression for large logs, tool outputs, JSON/API responses, data-quality reports, ML/backtest reports, token-cost benchmarks | Compressing legal/privacy/security text, raw lottery source data, secrets, member data, production runtime, unreviewed remote installers, uncontrolled cache/store, governance-file rewrites | `docs/agent/headroom-context-compression-layer.md`, `docs/engineering/token-cost-benchmark.md`, `docs/skill-registry.md` | WBS-00, WBS-08, WBS-14, WBS-16; EPIC-031, EPIC-032, EPIC-033 |
| Managed Dreaming / Memory Store | Hold | Concept adopted as repo-local Markdown memory; external service not installed | Only after repo-local memory proves insufficient and privacy/cost/retention review passes | Optional future memory-store consolidation, reviewed session-to-memory output, cross-session retrieval | Secrets, member data, raw official data, private client commercial data, automatic overwrite/delete, unreviewed retention, unbounded cross-project sharing | `docs/agent/memory-layer.md`, `.agents/memory/`, `docs/security-review-checklist.md`, `docs/skill-registry.md` | WBS-00.26, WBS-16; EPIC-034 |
| Loop Runner / Heartbeat Automation | Hold | Methodology adopted; concrete loop runner not installed or active | Only after manual loop PoCs prove safety, verification, cost, and disable path | Future CI triage, docs drift, staging data-quality checks | Unattended full-access runs, auto-merge, auto-deploy, production DB writes, member data access, external publishing/notifications | `docs/agent/loop-engineering-orchestration-layer.md`, `docs/agent/loop-registry.md`, `docs/agent/loop-safety-policy.md` | WBS-00.27, WBS-14, WBS-16; EPIC-035, EPIC-036, EPIC-037 |
| CLI-Anything | B | Candidate governance active; concrete tooling candidate | v1.0 後或 frontend/report workflows 穩定後 | Report generation, PDF export, chart screenshot/export, release-note formatting, reviewed agent-native internal tooling | Direct production data access, member/admin data, secrets, autonomous external publishing, unknown CLI-Hub installs, browser protection bypass | `docs/agent-operable-tool-layer.md`, `docs/tech-radar/2026-week115-agent-infra.md`, `docs/skill-registry.md` | WBS-14, WBS-16; EPIC-023 |
| OpenHuman | Personal Assess | Personal-only candidate; not a team standard | 個人環境可試，不列入 project dependency | Personal knowledge base, developer context assistant, technical article/document organization | Official data, secrets, member data, production context, team-required workflow, automatic repo or browser-session ingestion | `docs/tech-radar/2026-week115-agent-infra.md`, `docs/skill-registry.md` | WBS-16 only if future personal-assess note is needed |

## 4. Adoption Ladder

External Agent tools must move through this ladder before becoming active project tooling:

1. Methodology accepted：只接受概念或工作流方向，不安裝工具。
2. Candidate registry：登錄 `docs/skill-registry.md`，記錄 source、license、script risk、review note。
3. Security review：依 `docs/security-review-checklist.md` 檢查 source、version、telemetry、scripts、scope、secrets、rollback。
4. Sandbox trial：使用非敏感本地任務，禁止 production、member、admin、secrets 與外部發布。
5. Measured project evidence：用 Taiwan Jackpot Genius 任務記錄效益、風險、失敗模式與維護成本。
6. Active tooling：只有在 gate 通過且有明確 owner / uninstall / refresh path 後，才可升級。

## 5. Current Implementation Decisions

### 5.1 CodeGraph

Decision:

- A 級，建議優先試行。
- `CodeGraph-style repository intelligence` 已納入 Codex workflow。
- 具體 CodeGraph tooling 仍是 candidate，不是 active dependency。

Next gated task:

- Pin version or commit。
- Confirm license and package identity。
- Disable or explicitly approve telemetry。
- Review generated MCP config before enabling。
- Run a representative POC on API route / service / test impact analysis。
- Record whether it improves search count, file reads, elapsed time, or missed-file rate.

### 5.2 CLI-Anything

Decision:

- B 級，小規模 sandbox trial。
- 適合作為未來 Agent 可操作工具層，不適合作為 MVP blocker。
- 具體 CLI-Anything / CLI-Hub package / generated harness 仍是 candidate。

Next gated task:

- Defer until v1.0+ or until frontend/report workflows are stable enough to justify a sandbox.
- Preferred first trial：LibreOffice PDF/report export with a non-sensitive local source.
- Record installer, generated files, output artifacts, cleanup path, and residual risk.

### 5.3 Headroom

Decision:

- A 級 priority PoC candidate。
- 適合作為 Context Compression & Cost Optimization Layer。
- 具體 Headroom proxy / SDK / MCP / wrap / memory tooling 仍是 candidate，不是 active dependency。

Next gated task:

- Pin exact `headroom-ai` version or commit before PoC.
- Use isolated local environment, not project `.venv`.
- Disable or explicitly approve telemetry.
- Define cache/store location, TTL, cleanup, and git ignore rules.
- Test Windows path-with-spaces, proxy mode, MCP stdio, SDK mode, large JSON timeout behavior, and reversible retrieve.
- Benchmark with `tjg-token-cost-benchmark` on at least representative logs, JSON, CSV validation reports, and ML/backtest reports.
- Keep legal, privacy, security, raw lottery data, and member data out of compression.

### 5.4 OpenHuman

Decision:

- Personal Assess only。
- 可作為個人知識庫或 context assistant 方向觀察。
- 不列為 Taiwan Jackpot Genius team standard、project dependency 或 required workflow。

Default boundaries:

- 不接正式資料。
- 不接 secrets。
- 不接會員資料。
- 不接 production context。
- 不讀 authenticated browser sessions unless a future explicit review approves a narrow case.

### 5.5 Managed Dreaming / Memory Store

Decision:

- Hold for external tooling; methodology adopted through repo-local Memory Layer.
- Current implementation is Markdown Project / Task Memory under `.agents/memory`.
- No external managed memory API, memory store, or automatic Dreaming job is active.

Next gated task:

- Prove repo-local memory is insufficient before evaluating managed memory.
- Review provider, API, retention, region, encryption, access control, export/delete path, cost, and rollback.
- Use sanitized session summaries only; never include secrets, member data, raw official draw data, production data, or private client commercial terms.
- Require reviewable output before promotion to Project or Global Memory.

### 5.6 Loop Runner / Heartbeat Automation

Decision:

- Hold for concrete automation tooling; methodology adopted through Loop Engineering governance.
- Current implementation is documentation, registry, safety policy, and one text-only Project Skill.
- No unattended loop runner, recurring automation, auto-fix loop, auto-merge, or auto-deploy is active.

Next gated task:

- Complete manual PoC design for CI failure triage, data import quality, docs drift, or agent tool governance.
- Record run report, stop reason, verification, token/runtime, human approvals, and disable path.
- Promote only a narrow loop from `proposed` to `approved-for-poc` after safety review and human approval.

## 6. Security / Privacy Boundaries

All priority levels inherit these boundaries:

- No production data。
- No member data。
- No admin workflow control。
- No secrets, tokens, `.env`, private keys, browser cookies, or authenticated sessions。
- No autonomous install of third-party tools, skills, packages, MCP servers, generated harnesses, or scripts。
- No external publishing, upload, or SaaS-side mutation without explicit authorization, connector setup, artifact review, and rollback plan。
- No use of tools to bypass CAPTCHA、Cloudflare、login restrictions、platform rate limits、source terms、robots、or permission prompts。

## 7. Maintenance Rules

- Update this file whenever a tool moves between Priority, Status, Adoption Time, or Allowed Uses.
- Keep `docs/skill-registry.md` synchronized with the active/candidate status.
- Keep `docs/tech-radar/2026-week115-agent-infra.md` and `docs/tech-radar/2026-loop-engineering-agent-methodology.md` synchronized with radar ring and priority overlay.
- If a trial runs, record evidence in the owning workflow doc before promoting any tooling.
- If a tool adds executable scripts, generated harnesses, MCP servers, browser automation, desktop control, or repo indexing, rerun the security review before use.

## 8. Source

- Notion source：對 Taiwan Jackpot Genius 的導入優先級，`https://app.notion.com/p/Taiwan-Jackpot-Genius-37ebaa9ca5ec80a2b6ddfac6c1887309`
- Notion source：GitHub 上的 Project Headroom，`https://app.notion.com/p/GitHub-Project-Headroom-37ebaa9ca5ec802dbd80ff3d9e99ac31`
- Reference：Anthropic Dreams documentation，`https://platform.claude.com/docs/en/managed-agents/dreams`
- Notion source：Loop Engineering formal adoption conclusion，`https://app.notion.com/p/382baa9ca5ec8013a108c23882f0fc49`
- Notion source：Loop Engineering Agent methodology，`https://app.notion.com/p/382baa9ca5ec808f9befceb5659c6f09`
- Related doc：`docs/codegraph-codex-workflow.md`
- Related doc：`docs/agent-operable-tool-layer.md`
- Related doc：`docs/agent/headroom-context-compression-layer.md`
- Related doc：`docs/tech-radar/2026-week115-agent-infra.md`
- Related doc：`docs/tech-radar/2026-loop-engineering-agent-methodology.md`
- Fetched through Notion connector on 2026-06-14 and 2026-06-17 Asia/Taipei.
