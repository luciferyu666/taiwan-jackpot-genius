# Tech Radar 2026 Week 115: Agent Infrastructure

版本：v0.1
狀態：Active radar note
最後更新：2026-06-15

## 1. 目的

本文件將 Notion「GitHub 一週熱點第 115 期技術簡報：桌面 AI 助理、編程 Agent 強化與實時 3D 重建新進展」轉成 Taiwan Jackpot Genius 的技術雷達與 Agent 開發方法論輸入。

本文件不是外部工具採購或立即導入決策。它的用途是：

- 追蹤 Agent infrastructure、coding-agent productivity、GUI automation、browser automation 與 multimodal perception 的技術方向。
- 判斷哪些能力可納入 Taiwan Jackpot Genius 的 Agent 開發作業系統。
- 將高風險工具放進安全與合規審查，而不是默認採用。
- 避免為了追熱點而導入不符合專案 workflow 的工具。

## 2. Radar Decision Rules

| Ring | Meaning |
| --- | --- |
| Adopt | 已符合本專案需求與治理，可納入工作流或規則。 |
| Trial | 可在本地、非 production、非敏感資料環境試驗。 |
| Assess | 值得追蹤，但需更多驗證、license、security、maintenance review。 |
| Hold | 暫不導入，或只作為反面案例 / 風險提示。 |

Adoption gate：

- 外部工具或 skill 不得跳過 `docs/security-review-checklist.md`。
- 涉及 executable scripts、browser automation、資料抓取、外部 API、repo indexing 或 code generation 時，需先登錄 `docs/skill-registry.md` 或建立候選紀錄。
- 任何 productivity claim 需以 Taiwan Jackpot Genius repo 的實際任務驗證，不直接採信宣傳數字。
- 不得把反爬、隱身、繞驗證能力用於違反資料來源條款或平台規則的工作。

## 3. Executive Summary

第 115 期內容的主軸是 Agent 基礎設施從「會呼叫工具」走向「有記憶、有索引、有更低成本的上下文管理、可操作桌面與 GUI、並具備更強空間感知」。

對 Taiwan Jackpot Genius 最有價值的方向不是直接導入所有熱門工具，而是吸收下列方法論：

- 用 repo knowledge graph 或索引降低 Agent 盲目搜尋成本。
- 用 context compression 和 token-cost benchmark 控制長時間 Agent 任務的上下文膨脹。
- 用 Memory Layer 將跨專案、專案與任務經驗沉澱為可審查記憶，而不是把所有內容都轉成常駐 skill。
- 將成熟、可重複的 workflow 轉成可治理的 skills。
- 對 GUI-to-CLI 工具保持關注，因為它可能降低前端、資料工具、設計工具與本機軟體自動化成本。
- 對 OpenHuman / desktop memory agent 保持個人評估等級；不得列為團隊標準工具，且不得在未審查前接觸會員資料、secrets 或 production 資料。
- 對反檢測瀏覽器保持 Hold，僅作安全風險與資料來源合規提醒。
- 對即時 3D 重建保持遠期觀察，不列入 Taiwan Jackpot Genius MVP / v1.0。

## 4. Radar Items

