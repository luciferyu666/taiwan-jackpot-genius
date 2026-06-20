# Current Quality Gates Assessment

Status: Active
Last updated: 2026-06-19
Related goal: `docs/goals/goal-004-quality-gate-expansion.md`

## Summary

Taiwan Jackpot Genius already has a usable local and CI quality baseline for
backend, shared TypeScript, frontend lint/type checks, migrations, security
scan, and dependency scan. Frontend Playwright route smoke coverage exists and
passes, and Goal-004 Slice 7 adds a manual-only GitHub Actions dry-run workflow.
Playwright is still not part of the default local gate, PR CI, push CI, or a
required branch-protection gate.

Goal-004 Slice 1 keeps the default gate stable and adds a separate opt-in local
E2E gate. Goal-004 Slice 7 adds Stage 1 manual `workflow_dispatch` advisory CI.

## Gate Classes

| Class | Meaning |
| --- | --- |
| Blocking default | Runs in the standard local or CI gate and must pass. |
| Blocking opt-in | Runs only when explicitly requested and must pass when requested. |
| Advisory | Recorded as residual risk or follow-up, but does not fail the gate at the current project stage. |
| Manual evidence | Must be documented for release/governance review, but is not fully automated yet. |

## Current Gate Inventory

| Area | Command or source | Local default | CI default | Status |
| --- | --- | --- | --- | --- |
| Backend lint | `python -m ruff check --config apps/api/pyproject.toml apps/api/src apps/api/tests` | Blocking default through `scripts/codex-check.ps1` | Blocking default | Active |
| Frontend lint | `npm run lint:frontend` or `npm run lint -w @taiwan-jackpot-genius/web` | Blocking default | Blocking default | Active |
| Backend type check | `python -m mypy --config-file apps/api/pyproject.toml apps/api/src` | Blocking default | Blocking default | Active |
| TypeScript type check | `npm run typecheck` | Blocking default | Blocking default | Active |
| Shared TypeScript targeted check | `npm run typecheck:shared` | Manual targeted | Covered by root `npm run typecheck` | Active |
| Backend tests and coverage | `python -m pytest apps/api --cov=tjg_api --cov-branch --cov-report=term-missing:skip-covered --cov-report=xml:coverage.xml` | Blocking default | Blocking default | Active |
| Migration dry-run | `.\scripts\migration-dry-run.ps1` | Blocking default | Blocking default | Active |
| Backend security scan | `python -m bandit -q -r apps/api/src` | Blocking default | Blocking default | Active |
| Dependency vulnerability scan | `.\scripts\dependency-scan.ps1 -SkipInstall` | Blocking default | Blocking default | Active |
| Frontend production build | `npm run build -w @taiwan-jackpot-genius/web` | Manual targeted | Not yet default | Active manual gate |
| Frontend Playwright route smoke | `npm run test:e2e -w @taiwan-jackpot-genius/web` | Blocking opt-in through `.\scripts\codex-check.ps1 -IncludeE2E` | Manual advisory through `.github/workflows/playwright-e2e-manual.yml`; not PR/push/default | Active opt-in and manual advisory gate |
| Whitespace patch safety | `git diff --check` | Manual evidence | Not configured | Active manual gate |
| Verification evidence | `docs/verification/*.md` | Manual evidence | Not configured | Active governance gate |

## Findings

1. The default gate is backend-heavy but already includes frontend lint and
   TypeScript checks.
2. The frontend build is a targeted manual gate, not part of `codex-check`.
3. Playwright is valuable as a browser-level route smoke gate, but it requires
   browser availability and can be slower than the default script.
4. GitHub Actions now has a manual-only Playwright dry-run workflow. It is not
   part of PR/push/default CI and still needs first-run evidence.
5. The dependency scan policy currently blocks high-severity npm advisories.
   Existing moderate frontend advisories remain residual risk for
   pre-production review rather than a current hard block.

## Current Recommendation

Keep three distinct quality paths:

| Path | When to use | Command |
| --- | --- | --- |
| Default Codex completion gate | After normal code changes | `.\scripts\codex-check.ps1 -SkipInstall` |
| Frontend targeted release-readiness gate | After frontend route, metadata, layout, or browser-flow changes | `npm run lint -w @taiwan-jackpot-genius/web`, `npm run typecheck -w @taiwan-jackpot-genius/web`, `npm run build -w @taiwan-jackpot-genius/web`, `npm run test:e2e -w @taiwan-jackpot-genius/web` |
| Combined opt-in gate | When a task explicitly requests browser smoke as part of local Codex checks | `.\scripts\codex-check.ps1 -SkipInstall -IncludeE2E` |

## Residual Risks

- E2E is represented only by a manual advisory GitHub Actions workflow; it is
  not a PR/push/default gate.
- Playwright artifact retention is configured only for manual failure artifacts
  and still needs first-run validation.
- Browser version and local Chrome availability can affect E2E reproducibility.
- Frontend unit/component tests remain unimplemented.
- Full WCAG accessibility audit is not covered by the current smoke suite.
- Production canonical URL policy remains deferred from Goal-003 Slice 9.
