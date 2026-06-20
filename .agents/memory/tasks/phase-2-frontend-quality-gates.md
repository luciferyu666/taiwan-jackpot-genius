# Task Memory: Phase 2 Frontend Quality Gates

狀態：Active
最後更新：2026-06-20

## Scope

This memory covers Goal-004 quality gates:

- Slice 1: frontend E2E / Playwright gate readiness and local quality-gate expansion.
- Slice 2: Agent plan compliance / execution deviation governance.
- Slice 3: Plan Compliance Evidence Template and Rubric Judge integration.
- Slice 4: Plan Compliance Evidence Adoption Pilot.
- Slice 5: CI evidence capture and Playwright artifact policy.
- Slice 6: CI Playwright workflow proposal and non-blocking dry-run plan.
- Slice 7: manual `workflow_dispatch` Playwright CI dry-run.
- Slice 8: first manual GitHub Actions run evidence preparation and blocked
  status.

## Accepted Behavior

| id | memory | evidence |
| --- | --- | --- |
| `frontend-quality-gate-001` | The default completion command remains `.\scripts\codex-check.ps1 -SkipInstall`; it must not run Playwright unless requested. | `scripts/codex-check.ps1`, `docs/verification/goal-004-quality-gate-expansion.md` |
| `frontend-quality-gate-002` | `.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E` is the local opt-in blocking E2E gate. It runs `npm run test:e2e -w @taiwan-jackpot-genius/web`. | `scripts/codex-check.ps1`, `docs/quality/playwright-gate-readiness-plan.md` |
| `frontend-quality-gate-003` | Playwright now has a manual-only GitHub Actions dry-run workflow at `.github/workflows/playwright-e2e-manual.yml`. It is not triggered by PR/push/default CI and is not required by branch protection. Further CI promotion requires first-run evidence, runtime budget, flake policy, and repeated-pass evidence. | `docs/quality/current-quality-gates-assessment.md`, `.github/workflows/ci.yml`, `.github/workflows/playwright-e2e-manual.yml` |
| `frontend-quality-gate-004` | Existing moderate npm advisory remains residual pre-production risk; do not force dependency fixes that downgrade or break Next.js without a separate approved dependency review. | `docs/verification/goal-004-quality-gate-expansion.md` |
| `frontend-quality-gate-005` | Public read-only same-route query controls use native anchors instead of `next/link` so query/hash navigation remains deterministic under Playwright. This covers game-detail draw-history controls, `/history` explorer controls, and `/trends` explorer controls. | `apps/web/app/games/[code]/page.tsx`, `apps/web/src/components/draw-history/DrawHistoryControls.tsx`, `apps/web/src/components/trends/TrendExplorerControls.tsx`, `docs/verification/goal-004-quality-gate-expansion.md` |
| `frontend-quality-gate-006` | Goal-004 Slice 2 adds docs-only Agent plan compliance governance: strategy brief, deviation taxonomy, Coverage/Order/Out-of-bounds checklist gate, Plan Conflict Report, bad-plan escalation, and no-claim-without-verification. | `docs/goals/goal-004-quality-gate-expansion/slice-2-agent-plan-compliance-strategy-brief.md`, `docs/agent/agent-execution-deviation-analysis.md`, `docs/quality/agent-plan-compliance-gate.md`, `docs/quality/bad-plan-escalation-policy.md`, `docs/verification/goal-004-quality-gate-expansion.md` |
| `frontend-quality-gate-007` | Karpathy-style minimal AI coding rules are accepted as docs-only quality governance. They add think-before-coding, avoid-over-engineering, precise-modification, and goal-oriented-execution checks to the existing plan-compliance gate. | `docs/tech-radar/2026-karpathy-ai-coding-rules.md`, `docs/agent/karpathy-style-minimal-ai-coding-rules.md`, `docs/quality/minimal-diff-and-overengineering-gate.md`, `docs/verification/goal-004-quality-gate-expansion.md` |
| `frontend-quality-gate-008` | Goal-004 Slice 3 adds a reusable Markdown Plan Compliance Evidence Template and requires Rubric Judge to review evidence for claimed tests, forbidden scope, claim-without-verification, over-engineering, unrelated diffs, and residual risks. | `docs/goals/goal-004-quality-gate-expansion/slice-3-plan-compliance-evidence-template-strategy-brief.md`, `docs/quality/plan-compliance-evidence-template.md`, `docs/agent/rubrics/rubric-judge-report-template.md`, `docs/verification/goal-004-quality-gate-expansion.md` |
| `frontend-quality-gate-009` | Goal-004 Slice 4 pilots the evidence template on Goal-003 Slice 9, Goal-004 Slice 1, and Goal-004 Slice 3. The pilot finds the template useful for non-trivial slices, identifies inconsistent older worktree-status evidence, and keeps automated scoring / CI/default gate integration deferred. | `docs/goals/goal-004-quality-gate-expansion/slice-4-plan-compliance-evidence-adoption-pilot-strategy-brief.md`, `docs/quality/plan-compliance-pilot/README.md`, `docs/quality/plan-compliance-pilot/findings.md`, `docs/verification/goal-004-quality-gate-expansion.md` |
| `frontend-quality-gate-010` | Goal-004 Slice 5 defines CI evidence capture and Playwright artifact policy before CI E2E promotion. Current `.gitignore` already ignores `apps/web/blob-report/`, `apps/web/playwright-report/`, and `apps/web/test-results/`; CI E2E and artifact upload remain deferred. | `docs/goals/goal-004-quality-gate-expansion/slice-5-ci-evidence-artifact-policy-strategy-brief.md`, `docs/quality/ci-evidence-capture-policy.md`, `docs/quality/playwright-artifact-policy.md`, `docs/quality/playwright-current-config-assessment.md`, `docs/quality/playwright-ci-readiness-proposal.md`, `docs/verification/goal-004-quality-gate-expansion.md` |
| `frontend-quality-gate-011` | Goal-004 Slice 6 defines a concrete GitHub Actions Playwright proposal and staged non-blocking CI dry-run plan. Recommended status remains Stage 0 local explicit command only, with Stage 1 manual `workflow_dispatch` advisory proposed as a future implementation slice. No `.github/workflows` file is added or modified. | `docs/goals/goal-004-quality-gate-expansion/slice-6-ci-playwright-workflow-proposal-strategy-brief.md`, `docs/quality/playwright-github-actions-proposal.md`, `docs/quality/playwright-nonblocking-ci-dry-run-plan.md`, `docs/verification/goal-004-quality-gate-expansion.md` |
| `frontend-quality-gate-012` | Goal-004 Slice 7 implements Stage 1 manual `workflow_dispatch` Playwright CI dry-run at `.github/workflows/playwright-e2e-manual.yml`. The workflow provisions Google Chrome for `channel: "chrome"`, runs `npm run test:e2e -w @taiwan-jackpot-genius/web`, and uploads failure-only artifacts with 14-day retention. First real GitHub Actions run evidence remains required. | `docs/goals/goal-004-quality-gate-expansion/slice-7-manual-playwright-ci-dry-run-strategy-brief.md`, `.github/workflows/playwright-e2e-manual.yml`, `docs/quality/playwright-github-actions-proposal.md`, `docs/quality/playwright-nonblocking-ci-dry-run-plan.md`, `docs/verification/goal-004-quality-gate-expansion.md` |
| `frontend-quality-gate-013` | Goal-004 Slice 8 prepares first manual GitHub Actions run evidence but is blocked / not run. The local repo has no configured Git remote, so Codex cannot safely infer the GitHub repository target or trigger `gh workflow run`. Run URL, browser provisioning evidence, and artifact validation remain pending human workflow execution. | `docs/goals/goal-004-quality-gate-expansion/slice-8-first-manual-ci-run-evidence-strategy-brief.md`, `docs/quality/playwright-manual-github-actions-run-checklist.md`, `docs/quality/playwright-manual-ci-run-evidence.md`, `docs/verification/goal-004-quality-gate-expansion.md` |

