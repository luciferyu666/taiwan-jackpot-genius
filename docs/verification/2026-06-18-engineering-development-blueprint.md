# Verification Evidence

Generated at: 2026-06-18 Asia/Taipei

## Traceability

| Field | Value |
| --- | --- |
| Scope | TJG Engineering Development Blueprint v0.1 accepted roadmap baseline |
| Accepted Notion baseline | `https://app.notion.com/p/382baa9ca5ec80409830cc05ce0f2c0b` |
| Supporting Notion source | `https://app.notion.com/p/382baa9ca5ec80dc8547d767f6af82b5` |
| Notion confirmation | `https://app.notion.com/p/382baa9ca5ec8065a481e66342567589` |
| Original adoption source commit | `befe8ee4b465baaf6759d2c082c256c61a0a7363` |
| Source-confirmation update source commit | `594035d` / `594035d docs(roadmap): adopt engineering blueprint` |
| Notion-confirmation update source commit | `ec59e7a` / `ec59e7a docs(roadmap): confirm blueprint source` |
| Branch | `main` |
| Worktree status during verification | Dirty, expected documentation changes |
| CI run URL | Not available / local verification only |

## Environment

| Field | Value |
| --- | --- |
| Python version used by checks | Python 3.12.10 from `.venv` |
| Node version | v22.22.3 |
| npm version | 10.9.8 |

## Dependency Hashes

| File | SHA-256 |
| --- | --- |
| `package-lock.json` | `785C531F4DAC359EC68A20ED68AC05EF3D09F334EBC858C88F0E55041A4AFEF3` |
| `apps/api/pyproject.toml` | `EED27950B1F5DE41FA3420EE7ADF3E6AABFD891EDA932944AF13686A99861238` |

## Commands

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

## Results

| Check | Result |
| --- | --- |
| Ruff lint | Passed; all checks passed |
| Frontend lint | Passed; `eslint .` completed for `apps/web` |
| Backend type check | Passed; mypy reported success for 21 source files |
| TypeScript type check | Passed for `@taiwan-jackpot-genius/web` and `@taiwan-jackpot-genius/shared` |
| Unit tests | Passed; 68 tests passed with 1 Starlette TestClient deprecation warning |
| Coverage summary | Total 86%; 1,458 statements, 161 missed, 282 branches, 64 partial branches |
| Migration check | Passed; Alembic migration dry-run ran through revisions `20260617_0001` and `20260617_0002` |
| Security scan | Passed; Bandit completed during `codex-check` |
| Dependency vulnerability scan | Python scan passed with no known vulnerabilities; npm high-severity gate passed with 2 moderate Next/PostCSS advisories |

## Residual Risk

- CI run URL is not available because this workspace has no configured remote CI evidence.
- npm audit still reports moderate advisory `GHSA-qx2v-qp2m-jg93` through Next/PostCSS; the current project gate blocks high severity and above.
- The accepted Notion baseline URL was re-fetched on 2026-06-18 Asia/Taipei and now resolves with the accepted roadmap title and content.
- This change is documentation and planning governance only. It does not change API behavior, database schema, frontend runtime, recommendation defaults, active automation, external tool status, deployment, or production configuration.
