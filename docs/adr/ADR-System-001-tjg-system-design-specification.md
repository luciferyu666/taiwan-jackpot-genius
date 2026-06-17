# ADR-System-001: Adopt Taiwan Jackpot Genius System Design Specification

Status: Proposed
Date: 2026-06-17

## Context

Taiwan Jackpot Genius needs a single system design baseline that connects product boundaries, probability baselines, official draw data governance, recommendation integrity, ML backtesting, Agent governance, security/privacy boundaries, and verification requirements.

The Notion source `TJG System Design Specification v0.1` provides a strong candidate baseline. It correctly positions TJG as a rational data-analysis and probability-audit platform, not a prediction or guaranteed-winning tool.

However, the source needs corrections before it should become an accepted architecture baseline.

## Decision

Adopt `docs/architecture/tjg-system-design-spec.md` as the proposed system design baseline for Taiwan Jackpot Genius.

Do not mark it as accepted yet.

## Required Corrections Before Accepted

- Correct jackpot probability display wherever the source or downstream docs still show the wrong order of magnitude:
  - 大樂透: `C(49, 6) = 13,983,816`, about `1 / 13.98M`.
  - 威力彩: `C(38, 6) * 8 = 22,085,448`, about `1 / 22.09M`.
  - 今彩539: `C(39, 5) = 575,757`, about `1 / 0.576M`.
- Replace unqualified "official CSV" wording with "official downloadable data" unless a specific reviewed format version is being discussed.
- Keep Headroom as an optional developer workflow PoC candidate, not a production runtime dependency.
- Keep Composio-class external action providers as not adopted until source, license, version, telemetry, permissions, allowlist, no-production-write, no-PII-access, rollback, and human approval gates are documented.
- Confirm compatibility with `AGENTS.md`, `docs/prd.md`, `docs/data/official-import-pipeline.md`, `docs/ml/backtesting-discipline.md`, `docs/agent-tool-adoption-priority.md`, and `.agents/memory/project.md`.

## Consequences

Positive:

- Provides one architecture-level source for system design decisions.
- Reduces drift between Notion, WBS, backend, frontend, data, ML, security, and Agent governance documents.
- Makes probability, random-baseline, backtesting, and non-guarantee requirements explicit.
- Keeps external Agent tooling and action providers behind security and human approval gates.

Tradeoffs:

- Adds one more top-level architecture document that must stay synchronized with rolling project state.
- Keeps the system design in Proposed status until source corrections are confirmed.
- Does not implement new runtime behavior by itself.

## Non-Decisions

This ADR does not:

- approve production data import automation;
- approve remote scraping or scheduled sync;
- approve Headroom as active tooling;
- approve Composio or any external action provider;
- approve unattended loop runners;
- change recommendation strategy defaults;
- change API contracts, DB schema, or frontend behavior.

## Acceptance Gate

Change this ADR from `Proposed` to `Accepted` only after:

1. Required corrections are reflected in the system design spec and any downstream source docs under project control.
2. Verification passes.
3. Project state and memory are synchronized.
4. A future commit explicitly records the acceptance decision.

## Sources

- Notion source: `TJG System Design Specification v0.1`, `https://app.notion.com/p/382baa9ca5ec801cb6efe87c27f5c89d`.
- System design spec: `docs/architecture/tjg-system-design-spec.md`.
- Existing data import governance: `docs/data/official-import-pipeline.md`.
- Existing ML governance: `docs/ml/backtesting-discipline.md`.
- Existing Agent tool governance: `docs/agent-tool-adoption-priority.md`.