| Item | Category | Ring | TJG Relevance | Required Action |
| --- | --- | --- | --- | --- |
| CodeGraph-style repository knowledge graph | Coding Agent Infrastructure | Priority Trial | 可降低大型 monorepo 中 Agent 檢索與 token 成本，且官方已明確支援 Codex。 | 使用 `docs/codegraph-codex-workflow.md` 作為導入 gate；先做本地 proof-of-concept，評估 module graph、API graph、test impact。 |
| Headroom context compression layer | Agent Context Infrastructure | Priority PoC | 可壓縮 logs、tool outputs、RAG chunks、files、API responses、conversation history，適合長時間 Codex 任務與成本控制。 | 使用 `docs/agent/headroom-context-compression-layer.md` 作為 PoC gate；先做 Windows proxy / MCP / SDK / large JSON benchmark，不直接設為預設工具。 |
| Managed Dreaming / Memory Store | Agent Memory Infrastructure | Hold | Dreaming-style consolidation 對長期 Agent productivity 有價值，但 external memory store 涉及 retention、privacy、cost、cross-project leakage。 | 採用 repo-local Markdown Memory Layer；外部 managed memory store 不啟用，除非完成 API、retention、privacy、export/delete、cost 與 rollback review。 |
| Skill economy and skill registry discipline | Agent Methodology | Adopt | 已符合本專案 Global / Project / Task skills 架構。 | 持續使用 `docs/skill-registry.md` 與 `.agents/skills`，只把成熟 workflow 轉成 skills。 |
| OpenHuman / desktop AI assistant memory layer | Agent Infrastructure | Personal Assess | 可能幫助個人知識庫、開發者 context assistant、技術文章與文件整理，但有隱私風險。 | 僅允許個人非敏感 sandbox 評估；不列為團隊標準工具；不得讀取正式資料、會員資料、secrets、production context 或 authenticated browser session。 |
| CLI-Anything / GUI-to-CLI generation | Agent Operable Tooling | Candidate | 可將 GUI / desktop / document / creative tools 轉成 Agent 可操作 CLI，降低 screenshot / OCR / click brittleness。 | 使用 `docs/agent-operable-tool-layer.md` 作為候選治理；不允許自動安裝未知 CLI-Hub package。 |
| Cloak Browser-style anti-detection browser | Browser Automation | Hold | 反檢測與繞驗證能力有合規與平台條款風險。 | 不作為資料匯入或瀏覽自動化預設工具；僅列入 security risk radar。 |
| LLaVA-Map real-time 3D reconstruction | Multimodal / 3D | Assess | 與彩券分析產品無直接 MVP 關係，但代表 spatial AI 方向。 | 不納入 WBS；只保留為長期技術觀察。 |
| AI Agent industry reports | Market / Strategy | Assess | 可用於 Agent productivity 與企業治理趨勢判斷。 | 只抽取治理、skill management、enterprise adoption 方法，不直接改產品範圍。 |
| Humanoid robotics market report | Market / Strategy | Hold | 與本產品短中期無直接關係。 | 不納入 WBS 或技術棧。 |

## 5. Adoption Priority Overlay

Notion「對 Taiwan Jackpot Genius 的導入優先級」補充後，本 radar 的導入排序如下：

| Priority | Tool | Decision |
| --- | --- | --- |
| A | CodeGraph | Milestone 1 Project Foundation 後優先試行；先完成 version、telemetry、MCP、安全審查與本地 POC。 |
| A | Headroom | 優先 PoC；先完成 source/license/version、telemetry/cache、Windows reliability、benchmark、rollback，不做 production default。 |
| B | CLI-Anything | v1.0 之後小規模 sandbox；只用於報表、PDF、圖表素材、agent-native internal tooling 等非敏感開發支援。 |
| Hold | Managed Dreaming / Memory Store | 先採 repo-local Markdown memory；外部 managed memory store 需等待 privacy、retention、cost 與 rollback review。 |
| Personal Assess | OpenHuman | 個人環境可試；不接正式資料、secrets、會員資料或 production context；不列為團隊標準工具。 |

Canonical priority matrix:

- `docs/agent-tool-adoption-priority.md`

## 6. TJG Methodology Updates

### 6.1 Repository Knowledge Graph Direction

CodeGraph 類工具的核心啟發是：Agent 不應永遠靠全文搜尋與大量讀檔理解 repo。Taiwan Jackpot Genius 可以逐步建立 repo-aware context：

- module map：API、domain、fixtures、tests、shared contracts、docs 的關係。
- API route graph：FastAPI route、Pydantic schema、shared TypeScript schema、API contract 的對應。
- data lineage graph：fixture、importer、domain validation、stats、recommendation 的資料流。
- skill gate graph：任務類型與 `.agents/skills` 的對應。

Trial acceptance：

- 必須本地執行。
- 不上傳 repo、secrets 或 private docs。
- telemetry 必須關閉或完成明確審核。
- `.codegraph/` 必須保持 untracked。
- 能用實際任務降低檔案搜索量或 token 消耗。
- 不取代 `rg`、測試與人工 review，只作為導航輔助。

Current TJG action:

- 建立 `docs/codegraph-codex-workflow.md`。
- 將 `codegraph-codex-workflow` 登錄為 active workflow document。
- 將具體 `codegraph-tooling` 登錄為 candidate capability，需完成版本鎖定、telemetry、MCP config 與本地 POC 後才能提升為 active tooling。

