# Taiwan Jackpot Genius Project Skills Profile

版本：v0.1
狀態：Active
最後更新：2026-06-17

## 1. 目的

本文件定義 Taiwan Jackpot Genius 的專案級技能配置。Project Skills 保存本專案特有的產品定位、品牌方向、使用者角色、合規邊界、技術棧慣例、API contract 同步規則與彩券 domain workflow。

Project Skills 不是全域常駐技能；新專案需要依自身產品、產業、品牌、法規與技術棧重新配置。Global Skills 只提供精簡治理能力，Project Skills 才承載專案脈絡。

## 2. Project Skills Registry

| id | Project Skill | Scope | Source | Status | Purpose |
| --- | --- | --- | --- | --- | --- |
| `frontend-design` | Frontend Design | Project | `docs/frontend-design-foundation.md` | active | 建立 Taiwan Jackpot Genius 的前端視覺方向與反 AI 樣板化設計 protocol。 |
| `uiux-pro-max` | UIUX Pro Max | Project | `docs/frontend-design-foundation.md` | active | 以設計總監視角審查資訊層級、產業適配、可用性與 design system。 |
| `brand-design-rules` | 產品品牌設計規則 | Project | `docs/frontend-design-foundation.md`、`docs/prd.md` | active | 定義可信、理性、資料導向且不賭博化的品牌視覺與語氣。 |
| `design-system` | Design System | Project | `docs/frontend-design-foundation.md` | planned | 建立 typography、color、component、layout、interaction、motion 規則。 |
| `compliance-copy` | 合規文案 | Project | `docs/05-compliance-and-responsible-gaming.md`、`docs/prd.md` | active | 管理不保證中獎、非投資、18+、責任投注與隱私相關文案。 |
| `tech-stack-conventions` | 技術棧慣例 | Project | `README.md`、`docs/monorepo-architecture.md`、`AGENTS.md` | active | 定義 FastAPI、Python、TypeScript shared schema、monorepo、CI 與檢查流程慣例。 |
| `api-contract-sync` | API contract 同步規則 | Project | `docs/04-api-contract.md`、`packages/shared/src/api-schemas.ts`、`apps/api/src/tjg_api/schemas.py` | active | 確保 Python API schema、TypeScript types 與文件同步。 |
| `lottery-game-rules` | 彩券規則驗證 workflow | Project | `apps/api/src/tjg_api/domain/game_rules.py`、`packages/shared/config/lottery-games.json` | active | 管理大樂透、威力彩、今彩 539 規則與選號/開獎驗證。 |
| `draw-history-workflow` | 開獎歷史 workflow | Project | `apps/api/src/tjg_api/domain/draw_history.py` | active | 管理 fixture-backed draw import、驗證、查詢與未來資料庫替換邊界。 |
| `draw-stats-workflow` | 開獎統計 workflow | Project | `apps/api/src/tjg_api/domain/draw_stats.py` | active | 管理熱門號、冷門號、頻率、遺漏期數與非預測聲明。 |
| `recommendation-workflow` | 推薦邏輯 workflow | Project | `apps/api/src/tjg_api/domain/recommendations.py` | active | 管理 rule-based balanced strategy、model version、explanation 與 disclaimer enforcement。 |
| `result-checking-workflow` | 對獎流程 workflow | Project | `docs/core-user-flows.md`、`docs/03-data-model.md` | candidate | 後續建立推薦對獎、命中結果與 idempotent checking。 |
| `context-budget-workflow` | Context budget workflow | Project | `docs/agent/headroom-context-compression-layer.md`, `.agents/skills/tjg-context-budget/SKILL.md` | active | 管理大型 logs、JSON、CSV、MCP outputs、長對話與 token/cost pressure 的保留、摘要、切分或壓縮決策。 |
| `headroom-evaluation-workflow` | Headroom evaluation workflow | Project | `docs/agent/headroom-context-compression-layer.md`, `.agents/skills/tjg-headroom-evaluation/SKILL.md` | active | 管理 Headroom source review、PoC gate、Windows 測試、cache/telemetry、benchmark 與 adoption decision。 |
| `token-cost-benchmark-workflow` | Token cost benchmark workflow | Project | `docs/engineering/token-cost-benchmark.md`, `.agents/skills/tjg-token-cost-benchmark/SKILL.md` | active | 管理 token、latency、quality、retrieval、protected-field preservation 與 false omission evidence。 |
| `loop-engineering-workflow` | Loop Engineering workflow | Project | `docs/adr/ADR-Agent-001-loop-engineering-governance.md`, `docs/agent/loop-engineering-orchestration-layer.md`, `.agents/skills/tjg-loop-engineering/SKILL.md` | active | 管理 recurring Agent loop 的 trigger、scope、stop conditions、verification、human approval、audit 與 rollback。 |
| `strategy-first-workflow` | Strategy-first Agent workflow | Project | `docs/adr/ADR-Agent-003-strategic-trajectory-abstraction.md`, `docs/agent/strategy-first-agent-pattern.md`, `.agents/skills/tjg-strategy-planner/SKILL.md`, `.agents/skills/tjg-strategy-self-review/SKILL.md` | active | 管理 non-trivial work 的 Strategy Brief、Strategy Revision Gate、Strategy Self-Review 與 loop strategy。 |
| `goal-oriented-workflow` | Goal-Oriented Agent Management workflow | Project | `docs/adr/ADR-Agent-004-goal-oriented-agent-management.md`, `docs/agent/goal-oriented-agent-management-layer.md`, `.agents/skills/tjg-goal-mode/SKILL.md`, `.agents/skills/tjg-rubric-judge/SKILL.md` | active | 管理 durable Agent work 的 Goal Prompt、rubric、iteration policy、stop conditions、human approval gates 與 evidence-based judge。 |

