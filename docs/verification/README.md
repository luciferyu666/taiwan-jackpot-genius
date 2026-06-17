# Verification Evidence

狀態：Active
最後更新：2026-06-17

## 1. 目的

本目錄保存 Taiwan Jackpot Genius 的可追溯驗證證據格式。後續 release note、治理審查、WBS closure、Agent handoff 不應只寫「43 passed」或「checks passed」，而應保留足以重建驗證環境的欄位。

## 2. Required Evidence Fields

每份 verification evidence 至少包含：

- Commit hash：被驗證的 Git revision。
- CI run URL：GitHub Actions run URL；若是 local-only 驗證，明確寫 `Not available / local verification only`。
- Test command：實際執行的命令，不只寫摘要。
- Python version：實際 runtime version。
- Node / npm version：實際 runtime version。
- Dependency lockfile hash：至少記錄 `package-lock.json` SHA-256；Python 尚未有 lockfile 時，記錄 `apps/api/pyproject.toml` SHA-256 並標註 Python lockfile 尚未配置。
- Coverage summary：pytest-cov output 的 line/branch coverage summary；若 coverage 尚未配置，需明確寫 `Not configured` 並建立後續 WBS-14 task。
- Check results：lint、type check、unit tests、migration check、security scan、dependency scan。
- Residual risk：CI 不可用、掃描 advisory、skip、例外或未配置項目。

## 3. Local Evidence Command

產生 evidence skeleton：

```powershell
.\scripts\verification-evidence.ps1 -OutputPath docs\verification\YYYY-MM-DD-local.md
```

執行完整檢查：

```powershell
.\scripts\codex-check.ps1 -SkipInstall
```

若 dependencies 有變更，需執行：

```powershell
.\scripts\codex-check.ps1
```

## 4. Current Coverage Policy

`scripts/codex-check.ps1` 與 GitHub Actions CI 的 Python test step 必須輸出 pytest-cov coverage summary。

Current coverage command:

```powershell
.\.venv\Scripts\python -m pytest apps/api --cov=tjg_api --cov-branch --cov-report=term-missing:skip-covered --cov-report=xml:coverage.xml
```

Current stage does not enforce a minimum coverage threshold. A minimum threshold may be introduced under WBS-14 after backend persistence, auth, frontend tests, and ML/backtesting tests are broader than the current MVP vertical slice.

Generated coverage artifacts are local outputs and must not be committed:

- `.coverage`
- `coverage.xml`
- `htmlcov/`

## 5. Evidence Review Rule

Before release, every evidence record must answer:

- Which commit was verified?
- Was the verification local, CI, or both?
- Which exact commands ran?
- Which versions and dependency hashes were used?
- What did coverage report?
- Were any checks unavailable or advisory-only?
- Are residual risks acceptable for the release stage?
