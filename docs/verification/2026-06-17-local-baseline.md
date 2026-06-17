# Verification Evidence

Generated at: 2026-06-17 13:02:42 +08:00

## Traceability

| Field | Value |
| --- | --- |
| Commit hash | 13396551c0ccf5f7b838364f213723cccdcf0e8f |
| Branch | main |
| Worktree status | clean |
| Remote URL | Not available |
| CI run URL | Not available |

## Environment

| Field | Value |
| --- | --- |
| Python version | Python 3.12.10 |
| Node version | v22.22.3 |
| npm version | 10.9.8 |

## Dependency Hashes

| File | SHA-256 |
| --- | --- |
| package-lock.json | 785c531f4dac359ec68a20ed68ac05ef3d09f334ebc858c88f0e55041a4afef3 |
| apps/api/pyproject.toml | b1ce95171a2344174e552695bbacc8fa1953fc540f492426ca7b6534dfe9c0b9 |
| Python lockfile | Not configured at current stage |

## Commands

    .\scripts\codex-check.ps1 -SkipInstall

## Results

| Check | Result |
| --- | --- |
| Backend lint | Passed: Ruff reported `All checks passed!` |
| Frontend lint | Passed: `npm run lint:frontend` completed for `apps/web` |
| Backend type check | Passed: mypy reported `Success: no issues found in 8 source files` |
| TypeScript type check | Passed: workspace `npm run typecheck` completed for `apps/web` and `packages/shared` |
| Unit tests | Passed: 43 tests passed, 1 Starlette TestClient deprecation warning |
| Coverage summary | Passed as reporting gate: total 92% coverage, 545 statements, 24 missed, 122 branches, 27 partial branches; 5 files skipped due to complete coverage |
| Migration check | Passed for current stage: no migration directory exists yet |
| Security scan | Passed: Bandit completed with no reported findings |
| Dependency vulnerability scan | Passed by current high-severity gate: Python dependency scan reported no known vulnerabilities; npm audit reported 2 moderate Next/PostCSS advisories |

## Residual Risk

- CI run URL is Not available because this was a local verification run and no Git remote is configured in this workspace.
- npm audit reports 2 moderate advisories through Next/PostCSS (`GHSA-qx2v-qp2m-jg93`). The current dependency scan gate is high severity, so the check passed; do not treat this as a production release waiver without dependency review.
- Python dependency lockfile is not configured yet; evidence records use `apps/api/pyproject.toml` SHA-256 until a later dependency-locking WBS task introduces a Python lockfile.
- Coverage threshold is not enforced yet; this record captures reporting only.