實體 repo-local Skill implementations 位於 `.agents/skills`，目前 active 清單見第 13 節。

## 3. Project Skill Rules

- Project Skills 可引用 Global Skills，但不得覆寫 Global Skills 的安全、測試、版本、review 與 registry 規則。
- Project Skills 可包含專案脈絡、domain rules、品牌語氣、API contract、資料模型與合規邊界。
- Project Skills 變更時需更新 WBS、project state 與相關 source documents。
- 若 Project Skill 重複被多個專案採用且無專案耦合，才可評估升級為 Global Skill。
- 若 Project Skill 只在單次任務使用，應降級為 Task Skill 或候選 workflow。
- Project Skills 的價值在於強制專案 workflow，不在於累積更多泛用能力。Taiwan Jackpot Genius 優先保留能治理彩券隨機性、資料正確性、回測紀律、會員隱私、安全審查與不誇大推薦效果的 skills。

### 3.1 Agent Operating System Mapping

`docs/tjg-agent-operating-system.md` 是本專案 Project Skills 的執行層。每個 repo-local skill 都應扮演一個 gate：

| Gate | Primary Skill | Why it exists |
| --- | --- | --- |
| Strategy-first decisions | `tjg-strategy-planner`, `tjg-strategy-self-review` | 讓 non-trivial work 先定義任務策略、範圍、驗證與停止條件，再檢討實際執行。 |
| Goal-oriented completion | `tjg-goal-mode`, `tjg-rubric-judge` | 讓 durable work 先有 Goal Prompt、rubric、iteration policy、stop conditions，再以 evidence-based judge 判斷是否完成。 |
| Lottery randomness | `tjg-lottery-domain` | 避免推薦、統計與文案暗示可破解或保證中獎。 |
| Data correctness | `tjg-data-import-pipeline` | 確保開獎資料來源、期別、日期、號碼與匯入結果可驗證。 |
| TDD / API contract | `tjg-api-tdd` | 讓 API、schema、shared types、tests 與 docs 同步。 |
| ML backtesting | `tjg-ml-backtesting` | 強制 random baseline、walk-forward、leakage check 與 model version。 |
| Frontend design | `tjg-frontend-design-system` | 建立可信資料產品 UI，避免 AI 樣板與賭博刺激感。 |
| Privacy / security | `tjg-security-privacy-review` | 保護會員資料、RBAC、external skills、secrets 與 deployment 邊界。 |
| Context budget | `tjg-context-budget` | 避免大型 logs、JSON、CSV、MCP outputs 直接塞入上下文，並保護不可壓縮區域。 |
| Headroom evaluation | `tjg-headroom-evaluation` | 讓 Headroom 只能透過 PoC、benchmark、安全審查與 rollback gate 逐步評估。 |
| Token cost evidence | `tjg-token-cost-benchmark` | 要求以本專案任務量測 token savings、latency、quality 與資訊遺漏。 |
| Loop engineering | `tjg-loop-engineering` | 讓 recurring Agent loops 先定義 trigger、scope、limits、stop conditions、approval gates 與 audit log。 |
| Release verification | `tjg-release-check` | 交付前確認 checks、docs、WBS、無 secrets、無誇大文案。 |

## 4. Frontend Design Project Skill

本專案前端設計方向：

- 可信資料產品。
- 理性分析與可解釋推薦。
- 具台灣電腦型彩券語境，但不使用賭場化或刺激投注的視覺語言。
- 以資料表、趨勢圖、號碼球、期別資訊、推薦理由與風險聲明建立產品辨識度。

不得使用：

- 暗示必中、破解、保證提升中獎率的視覺。
- 過度金色財富感或投資報酬感。
- 無理由漸層、制式卡片牆、缺乏品牌辨識的 AI 樣板介面。

## 5. UIUX Pro Max Project Skill

本專案 UIUX Pro Max 採用以下行業定位：

| Dimension | Taiwan Jackpot Genius Setting |
| --- | --- |
| Industry Lens | Financial-like data product + SaaS analytical tool + restrained consumer entertainment |
| Primary UX Goal | 查詢、理解、產生、保存、對獎都能清楚完成 |
| Risk Control | 每個推薦、趨勢與回測流程都需避免預測保證感 |
| Information Density | 比行銷頁高，比內部後台低；優先支援掃描與比較 |
| Accessibility | 號碼、表格、圖表、CTA 與風險聲明需可讀、可聚焦、可在手機使用 |

## 6. Brand Design Rules

品牌方向：

- Trustworthy：可信。
- Analytical：資料導向。
- Calm：理性，不鼓動投注。
- Transparent：推薦與統計皆可解釋。
- Taiwan-local：保留台灣彩券語境，但不暗示官方授權。

內容語氣：

- 使用繁體中文。
- 專業但不艱澀。
- 避免「必中」、「破解」、「穩賺」、「投資報酬」。
- 推薦永遠是娛樂與資料分析參考。

## 7. Design System Project Skill

前端 scaffold 後需落地：

- Typography：頁面標題、區塊標題、表格數字、圖表標籤、風險聲明。
- Color：brand、semantic、chart、warning、neutral。
- Components：draw number chips、game selector、stats chart cards、recommendation panel、disclaimer block、data table。
- Layout：遊戲頁、歷史查詢、趨勢分析、推薦流程、會員紀錄、管理後台。
- Interaction：loading、empty、error、success、disabled、focus、hover、mobile states。

## 8. Compliance Copy Project Skill

固定合規概念：

```text
Taiwan Jackpot Genius 所有推薦號碼皆根據歷史資料、統計特徵與模型規則產生。
彩券開獎具有隨機性，任何推薦結果皆不保證中獎。
請量力而為，勿借貸投注，未滿 18 歲不得購買或兌領彩券。
```

每個推薦、趨勢、回測、會員保存與結果頁都需有適當風險聲明。

## 9. Tech Stack Conventions Project Skill

本專案慣例：

