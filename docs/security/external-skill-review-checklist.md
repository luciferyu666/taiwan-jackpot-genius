# External Skill Review Checklist

Status: Active
Last updated: 2026-06-19

## 1. Purpose

Use this checklist before installing, executing, trialing, or promoting any
external AI Agent skill, plugin skill, marketplace skill, generated harness, or
skill bundle for Taiwan Jackpot Genius.

Default decision is `watch` or `avoid` until the review is complete.

## 2. Review Summary

| Field | Value |
| --- | --- |
| Skill name |  |
| Source URL |  |
| Maintainer / organization |  |
| License |  |
| Version / release / commit hash |  |
| Requested by |  |
| Review date |  |
| Reviewer |  |
| Intended TJG use |  |
| Decision | `allowed` / `trial` / `watch` / `avoid` |

## 3. Source and Supply Chain

| Check | Yes / No / N/A | Notes |
| --- | --- | --- |
| Source URL is recorded. |  |  |
| Maintainer is identifiable. |  |  |
| License is compatible with project use. |  |  |
| Version, release, or commit hash is pinned. |  |  |
| README / documentation reviewed. |  |  |
| `SKILL.md` or equivalent instructions reviewed. |  |  |
| Dependencies are listed and reviewed. |  |  |
| Known issues or advisories checked. |  |  |

## 4. Script and Execution Risk

| Check | Yes / No / N/A | Notes |
| --- | --- | --- |
| Scripts are present. |  |  |
| Installer scripts are present. |  |  |
| Generated shell commands are present. |  |  |
| MCP / connector config is present. |  |  |
| Browser automation is present. |  |  |
| Scripts were read before execution. |  |  |
| Execution can be sandboxed. |  |  |
| Execution can run without admin rights. |  |  |
| Rollback/removal plan exists. |  |  |

## 5. Access Review

| Check | Yes / No / N/A | Notes |
| --- | --- | --- |
| Network access required. |  |  |
| Network destinations are documented. |  |  |
| Filesystem writes required. |  |  |
| Allowed write paths are documented. |  |  |
| Secret access required. |  |  |
| Environment-variable access required. |  |  |
| Browser cookie/session access required. |  |  |
| External service access required. |  |  |
| External publishing or notification access required. |  |  |
| Production database access required. |  |  |
| Member data access required. |  |  |

## 6. Production Impact Review

| Check | Yes / No / N/A | Notes |
| --- | --- | --- |
| Can mutate production infrastructure. |  |  |
| Can write production data. |  |  |
| Can send emails, posts, webhooks, or notifications. |  |  |
| Can modify legal, privacy, or responsible-gaming content. |  |  |
| Can alter CI/CD, deployment, or release behavior. |  |  |
| Can change dependencies or lockfiles. |  |  |
| Can alter `AGENTS.md`, governance docs, or skill registry automatically. |  |  |

## 7. TJG Product Boundary Review

| Check | Yes / No / N/A | Notes |
| --- | --- | --- |
| Avoids guaranteed-winning or prediction-certainty claims. |  |  |
| Avoids investment-return claims. |  |  |
| Avoids ticket sale / purchase / redemption behavior. |  |  |
| Avoids Taiwan Lottery affiliation claims. |  |  |
| Preserves responsible-gaming and 18+ boundaries. |  |  |

## 8. Trial Plan

| Field | Value |
| --- | --- |
| Trial environment |  |
| Allowed paths |  |
| Forbidden paths |  |
| Allowed network destinations |  |
| Forbidden data | secrets, member data, production data, raw official lottery dumps |
| Representative task |  |
| Success criteria |  |
| Maximum runtime |  |
| Maximum iterations |  |
| Artifacts to inspect |  |
| Cleanup steps |  |

## 9. Decision

Choose exactly one:

- `allowed`: safe for the reviewed scope and registered.
- `trial`: safe only for a bounded non-production evaluation.
- `watch`: useful idea, not approved for execution.
- `avoid`: not suitable for Taiwan Jackpot Genius.

Decision:

Rationale:

Residual risk:

Next review trigger:

Registry update:

Rollback/removal plan:
