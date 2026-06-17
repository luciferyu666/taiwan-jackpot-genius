# Verification Evidence

Generated at: 2026-06-17 13:43:51 +08:00

## Traceability

| Field | Value |
| --- | --- |
| Commit hash | Pre-commit source: `dde64ebd92e5fe761d769002ca1c6d551441a510`; final change is the commit containing this file |
| Branch | main |
| Worktree status | dirty |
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

## Commands

    .\scripts\codex-check.ps1 -SkipInstall

## Results

| Check | Result |
| --- | --- |
| Ruff lint | Passed; all checks passed |
| Frontend lint | Passed; `eslint .` completed for `apps/web` |
| Backend type check | Passed; mypy reported success for 8 source files |
| TypeScript type check | Passed for `@taiwan-jackpot-genius/web` and `@taiwan-jackpot-genius/shared` |
| Unit tests | Passed; 43 tests passed with 1 Starlette TestClient deprecation warning |
| Coverage summary | Total 92%; 545 statements, 24 missed, 122 branches, 27 partial branches |
| Migration check | Passed for current stage; no migration directory exists yet |
| Security scan | Passed; Bandit completed during `codex-check` |
| Dependency vulnerability scan | Python scan passed with no known vulnerabilities; npm high-severity gate passed with 2 moderate Next/PostCSS advisories |

## Residual Risk

- CI run URL is Not available for local-only verification.
- npm audit still reports moderate advisory `GHSA-qx2v-qp2m-jg93` through Next/PostCSS; current project gate blocks high severity and above.
- This was a documentation/governance change; no backend API, frontend runtime behavior, migration, or production configuration changed.
