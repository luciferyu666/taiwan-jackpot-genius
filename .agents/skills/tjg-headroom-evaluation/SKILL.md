---
name: tjg-headroom-evaluation
description: Use when evaluating, documenting, installing, configuring, or deciding whether to adopt Headroom for Taiwan Jackpot Genius context compression, proxy mode, SDK mode, MCP mode, cross-agent memory, or token-cost optimization.
---

# TJG Headroom Evaluation

Use this skill to govern Headroom PoC work. It does not authorize installation by itself.

## Trigger Areas

- Headroom source review, package review, or PoC planning.
- Headroom proxy, SDK, MCP, wrap, memory, or learn feature discussion.
- Any proposal to route Codex or LLM requests through Headroom.
- Any benchmark claiming Headroom token savings for Taiwan Jackpot Genius.

## Required Workflow

1. Read `docs/agent/headroom-context-compression-layer.md`.
2. Confirm source repository, package, license, version, docs, and issue status.
3. Keep Headroom as candidate tooling until PoC evidence is recorded.
4. Prefer isolated local PoC and pinned package versions.
5. Do not use remote install scripts such as `curl | bash` or PowerShell `irm | iex`.
6. Disable or explicitly review telemetry.
7. Define cache/store location, TTL, cleanup path, and git ignore rules.
8. Test Windows path-with-spaces behavior, proxy mode, MCP stdio, SDK mode, large JSON, timeout behavior, and retrieval.
9. Run `tjg-token-cost-benchmark` before any promotion decision.
10. Record adoption decision as keep, retry, hold, or reject.

## Mandatory Safety Gates

- No production data.
- No secrets, `.env`, tokens, keys, cookies, browser sessions, or member data.
- No raw official lottery source files as compression source of truth.
- No legal, privacy, security, or compliance text compression by default.
- No default production runtime integration.
- No automatic `AGENTS.md` or governance-file rewriting through `headroom learn`.

## Windows PoC Checks

- `F:\Codex Projects\...` path with spaces.
- PowerShell invocation.
- Large JSON / JSONL payload timeout.
- MCP `headroom_compress`, `headroom_retrieve`, and `headroom_stats`.
- Proxy mode with Codex-like traffic.
- Rollback and cache cleanup.

## Completion Requirements

- Document source, version, license, install scope, and rollback.
- Document benchmark results and failure cases.
- Document whether protected fields remained visible or retrievable.
- Keep tooling candidate unless all gates pass.