### 6.2 Skill Library Discipline

第 115 期提到的 Agent 生態、Skill 經濟與企業級治理，和本專案現有架構一致。TJG 的結論：

- Adopt：保留 Global Skills 的精簡 protocol。
- Adopt：Project Skills 只放和本專案 workflow 強相關的能力。
- Adopt：Task Skills 必須來自重複、穩定、已驗證的實作經驗。
- Hold：為追求數量而安裝大量泛用 skills。

新增 skill 前需回答：

1. 這個 workflow 是否已在 TJG 重複至少兩次？
2. 是否有清楚 trigger、禁止事項與驗收方式？
3. 是否需要 script？若需要，是否已通過 supply-chain review？
4. 是否能降低未來錯誤率，而不只是增加上下文負擔？

### 6.3 GUI-to-CLI as Future Agent Productivity Layer

GUI-to-CLI 的方法值得追蹤，原因是 Agent 控制穩定 CLI 通常比截圖、OCR、點擊座標更可測。對 TJG 的可能應用：

- Figma / design review workflow 的可重複命令化。
- Data visualization 或 chart QA 的批次驗證。
- Browser regression tasks 的可腳本化。
- Local admin tool 或 import-review tool 的 command interface。

但導入前需要：

- license review。
- executable script review。
- no-secret access test。
- minimal local POC。
- rollback and uninstall plan。

Current TJG action:

- 建立 `docs/agent-operable-tool-layer.md`。
- 將 `agent-operable-tool-layer` 登錄為 active governance document。
- 將具體 `cli-anything-tooling` 登錄為 candidate capability。
- 優先評估低風險開發輔助：PDF 報告、圖表截圖、release note formatting、demo assets。

### 6.4 Desktop Memory Agents

OpenHuman / 桌面助理與 memory layer 的方向值得個人環境評估，但本專案預設不將它列為團隊標準工具，也不允許它們讀取：

- `.env`
- tokens / credentials
- browser session cookies
- member data
- production database dumps
- private source documents not explicitly approved

任何 desktop memory agent 都只能在明確 sandbox 與非敏感資料環境中試驗。若未來要從 Personal Assess 提升為 project candidate，需先更新 `docs/agent-tool-adoption-priority.md`、`docs/skill-registry.md` 與 security review。

### 6.5 Browser Anti-detection Risk

Cloak Browser 類工具顯示 browser automation 正在走向更底層的反檢測能力。對 TJG 的方法論結論是 Hold：

- 不用於官方彩券資料抓取，除非資料來源條款、robots、授權與安全 review 明確允許。
- 不用於繞過 Cloudflare、CAPTCHA、登入限制或平台風控。
- 資料匯入應優先使用官方可下載資料、手動匯入或合法 API。
- Browser automation 僅用於本地 UI QA、公開頁驗證或已授權測試。

### 6.6 Context Compression and Headroom Direction

Headroom 的核心啟發是：Agent 長時間工作時，很多 token 來自重複 logs、tool metadata、JSON schema、RAG chunks、file reads 與 conversation history。對 TJG 的方法論結論：

- Adopt：context budget policy。
- Adopt：token-cost benchmark discipline。
- Trial：Headroom proxy / SDK / MCP as local PoC candidate。
- Hold：production runtime compression until benchmark and security review pass。

Current TJG action:

- 建立 `docs/agent/headroom-context-compression-layer.md`。
- 建立 `docs/engineering/token-cost-benchmark.md`。
- 建立 repo-local skills：`tjg-context-budget`、`tjg-headroom-evaluation`、`tjg-token-cost-benchmark`。
- 將 `headroom-tooling` 登錄為 candidate capability。

PoC constraints:

- 不壓縮 legal、privacy、responsible-gaming、security、auth、RBAC、raw lottery source data、secrets、member data、production data。
- 不直接使用 remote install scripts。
- 不允許 `headroom learn` 自動改寫 governance files。
- Windows 上必測 path with spaces、大 JSON、MCP stdio、proxy routing、timeout、retrieve。
- 外部 savings claims 只能作為 hypothesis；採用前需有 TJG benchmark。

## 7. Impact on WBS

