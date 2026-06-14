---
name: tjg-context-budget
description: Use when Taiwan Jackpot Genius tasks involve large logs, long command output, large JSON or CSV reports, RAG chunks, many file reads, long conversations, or token/cost pressure. Guides whether to summarize, split, compress, preserve, or retrieve original context.
---

# TJG Context Budget

Use this skill to control context size without losing project-critical facts.

## Trigger Areas

- Long `pytest`, `mypy`, `ruff`, `npm`, `tsc`, Docker, API, or CI output.
- Large JSON, OpenAPI, API response, CSV validation, import report, or ML backtest output.
- Large `rg` results, CodeGraph results, MCP tool responses, or connected-source snippets.
- Long-running Codex sessions where repeated context is accumulating.
- Any task considering Headroom, summarization, truncation, or token-cost optimization.

## Required Workflow

1. Identify the input type and why it is large.
2. Classify the content as:
   - source of truth,
   - agent-readable copy,
   - generated log,
   - benchmark artifact,
   - legal/security/privacy content.
3. Keep source-of-truth content intact.
4. Define protected fields before summarizing or compressing.
5. Prefer targeted reads, filtering, deterministic summaries, or chunking before external compression tooling.
6. If compression is considered, use `docs/agent/headroom-context-compression-layer.md`.
7. Record what was omitted, what was preserved, and how to retrieve originals.

## No-compression Zones

- Legal, privacy, responsible-gaming, terms, and compliance text.
- Security findings, auth, RBAC, permission, secrets, deployment, and destructive-operation notes.
- Raw official lottery data and persisted draw records.
- Member PII or user-bound recommendation history.
- Migration SQL, rollback plans, exact commands under approval.
- Final public metrics, benchmark conclusions, and model evaluation claims.

## Protected Fields

Preserve or keep retrievable:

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

## Completion Requirements

- State whether content was kept intact, summarized, chunked, or compression-gated.
- State residual risk when details were omitted.
- Do not claim token savings without benchmark evidence.
- Do not use compressed content as final authority for lottery data, legal copy, security review, or API contracts.
