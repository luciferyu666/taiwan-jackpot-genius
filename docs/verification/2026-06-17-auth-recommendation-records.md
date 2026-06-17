# Verification Evidence

Generated at: 2026-06-17 16:04:33 +08:00

## Traceability

| Field | Value |
| --- | --- |
| Verified base commit | `3326f8a6bbf667a137ac636d4efd899eb63cca8e` |
| Branch | `main` |
| Worktree status during verification | Dirty with WBS-07 / WBS-11 auth and recommendation-record changes |
| Remote URL | Not available |
| CI run URL | Not available / local verification only |

Note: this evidence records the local verification run before the final commit
containing these changes. Downstream release notes should cite the final Git
commit as the delivery commit and this file as the local verification evidence.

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
.\.venv\Scripts\python -m pytest apps/api/tests/test_auth_recommendations.py -q
.\.venv\Scripts\python -m pytest apps/api -q
.\.venv\Scripts\python -m ruff check apps/api/src apps/api/tests
.\.venv\Scripts\python -m mypy apps/api/src
npm run typecheck
.\scripts\migration-dry-run.ps1
.\scripts\codex-check.ps1 -SkipInstall
```

## Results

| Check | Result |
| --- | --- |
| Targeted auth/recommendation tests | Passed: 7 tests passed, 1 Starlette TestClient deprecation warning |
| Backend tests | Passed: 56 tests passed, 1 Starlette TestClient deprecation warning |
| Backend lint | Passed: Ruff reported `All checks passed!` |
| Frontend lint | Passed: `npm run lint:frontend` completed for `apps/web` |
| Backend type check | Passed: mypy reported `Success: no issues found in 15 source files` |
| TypeScript type check | Passed: workspace `npm run typecheck` completed for `apps/web` and `packages/shared` |
| Coverage summary | Passed as reporting gate: total 91% coverage, 1,090 statements, 66 missed, 216 branches, 52 partial branches; 8 files skipped due to complete coverage |
| Migration check | Passed: Alembic migration dry-run generated SQL through `20260617_0002_auth_recommendation_records` |
| Security scan | Passed: Bandit completed with no reported findings after renaming non-secret PBKDF2 constants to avoid hardcoded-password false positive |
| Dependency vulnerability scan | Passed by current high-severity gate: Python dependency scan reported no known vulnerabilities; npm audit reported 2 moderate Next/PostCSS advisories |

Final repeat check after documentation updates:

```text
.\scripts\codex-check.ps1 -SkipInstall passed with 56 tests, 91% total coverage, and Alembic migration dry-run passed through 20260617_0002_auth_recommendation_records.
```

## Residual Risk

- CI run URL is not available because this was a local verification run and no Git remote is configured in this workspace.
- npm audit still reports 2 moderate advisories through Next/PostCSS (`GHSA-qx2v-qp2m-jg93`). The current dependency scan gate is high severity, so the check passed; do not treat this as a production release waiver without dependency review.
- Python dependency lockfile is not configured yet; evidence records use `apps/api/pyproject.toml` SHA-256 until a later dependency-locking WBS task introduces a Python lockfile.
- Coverage threshold is not enforced yet; this record captures reporting only.
- Auth/RBAC is MVP-only. OAuth/SSO, email verification, refresh/logout revocation, password reset, production rate limiting, account deletion/export, retention policy, and full consent history remain future work.
- Current bearer tokens are signed and expiring but not server-side revocable.
