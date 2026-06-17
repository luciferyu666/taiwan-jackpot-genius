# ADR-Agent-001: Adopt Loop Engineering as Governance-First Agent Orchestration Layer

Status: Accepted
Date: 2026-06-17
Scope: Taiwan Jackpot Genius Agent Methodology, Codex Workflow, Skill Registry, Agent Governance, Tech Radar, WBS / Epics, Project State / Memory

## Context

Taiwan Jackpot Genius uses Codex-first development with project-specific skills, WBS-driven delivery, security and privacy gates, lottery-domain safeguards, data import discipline, and release verification.

The project needs a repeatable way to manage recurring Agent work without converting Codex into uncontrolled automation. Candidate recurring work includes CI failure triage, staging data-import quality checks, documentation drift detection, Agent tool governance review, and recommendation backtest reporting.

Loop Engineering is useful only if it strengthens governance. It must not become permission to run unattended automation, merge code, deploy production, write production data, access member data, publish externally, or bypass human review.

## Decision

Adopt Loop Engineering as a governance-first Agent orchestration methodology.

This adoption includes:

- `docs/agent/loop-engineering-orchestration-layer.md`
- `docs/agent/loop-registry.md`
- `docs/agent/loop-runbook.md`
- `docs/agent/loop-safety-policy.md`
- `.agents/skills/tjg-loop-engineering/SKILL.md`
- `docs/tech-radar/2026-loop-engineering-agent-methodology.md`
- WBS, Epic, Skill Registry, Project State, and Memory synchronization

This adoption does not enable:

- unattended loop runner
- heartbeat automation
- auto-fix loop
- auto-merge
- auto-deploy
- production database writes
- member data access or export
- external notification or email sending
- public content publishing
- legal, privacy, terms, or responsible-gaming policy changes without human review

## Current Execution State

| Area | Decision |
| --- | --- |
| Governance | adopted |
| Loop registry | proposed loops only |
| Loop runner | disabled |
| Unattended loops | not enabled |
| Production-impacting loops | forbidden |
| External write actions | human approval required |
| Code-changing loop PoC | separate worktree preferred |

## Loop Status Vocabulary

The project loop registry uses this status set:

| Status | Meaning |
| --- | --- |
| `proposed` | Designed but not run. |
| `approved-for-poc` | Safety-reviewed and approved for manual sandbox, worktree, or staging PoC. |
| `active` | Has PoC evidence, verification evidence, cost/runtime evidence, rollback path, and explicit approval. |
| `paused` | Temporarily stopped and requires review before resuming. |
| `disabled` | Intentionally turned off and cannot run. |
| `rejected` | Rejected because the loop is unsafe, unverifiable, too broad, or not valuable enough. |

All initial loops remain `proposed`.

## Required Loop Contract

Every loop must define:

- goal and non-goals
- trigger or cadence
- inputs and source of truth
- allowed tools and forbidden tools
- allowed paths and forbidden paths
- maximum iterations
- maximum runtime
- maximum diff
- verification method
- stop conditions
- human approval gates
- rollback or disable plan
- audit log fields

## Consequences

Positive consequences:

- Recurring Agent work gains explicit boundaries, verification, stop conditions, audit trail, and rollback.
- Future low-risk PoCs can be evaluated without prematurely installing or enabling a loop runner.
- The project can use Memory, Skills, Tools, Agents, and WBS state together instead of relying on one-off prompts.

Tradeoffs and risks:

- Loop governance adds documentation overhead before automation can be trialed.
- Smooth loops may increase cognitive surrender if humans stop reviewing outputs.
- Loop failures can repeat or amplify if stop conditions and verification are weak.
- Cost and context use can grow quickly for logs, backtests, or multi-agent review loops.

Risk controls:

- Keep all loops `proposed` until explicit review.
- Prefer manual PoC before active automation.
- Keep code-changing loops in isolated worktrees.
- Stop on repeated failure, scope expansion, credential requirement, forbidden path access, failed verification, or limit breach.
- Preserve human approval before external writes, branch pushes, dependency changes, deployment changes, privacy/legal/responsible-gaming edits, and long ML/backtesting runs.

## First PoC Candidates

Recommended first PoCs remain low-risk and reviewable:

| Loop | Canonical loop key | Current status |
| --- | --- | --- |
| CI Failure Triage | `ci-failure-triage` | `proposed` |
| Lottery Data Import Quality | `lottery-data-import-quality` | `proposed` |
| Docs Drift Detection | `docs-drift-detection` | `proposed` |
| Agent Tool Governance Review | `agent-tool-governance-review` | `proposed` |
| Recommendation Backtest Report | `recommendation-backtest-report` | `proposed` |

Short names such as `docs-drift-check` or `agent-tool-governance` may appear in planning notes, but the canonical keys above are used in this repository.

## Verification

This ADR records a governance decision only. It does not change runtime behavior.

Release-grade verification for the current baseline should include:

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

If loop runner tooling is ever introduced later, verification must additionally include security review, PoC run report, rollback / disable test, audit log review, and WBS / registry synchronization.

## Sources

- Notion formal adoption conclusion: `https://app.notion.com/p/382baa9ca5ec8013a108c23882f0fc49`
- Notion Loop Engineering methodology source: `https://app.notion.com/p/382baa9ca5ec808f9befceb5659c6f09`
- Fetched through Notion connector on 2026-06-17 Asia/Taipei.
