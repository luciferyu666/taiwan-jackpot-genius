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
| `git diff --check` output | Prove whitespace and patch hygiene before review. | Every CI run and every local completion check. | Job log only by default. | 7 days pass, 14 days fail. | Low. | Blocking. |
| Test logs | Show exact failing or passing command output. | Every CI run. | Optional for passing runs; recommended for failures. | 7 days for passing, 14 days for failures. | Medium if logs include environment values; commands must not print secrets. | Blocking when command fails. |
| Pytest summary | Confirm backend unit/integration baseline. | Every backend CI run. | Optional; summary in job log is enough unless failure triage needs artifact. | 7 days pass, 14 days fail. | Low if tests avoid PII and secrets. | Blocking. |
| Coverage summary | Track backend coverage and missing lines. | Every backend CI run. | Upload `coverage.xml` only when needed for coverage tooling; otherwise job log summary is enough. | 7 days routine, 30 days release candidate. | Low, but source paths are exposed. | Advisory unless a later threshold is approved. |
| Alembic dry-run logs | Verify migrations are importable and ordered. | Every CI run that includes backend checks. | Job log is enough unless migration failure needs artifact. | 7 days pass, 14 days fail. | Low; must not include DB credentials. | Blocking. |
| Bandit output | Record Python static security scan results. | Every backend/security CI run. | Job log by default; upload sanitized report only when triage requires it. | 14 days routine, 30 days release candidate. | Medium if snippets or paths expose implementation details. | Blocking for accepted severity threshold. |
| Python dependency scan output | Record known vulnerability scan results for Python dependencies. | Every dependency/security CI run. | Job log by default; upload sanitized report only when needed. | 14 days routine, 30 days release candidate. | Low to medium; exposes package graph. | Blocking for accepted severity threshold. |
| npm audit summary | Record known vulnerability scan results for Node dependencies. | Every frontend/dependency CI run. | Job log by default; upload sanitized report only when needed. | 14 days routine, 30 days release candidate. | Low to medium; exposes package graph. | Blocking for accepted severity threshold; current moderate advisory remains residual risk. |
| Frontend lint logs | Verify frontend code quality. | Every CI run. | Job log only by default. | 7 days pass, 14 days fail. | Low. | Blocking. |
| Frontend typecheck logs | Verify TypeScript contracts. | Every CI run. | Job log only by default. | 7 days pass, 14 days fail. | Low. | Blocking. |
| Frontend build logs | Verify production build readiness. | Future frontend CI or release CI. | Job log only by default. | 7 days pass, 14 days fail. | Medium if env values are printed; build must not print secrets. | Blocking when enabled. |
| Shared TypeScript typecheck logs | Verify shared API schema/type contracts. | Every CI run that touches shared packages or frontend contracts. | Job log only by default. | 7 days pass, 14 days fail. | Low. | Blocking. |
| Playwright report | Summarize route smoke / browser E2E results. | Only after CI E2E is explicitly enabled. | Upload on failure; upload on release-candidate pass only if approved. | 14 days failure, 30 days release candidate. | Medium; may include URLs and visible page content. | Blocking only after CI E2E is approved. |
| Playwright trace | Debug browser failures with DOM/network/timing detail. | Failure only. | Upload only after CI E2E and artifact upload are approved. | 14 days failure. | High; traces can include DOM text, URLs, headers, storage, screenshots, and network metadata. | Advisory for triage; E2E failure remains blocking when CI E2E is enabled. |
| Screenshot | Capture visible failure state. | Failure only. | Upload only after CI E2E and artifact upload are approved. | 14 days failure. | Medium to high if page contains member data or secrets. | Advisory for triage. |
| Video | Capture full browser flow. | Deferred by default. | No upload until separately approved. | 7 to 14 days if approved. | High; can expose full UI state and inputs. | Deferred. |
| `codex-check` summary | Provide the top-level local or CI quality-gate result across lint, typecheck, tests, migration, security, dependency scan, and optional E2E. | Every Codex handoff and future CI quality-gate job. | Job log by default; release evidence may link to sanitized summary. | 14 days routine, 30 days release candidate. | Medium if raw command output includes paths or env values; sanitize before sharing. | Blocking when any included blocking gate fails. |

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

Playwright CI E2E is implemented only as a manual Stage 1 dry-run workflow at
`.github/workflows/playwright-e2e-manual.yml`. It is not triggered by
`pull_request`, `push`, schedule, deployment, or production events, and it is
not a required PR gate.

First real GitHub Actions run evidence is not complete. Goal-004 Slice 8
prepared the run checklist and evidence placeholder, but the workflow was not
run because the local repository has no configured Git remote. Until a human
operator runs the workflow and records the run URL/result, CI browser
provisioning and CI artifact behavior remain unvalidated.

Evidence files:

- `docs/quality/playwright-manual-github-actions-run-checklist.md`
- `docs/quality/playwright-manual-ci-run-evidence.md`

## Slice 6 Workflow Proposal Alignment

Goal-004 Slice 6 kept the project at Stage 0 and proposed Stage 1. Goal-004
Slice 7 implements Stage 1 as a manual `workflow_dispatch` advisory workflow.

For Stage 1:

- keep evidence advisory and non-blocking
- use failure-only Playwright artifact upload by default
- use 14-day retention for failure artifacts
- avoid uploading video, cookies, storage state, tokens, member data, raw
  official lottery dumps, `.env`, or production payloads