- Monorepo。
- Backend：FastAPI, Python 3.12.10, Pydantic, pytest, Ruff, mypy。
- Frontend：Next.js 16 / React 19 / TypeScript / Tailwind CSS，`apps/web` scaffold 已建立。
- Shared types：`packages/shared`。
- Shared game config：`packages/shared/config/lottery-games.json`。
- Checks：`.\scripts\codex-check.ps1 -SkipInstall`。
- Docker local infra：PostgreSQL `15432`，Redis `16379`。

## 10. API Contract Sync Project Skill

任何 API 變更需同步：

1. FastAPI route：`apps/api/src/tjg_api/main.py`
2. Pydantic schema：`apps/api/src/tjg_api/schemas.py`
3. TypeScript shared schema：`packages/shared/src/api-schemas.ts`
4. API contract：`docs/04-api-contract.md`
5. Tests：`apps/api/tests`
6. WBS / project state / README when behavior changes

## 11. Domain Workflows

| Workflow | Current Status | Next Expected Evolution |
| --- | --- | --- |
| 彩券規則驗證 | Done | 保持由 shared config 驅動，不在 UI hard-code。 |
| 開獎歷史 | Fixture-backed | 未來替換為 DB-backed official import。 |
| 開獎統計 | Fixture-backed | 可擴充更多統計與快取。 |
| 推薦邏輯 | Rule-based balanced | 可擴充策略、回測與會員保存。 |
| 對獎流程 | Candidate | 建立 deterministic result checking 與 idempotent tests。 |

## 12. Promotion / Demotion Rules

- Project Skill → Global Skill：需跨 3 個以上專案成功使用，且可移除 Taiwan Jackpot Genius 耦合。
- Project Skill → Task Skill：若只在單次內容、單一頁面或一次性活動使用。
- Candidate → Active：需有文件、測試或至少一次完成的 vertical slice。
- Active → Deprecated：若被新架構取代，需保留遷移說明。

## 13. Project-owned Skill Implementations

以下已建立為 active repo-local Skills。Skills 不包含 executable scripts；部分 skill 可能包含 `agents/openai.yaml` 這類非執行 UI metadata。

