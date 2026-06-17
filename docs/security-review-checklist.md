# Security Review Checklist

版本：v0.1
狀態：Active
最後更新：2026-06-17

## 1. 目的

本文件定義 Taiwan Jackpot Genius 的安全、隱私、權限、Agent memory 與 Agent supply-chain 審查清單。當任務涉及 auth、member data、admin、exports、notifications、memory store、external skills、external APIs、deployment scripts 或 production readiness 時，必須搭配 `tjg-security-privacy-review` 使用。

## 2. Trigger

使用本 checklist 的情境：

- 新增或修改登入、session、SSO、OAuth。
- 新增或修改會員資料、推薦紀錄、個資保存或刪除帳號。
- 新增或修改管理後台、資料審核、系統維運功能。
- 新增外部 API、connector、plugin、skill、script 或資料來源。
- 新增或評估 Agent memory、Dreaming-style consolidation、desktop Agent、repo indexing、context compression、browser automation、anti-detection browser、GUI-to-CLI、external code-generation tools。
- 新增或評估 recurring Agent loop、heartbeat automation、background repair workflow、auto-triage、auto-fix、auto-review 或 loop runner。
- 新增資料匯出、通知、排程、部署或 production 設定。
- 修改 `.env.example`、secrets、logging、rate limit、CORS 或 CSRF 設定。

## 3. Auth / Authorization

- Authentication flow 是否清楚定義。
- Session/token 生命週期是否定義。
- Authorization 是否在 API/service layer 執行。
- RBAC 是否覆蓋 member、admin、ops、data reviewer。
- Admin endpoints 是否預設拒絕未授權角色。
- Permission tests 是否覆蓋允許與拒絕情境。

## 4. PII / Privacy

- 是否收集必要最小個資。
- 是否避免 logging passwords、tokens、full email addresses、private keys、敏感個資。
- Recommendation history 是否有 user boundary。
- Account deletion / data deletion 需求是否被記錄。
- Export 是否做權限檢查、審計與最小欄位輸出。
- Fixtures 是否不包含真實個資。

## 5. Web App Security

- CSRF risk 是否處理。
- XSS risk 是否處理。
- SQL injection 是否透過 parameterized query / ORM 避免。
- Rate limit / abuse controls 是否定義。
- CORS 設定是否最小化。
- Error responses 是否不洩漏 stack trace、secret、database details。

## 6. Lottery / Recommendation Safety

- Copy 是否避免 `必中`、`破解`、`保證`、`穩賺`、`投資報酬`。
- Recommendation-facing flow 是否保留 disclaimer。
- Backtesting 是否包含 random baseline。
- Model training/evaluation 是否避免 future draw leakage。
- Model version 是否保存於 API/persistence records。

## 7. Agent / Skill Supply Chain

- External skill 來源是否記錄。
- License、version 或 commit hash 是否記錄。
- 是否包含 executable scripts。
- Scripts 是否讀取 secrets、刪除資料、改寫 git history、連線未知服務。
- 是否限制執行範圍。
- 是否有代表性 task evaluation。
- 是否已登錄 `docs/skill-registry.md`。
- Memory Layer 是否禁止保存 secrets、credentials、tokens、private keys、browser cookies、full emails、會員資料、production dumps、raw official lottery source data 或未授權客戶商業資訊。
- Project / Task Memory 是否只保存 sanitized decisions、pitfalls、phase state 與可重用工程教訓。
- Global Memory promotion 是否已去識別化、跨至少兩個情境驗證，且不含 Taiwan Jackpot Genius 專屬商業或會員資料。
- Dreaming-style consolidation 是否只產生 reviewable output，不自動覆寫、刪除或提升來源 memory。
- External memory store / managed Dreaming 類工具是否已確認 API provider、retention policy、region、encryption、access control、cost、export/delete path、rollback 與 audit trail。
- Browser automation 是否遵守資料來源條款、robots、授權與平台風控，不得用於繞過 Cloudflare、CAPTCHA 或登入限制。
- Repo indexing / knowledge graph 是否只在本地執行，且不外傳 private repo、secrets、會員資料或 source documents。
- CodeGraph 類工具是否已確認 version / commit、license、telemetry 狀態、MCP config diff、`.codegraph/` ignore、uninstall / uninit path。
- CLI-Anything / CLI-Hub 類工具是否已確認 registry entry、upstream software license、installer script、generated harness code、filesystem/network scope、artifact output、sandbox、uninstall path。
- Headroom / context compression 類工具是否已確認 source、package、license、version、telemetry、cache/store location、TTL、cleanup path、runtime assets、Windows reliability、protected-field preservation、benchmark results、rollback path。
- Headroom 是否禁止壓縮 legal、privacy、responsible-gaming、security、auth、RBAC、deployment approval、raw lottery source data、secrets、member data、production data。
- Headroom 是否禁止用 remote install scripts、未審查 MCP config、未受控 proxy routing，並禁止 `headroom learn` 自動改寫 `AGENTS.md` 或 governance files。
- OpenHuman / desktop memory / personal context assistant 類工具是否維持 personal-assess only；不得讀取 official data、secrets、member data、production context、browser cookies 或 authenticated sessions，除非未來 WBS 明確提升狀態並完成安全審查。
- Agent-operable CLI 是否禁止自動安裝未知 package、操作 production/admin/member data、繞過 GUI 權限提示或對外發布。
- Agent loop 是否已登錄 `docs/agent/loop-registry.md`，且狀態不是未審核 active。
- Agent loop 是否具備 max iterations、max runtime、max diff、allowed paths、forbidden paths、stop conditions、human approval gates、rollback/disable plan 與 audit log。
- Code-changing loop 是否使用 worktree 或等效隔離，且一次只處理單一 issue、PR、import report 或 drift report。
- Agent loop 是否禁止 auto-merge、auto-deploy、production DB writes、member data export、external notification、public publishing 與 legal/privacy/responsible-gaming policy edits by default。
- Agent loop 是否在需要 secrets、credentials、production access、member data、高風險檔案或重複失敗時停止。

## 8. Deployment / Release

- `.env.example` 是否與實際設定同步。
- Migration 是否可 dry-run 或有 current-stage note。
- Rollback plan 是否存在。
- Dependency scan 是否通過或例外已文件化。
- Bandit/security scan 是否通過或 residual risk 已記錄。
- Release notes 是否提及安全或資料邊界變更。

## 9. Review Output

Security-sensitive tasks must include:

- Scope reviewed.
- Findings ordered by severity.
- Fixes applied or recommendations.
- Tests/scans run.
- Residual risk.

## 10. Source

- Notion source：建議的 AI Agent 開發工作流，`https://app.notion.com/p/37dbaa9ca5ec807c8c4fe4192ffc51d9`
- Notion source：GitHub 上的 Project Headroom，`https://app.notion.com/p/GitHub-Project-Headroom-37ebaa9ca5ec802dbd80ff3d9e99ac31`
- Reference：Anthropic Dreams documentation，`https://platform.claude.com/docs/en/managed-agents/dreams`
- Notion source：Loop Engineering Agent methodology，`https://app.notion.com/p/382baa9ca5ec808f9befceb5659c6f09`
- Repo skill：`.agents/skills/tjg-security-privacy-review/SKILL.md`
