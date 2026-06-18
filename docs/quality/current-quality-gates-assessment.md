# Current Quality Gates Assessment

Status: Active
Last updated: 2026-06-19
Related goal: `docs/goals/goal-004-quality-gate-expansion.md`

## Summary

Taiwan Jackpot Genius already has a usable local and CI quality baseline for
backend, shared TypeScript, frontend lint/type checks, migrations, security
scan, and dependency scan. The main gap after Goal-003 Slice 9 is that frontend
Playwright route smoke coverage exists and passes, but it is not part of the
default local gate or CI gate.

Goal-004 Slice 1 keeps the default gate stable and adds a separate opt-in local
E2E gate.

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
| Frontend Playwright route smoke | `npm run test:e2e -w @taiwan-jackpot-genius/web` | Blocking opt-in through `.\scripts\codex-check.ps1 -IncludeE2E` | Not yet default | Active opt-in gate |
| Whitespace patch safety | `git diff --check` | Manual evidence | Not configured | Active manual gate |
| Verification evidence | `docs/verification/*.md` | Manual evidence | Not configured | Active governance gate |

## Findings

1. The default gate is backend-heavy but already includes frontend lint and
   TypeScript checks.
2. The frontend build is a targeted manual gate, not part of `codex-check`.
3. Playwright is valuable as a browser-level route smoke gate, but it requires
   browser availability and can be slower than the default script.
4. GitHub Actions currently does not install Playwright browsers or upload
   Playwright artifacts, so adding CI E2E in this slice would be premature.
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

- E2E is not yet represented in GitHub Actions.
- Playwright artifact retention is not configured.
- Browser version and local Chrome availability can affect E2E reproducibility.
- Frontend unit/component tests remain unimplemented.
- Full WCAG accessibility audit is not covered by the current smoke suite.
- Production canonical URL policy remains deferred from Goal-003 Slice 9.