## Known Pitfalls

| id | pitfall | mitigation |
| --- | --- | --- |
| `frontend-quality-gate-pitfall-001` | Treating opt-in E2E as default CI readiness overstates the project state. | Say "local opt-in only" until CI browser provisioning and artifacts are implemented. |
| `frontend-quality-gate-pitfall-002` | Playwright can pass locally while CI fails if browser dependencies are missing. | Use official Playwright CI setup guidance before promoting CI E2E. |
| `frontend-quality-gate-pitfall-003` | E2E adds runtime and can slow the everyday Codex completion loop. | Keep E2E behind `-IncludeE2E` until the runtime budget is accepted. |
| `frontend-quality-gate-pitfall-004` | A one-off pass is not enough to call a browser suite non-flaky. | Require repeated passes and a flake triage policy before default promotion. |
| `frontend-quality-gate-pitfall-005` | Same-route query/hash controls can render valid `href` values but fail to navigate reliably if browser behavior is only inferred from static markup. | Keep Playwright coverage for query-control clicks and prefer deterministic native anchors for read-only same-route query/hash controls when needed. |
| `frontend-quality-gate-pitfall-006` | A detailed plan can still be wrong or unsafe. Continuing execution just because a plan exists can create false compliance. | Stop when repo state, validation evidence, AGENTS, Goal Contract, or safety policy conflicts with the plan, then produce a Plan Conflict Report. |
| `frontend-quality-gate-pitfall-007` | "Minimal" AI coding advice can be misread as permission to skip tests, source review, or security checks. | Treat the minimal-diff gate as an added scope-control check only; it never overrides verification, privacy, release, or product-boundary requirements. |
| `frontend-quality-gate-pitfall-008` | A reusable evidence template can become ceremony if it is filled without real command output or scope review. | Treat the template as proof packaging only; a missing check, forbidden-scope touch, or unsupported claim still fails Rubric Judge. |
| `frontend-quality-gate-pitfall-009` | A pilot can be mistaken for automated enforcement. | Say explicitly that Slice 4 is a manual docs-only adoption pilot, not CI/default gate integration or automated scoring. |
| `frontend-quality-gate-pitfall-010` | Playwright traces, screenshots, and reports can expose DOM text, URLs, storage, cookies, or member data if uploaded without policy. | Keep artifacts local and ignored until CI E2E and artifact upload are explicitly approved; upload failure-only artifacts after privacy review. |
| `frontend-quality-gate-pitfall-011` | A GitHub Actions workflow proposal can be mistaken for an enabled CI job. | Record the active stage explicitly: Stage 0 current, Stage 1 proposed only, and no `.github/workflows` change unless separately approved. |
| `frontend-quality-gate-pitfall-012` | A manual workflow can be mistaken for PR/push/default E2E coverage. | Say "Stage 1 manual advisory only" until PR/push triggers, branch protection, and first-run evidence are explicitly added. |
| `frontend-quality-gate-pitfall-013` | A prepared evidence template can be mistaken for a completed GitHub Actions run. | Require a real run URL, result, browser provisioning status, artifact behavior, and privacy review before marking Slice 8 passed. |