| Skill | Layer | Status | Source | Purpose |
| --- | --- | --- | --- | --- |
| `tjg-project-planner` | Layer 1 / 2 | active | `.agents/skills/tjg-project-planner/SKILL.md` | 需求、PRD、WBS、Epic、Issue、milestone、風險與驗收標準。 |
| `tjg-strategy-planner` | Layer 1 / 2 | active | `.agents/skills/tjg-strategy-planner/SKILL.md` | Strategy Brief、non-goals、allowed scope、validation plan、stop conditions 與 strategy revision gate。 |
| `tjg-strategy-self-review` | Layer 1 / 2 | active | `.agents/skills/tjg-strategy-self-review/SKILL.md` | Strategy Self-Review、偏差檢討、驗證證據、風險與後續策略建議。 |
| `tjg-goal-mode` | Layer 1 / 2 / 7 | active | `.agents/skills/tjg-goal-mode/SKILL.md` | Goal Prompt、completion contract、rubric、iteration policy、stop conditions 與 human approval gates。 |
| `tjg-rubric-judge` | Layer 1 / 2 / 7 | active | `.agents/skills/tjg-rubric-judge/SKILL.md` | Evidence-based judge report、Pass / Needs Revision / Blocked / Stop / Escalate 決策。 |
| `tjg-lottery-domain` | Layer 1 / 2 | active | `.agents/skills/tjg-lottery-domain/SKILL.md` | 彩券規則、號碼驗證、對獎、推薦文案與免責邊界。 |
| `tjg-data-import-pipeline` | Layer 1 / 2 | active | `.agents/skills/tjg-data-import-pipeline/SKILL.md` | 歷史資料匯入、CSV/Excel 正規化、民國/西元日期與資料品質。 |
| `tjg-api-tdd` | Layer 2 | active | `.agents/skills/tjg-api-tdd/SKILL.md` | FastAPI endpoint、API schema、shared TypeScript contract 與 TDD。 |
| `tjg-ml-backtesting` | Layer 2 | active | `.agents/skills/tjg-ml-backtesting/SKILL.md` | 推薦策略、模型回測、random baseline、walk-forward validation 與 metrics。 |
| `tjg-frontend-design-system` | Layer 3 | active | `.agents/skills/tjg-frontend-design-system/SKILL.md` | Tailwind token、number ball、ticket card、chart card、disclaimer banner、RWD。 |
| `tjg-security-privacy-review` | Layer 1 / 2 | active | `.agents/skills/tjg-security-privacy-review/SKILL.md` | Auth、RBAC、PII、OWASP、secret、Agent supply chain 與外部 API 風險。 |
| `tjg-release-check` | Layer 2 | active | `.agents/skills/tjg-release-check/SKILL.md` | merge、release、deploy、rollback、env、檢查流程與 release notes。 |
| `tjg-content-writer` | Layer 4 | active | `.agents/skills/tjg-content-writer/SKILL.md` | 產品文案、教學、公告、技術文章、responsible gaming 與 draft-only publishing。 |
| `tjg-context-budget` | Layer 2 / 6 | active | `.agents/skills/tjg-context-budget/SKILL.md` | 大型 logs、JSON、CSV、tool outputs 與長對話的 context budget gate。 |
| `tjg-headroom-evaluation` | Layer 1 / 6 | active | `.agents/skills/tjg-headroom-evaluation/SKILL.md` | Headroom PoC、source/license/version、Windows reliability、cache/telemetry 與 adoption gate。 |
| `tjg-token-cost-benchmark` | Layer 6 | active | `.agents/skills/tjg-token-cost-benchmark/SKILL.md` | token/cost/latency/quality/retrieval benchmark 與 promotion evidence。 |
| `tjg-loop-engineering` | Layer 7 | active | `.agents/skills/tjg-loop-engineering/SKILL.md` | recurring Agent loop 設計、stop conditions、safety limits、approval gates、audit 與 rollback。 |

## 14. Sources

- Global Skills Profile：`docs/global-skills-profile.md`
- Agent Foundation Layer：`docs/agent-foundation-layer.md`
- Four-Layer Skills Architecture：`docs/agent-four-layer-skills.md`
- Frontend Design Foundation：`docs/frontend-design-foundation.md`
- API Contract：`docs/04-api-contract.md`
- PRD：`docs/prd.md`
- Core User Flows：`docs/core-user-flows.md`
- Notion Project Skills Source：`https://app.notion.com/p/359baa9ca5ec80b49188e2d9ee9488ca`
- Notion Agent Productivity Source：`https://app.notion.com/p/37dbaa9ca5ec8026a8c5cfce76c9b1df`
- Notion Headroom Source：`https://app.notion.com/p/GitHub-Project-Headroom-37ebaa9ca5ec802dbd80ff3d9e99ac31`
- Notion Loop Engineering Formal Adoption Conclusion：`https://app.notion.com/p/382baa9ca5ec8013a108c23882f0fc49`
- Notion Loop Engineering Source：`https://app.notion.com/p/382baa9ca5ec808f9befceb5659c6f09`
- Notion StraTA Agent methodology：`https://app.notion.com/p/382baa9ca5ec800ea829d9c938f6a8bc`
- Notion StraTA Taiwan Jackpot Genius adoption note：`https://app.notion.com/p/382baa9ca5ec80c79451f9c7ca0fa16a`
- Notion Goal Mode source：`https://app.notion.com/p/382baa9ca5ec80fda813f89e565ccaf1`
- Reference：StraTA arXiv preprint，`https://arxiv.org/abs/2605.06642`
- OpenAI Codex Agent Skills reference：`https://developers.openai.com/codex/skills`
- OpenAI Codex Goal Mode reference：`https://developers.openai.com/codex/use-cases/follow-goals`
