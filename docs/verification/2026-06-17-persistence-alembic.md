# Verification Evidence

Generated at: 2026-06-17 15:09:40 +08:00

## Traceability

| Field | Value |
| --- | --- |
| Verified base commit | `25d393a7b5f3cc1cab9237475d718a5ee8b09484` |
| Branch | `main` |
| Worktree status during verification | Dirty with WBS-02.03 persistence changes |
| Remote URL | Not available |
| CI run URL | Not available / local verification only |

Note: this evidence records the local verification run for the WBS-02.03 Alembic
and database persistence slice before the final commit containing these changes.
Downstream release notes should cite the final Git commit as the delivery commit
and this file as the local verification evidence.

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
| apps/api/pyproject.toml | eed27950b1f5de41fa3420ee7adf3e6aabfd891eda932944af13686a99861238 |
| Python lockfile | Not configured at current stage |

## Commands

```powershell
.\.venv\Scripts\python -m pytest apps/api/tests/test_persistence.py apps/api/tests/test_api.py -q
.\scripts\codex-check.ps1
.\scripts\codex-check.ps1 -SkipInstall
```

## Results

| Check | Result |
| --- | --- |
| Targeted persistence/API tests | Passed: 24 tests passed, 1 Starlette TestClient deprecation warning |
| Backend lint | Passed: Ruff reported `All checks passed!` |
| Frontend lint | Passed: `npm run lint:frontend` completed for `apps/web` |
| Backend type check | Passed: mypy reported `Success: no issues found in 13 source files` |
| TypeScript type check | Passed: workspace `npm run typecheck` completed for `apps/web` and `packages/shared` |
| Unit tests | Passed: 49 tests passed, 1 Starlette TestClient deprecation warning |
| Coverage summary | Passed as reporting gate: total 92% coverage, 721 statements, 33 missed, 152 branches, 31 partial branches; 8 files skipped due to complete coverage |
| Migration check | Passed: Alembic migration dry-run generated SQL from `apps/api/alembic.ini` and revision `20260617_0001_initial_persistence` |
| Security scan | Passed: Bandit completed with no reported findings |
| Dependency vulnerability scan | Passed by current high-severity gate: Python dependency scan reported no known vulnerabilities; npm audit reported 2 moderate Next/PostCSS advisories |

Final repeat check after documentation updates:

```text
.\scripts\codex-check.ps1 -SkipInstall passed with 49 tests, 92% total coverage, and Alembic migration dry-run passed.
```

## Residual Risk

- CI run URL is not available because this was a local verification run and no Git remote is configured in this workspace.
- npm audit still reports 2 moderate advisories through Next/PostCSS (`GHSA-qx2v-qp2m-jg93`). The current dependency scan gate is high severity, so the check passed; do not treat this as a production release waiver without dependency review.
- Python dependency lockfile is not configured yet; evidence records use `apps/api/pyproject.toml` SHA-256 until a later dependency-locking WBS task introduces a Python lockfile.
- Coverage threshold is not enforced yet; this record captures reporting only.
- Alembic migration dry-run verifies generated SQL only. Production migration readiness still needs rollback policy, backup/restore notes, staging verification, and owner approval.
- The database repository is opt-in via `TJG_DRAW_HISTORY_BACKEND=database`; official-source import, scheduled sync, member data, recommendation persistence, and result checking remain future WBS work.