## Exit State

- Goal-004 Slice 1 is complete as local quality-gate readiness.
- `scripts/codex-check.ps1` has an opt-in `-IncludeE2E` flag.
- Default `codex-check` does not run E2E.
- CI has a manual-only Playwright E2E dry-run workflow; default CI and PR/push
  CI do not run E2E.
- Game-detail draw-history, `/history`, and `/trends` query controls have post-fix E2E evidence after same-route query/hash navigation failed in repeat validation runs.
- Goal-004 Slice 2 adds docs-only plan-compliance and execution-deviation governance without runtime, product, automation, external tool, CI/default gate, or production behavior changes.
- Karpathy-style minimal AI coding rules are documented as docs-only governance and do not add automated scoring, tools, dependencies, or runtime enforcement.
- Goal-004 Slice 3 adds docs-only Plan Compliance Evidence Template / Rubric Judge integration and does not add automated scoring, CI/default gate integration, tools, dependencies, automation, or runtime enforcement.
- Goal-004 Slice 4 adds docs-only Plan Compliance Evidence Adoption Pilot and does not add automated scoring, CI/default gate integration, tools, dependencies, automation, or runtime enforcement.
- Goal-004 Slice 5 adds docs-only CI evidence capture and Playwright artifact policy, current-config assessment, and CI readiness proposal. It does not add CI E2E, artifact upload implementation, default gate changes, tools, dependencies, automation, production workflow, or runtime enforcement.
- Goal-004 Slice 6 adds docs-only Playwright GitHub Actions proposal and non-blocking CI dry-run plan. It keeps the project at Stage 0 and proposes Stage 1 manual advisory only; it does not add `.github/workflows`, CI E2E, artifact upload implementation, default gate changes, tools, dependencies, automation, production workflow, or runtime enforcement.
- Goal-004 Slice 7 adds Stage 1 manual-only Playwright CI dry-run. It does not add PR/push/default E2E, branch protection, deployment, secrets, production workflow, dependencies, runtime changes, or member-data access.
- Goal-004 Slice 8 prepares first manual GitHub Actions run evidence, but the
  workflow was not run. It remains blocked pending human execution because this
  local repository has no configured Git remote.

## Deferred Work

- Actual first manual GitHub Actions run evidence for `.github/workflows/playwright-e2e-manual.yml`.
- Artifact upload validation in real CI.
- PR/push/default Playwright CI promotion.
- Default local E2E gate decision.
- Frontend unit/component test evaluation.
- Full WCAG accessibility audit.
- Production canonical URL policy.
- Automated plan-compliance scoring.
- Plan-compliance integration into CI or default local gates.
- Automated minimal-diff or over-engineering scoring.
- Automated Plan Compliance Evidence Template generation or scoring.
