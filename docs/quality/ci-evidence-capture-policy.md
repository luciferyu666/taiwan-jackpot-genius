# CI Evidence Capture Policy

Status: Proposed policy for future CI evidence
Date: 2026-06-20
Related Goal: Goal-004 Quality Gate Expansion

## Purpose

Define what Taiwan Jackpot Genius should capture from future CI runs so quality
decisions are auditable without exposing secrets, member data, production data,
or raw official lottery source dumps.

This policy does not enable CI E2E, artifact upload, production deployment, or
unattended automation. It defines the policy that a future CI implementation
must follow.

## Evidence Matrix

| Evidence type | Purpose | When to generate | Upload as CI artifact | Retention recommendation | Privacy / secret risk | Gate status |
| --- | --- | --- | --- | --- | --- | --- |
| Test logs | Show exact failing or passing command output. | Every CI run. | Optional for passing runs; recommended for failures. | 7 days for passing, 14 days for failures. | Medium if logs include environment values; commands must not print secrets. | Blocking when command fails. |
| Pytest summary | Confirm backend unit/integration baseline. | Every backend CI run. | Optional; summary in job log is enough unless failure triage needs artifact. | 7 days pass, 14 days fail. | Low if tests avoid PII and secrets. | Blocking. |
| Coverage summary | Track backend coverage and missing lines. | Every backend CI run. | Upload `coverage.xml` only when needed for coverage tooling; otherwise job log summary is enough. | 7 days routine, 30 days release candidate. | Low, but source paths are exposed. | Advisory unless a later threshold is approved. |
| Alembic dry-run logs | Verify migrations are importable and ordered. | Every CI run that includes backend checks. | Job log is enough unless migration failure needs artifact. | 7 days pass, 14 days fail. | Low; must not include DB credentials. | Blocking. |
| Frontend lint logs | Verify frontend code quality. | Every CI run. | Job log only by default. | 7 days pass, 14 days fail. | Low. | Blocking. |
| Frontend typecheck logs | Verify TypeScript contracts. | Every CI run. | Job log only by default. | 7 days pass, 14 days fail. | Low. | Blocking. |
| Frontend build logs | Verify production build readiness. | Future frontend CI or release CI. | Job log only by default. | 7 days pass, 14 days fail. | Medium if env values are printed; build must not print secrets. | Blocking when enabled. |
| Playwright report | Summarize route smoke / browser E2E results. | Only after CI E2E is explicitly enabled. | Upload on failure; upload on release-candidate pass only if approved. | 14 days failure, 30 days release candidate. | Medium; may include URLs and visible page content. | Blocking only after CI E2E is approved. |
| Playwright trace | Debug browser failures with DOM/network/timing detail. | Failure only. | Upload only after CI E2E and artifact upload are approved. | 14 days failure. | High; traces can include DOM text, URLs, headers, storage, screenshots, and network metadata. | Advisory for triage; E2E failure remains blocking when CI E2E is enabled. |
| Screenshot | Capture visible failure state. | Failure only. | Upload only after CI E2E and artifact upload are approved. | 14 days failure. | Medium to high if page contains member data or secrets. | Advisory for triage. |
| Video | Capture full browser flow. | Deferred by default. | No upload until separately approved. | 7 to 14 days if approved. | High; can expose full UI state and inputs. | Deferred. |
| Dependency scan output | Track known dependency vulnerabilities. | Every CI run. | Job log is enough; upload sanitized report only if needed. | 14 days routine, 30 days release candidate. | Low to medium; may expose package graph. | Blocking for configured failure thresholds; current npm advisory remains residual risk. |
| Security scan output | Track static security findings. | Every CI run. | Job log is enough; upload sanitized report only if needed. | 14 days routine, 30 days release candidate. | Medium if source snippets or paths are included. | Blocking for high-confidence failures unless exception documented. |

## Prohibited Artifact Content

Never store or upload:

- `.env` files or `.env.*` files
- secrets, tokens, credentials, private keys, or API keys
- production database URLs
- production tokens
- browser cookies
- browser session storage or local storage
- full member emails, passwords, or PII
- raw official lottery source dumps
- production database dumps
- authenticated production browser sessions

## Blocking Versus Advisory Evidence

Blocking by default:

- lint failures
- type-check failures
- pytest failures
- migration dry-run failures
- security scan failures that violate the accepted threshold
- dependency scan failures that violate the accepted threshold
- Playwright failures only after CI E2E is explicitly enabled

Advisory by default:

- coverage movement until a threshold is approved
- Playwright traces/screenshots as triage aids
- npm advisory exceptions already recorded as residual risk
- flaky-test notes until a flake policy is approved

## CI E2E Status

Playwright CI E2E is not enabled yet. This policy is a prerequisite for a future
CI implementation slice, not an implementation.