| WBS | Impact |
| --- | --- |
| WBS-00 | 補強 Agent Foundation 的 tech radar intake。 |
| WBS-03 | official import pipeline 需避免反檢測瀏覽器作為預設資料來源策略。 |
| WBS-06 | GUI-to-CLI / browser automation 可作為未來 frontend QA 降本方向。 |
| WBS-08 | external agent tools、browser tools、repo indexing tools 需走 supply-chain review。 |
| WBS-14 | repo knowledge graph 與 context compression benchmark 可成為測試覆蓋、route mapping、regression selection、長 logs 處理與非功能測試輔助。 |
| WBS-16 | 技術雷達文件需作為長期方法論與決策記錄的一部分。 |

## 8. Candidate Follow-up Tasks

| ID | Task | Priority | Notes |
| --- | --- | --- | --- |
| RADAR-001 | 建立 `docs/tech-radar/` 索引文件。 | Medium | 當累積第二份 radar note 後再做。 |
| RADAR-002 | 評估 repo knowledge graph POC。 | Medium | 僅本地、只讀、不可上傳 repo。 |
| RADAR-003 | 補強 external agent tool review template。 | High | 可接 EPIC-021 security hardening。 |
| RADAR-004 | 定義 browser automation allowed / denied use policy。 | High | 對資料匯入與 UI QA 都有價值。 |
| RADAR-005 | 研究 GUI-to-CLI 對 frontend QA 的可用性。 | Low | 等 apps/web scaffold 後再評估。 |
| RADAR-006 | 執行 CodeGraph priority trial。 | High | 依 `docs/codegraph-codex-workflow.md`，先完成 source/license/version/telemetry/MCP review。 |
| RADAR-007 | 建立 CLI-Anything Agent 可操作工具層候選。 | High | 依 `docs/agent-operable-tool-layer.md`，先完成 registry、script、sandbox、artifact、rollback review。 |
| RADAR-008 | 建立 Agent tool adoption priority matrix。 | Done | 已建立 `docs/agent-tool-adoption-priority.md`，並同步 CodeGraph A 級、CLI-Anything B 級、OpenHuman Personal Assess。 |
| RADAR-009 | 建立 Headroom context compression PoC governance。 | Done | 已建立 Headroom governance doc、token benchmark doc、3 個 repo-local skills、registry 與 security gate；未安裝 tooling。 |
| RADAR-010 | 建立 Codex Agent Memory Layer。 | Done | 已建立 `docs/agent/memory-layer.md` 與 `.agents/memory/`；managed Dreaming / external memory store 維持 Hold。 |

## 9. Source

- Notion source：GitHub 一週熱點第 115 期技術簡報：桌面 AI 助理、編程 Agent 強化與實時 3D 重建新進展，`https://app.notion.com/p/359baa9ca5ec804a90fae7749a5232b0`
- Notion source：CodeGraph：高度建議納入 Codex 開發工作流，`https://app.notion.com/p/37dbaa9ca5ec802da4d4fa8bfaa30eca`
- Notion source：CLI-Anything：適合列為「Agent 可操作工具層」候選，`https://app.notion.com/p/37dbaa9ca5ec80bfae5bd1e7e470bd3f`
- Notion source：對 Taiwan Jackpot Genius 的導入優先級，`https://app.notion.com/p/Taiwan-Jackpot-Genius-37ebaa9ca5ec80a2b6ddfac6c1887309`
- Notion source：GitHub 上的 Project Headroom，`https://app.notion.com/p/GitHub-Project-Headroom-37ebaa9ca5ec802dbd80ff3d9e99ac31`
- Official CodeGraph repository：`https://github.com/colbymchenry/codegraph`
- Official Headroom repository：`https://github.com/chopratejas/headroom`
- Official Headroom package：`https://pypi.org/project/headroom-ai/`
- Anthropic Dreams documentation：`https://platform.claude.com/docs/en/managed-agents/dreams`
- Official CLI-Anything repository：`https://github.com/HKUDS/CLI-Anything`
- Fetched through Notion connector and checked with official sources on 2026-06-14 Asia/Taipei.

## 10. Current Decision

This radar is accepted as methodology input, not automatic tool adoption. The only immediate project changes are documentation, Agent methodology alignment, priority-matrix routing, and security review awareness.
