# Codex AI Agent Frontend Design Foundation

版本：v0.1
狀態：Draft
最後更新：2026-06-12

## 1. 目的

本文件定義 Taiwan Jackpot Genius 的 Frontend Intelligence Layer。此層級建立在 `docs/core-skills-foundation.md` 之上，用來讓 Codex AI Agent 在前端開發時不只產生可運作的 UI，而是產生具備品牌辨識度、資訊層級、可用性、可維護性與產品質感的介面。

本文件目前是專案級設計 operating protocol，不代表外部 Anthropic `frontend-design` skill 已被直接安裝到本專案。若未來要安裝或改寫為正式 Codex Skill，需遵守 `docs/agent-foundation-layer.md` 的來源、安全、版本與評估流程。

## 2. Frontend Intelligence Layer

| Layer | Capability | Source | Status |
| --- | --- | --- | --- |
| Frontend Design | Distinctive visual direction, typography, layout, critique loop | Anthropic public `frontend-design` skill reference | Adopted as design protocol |
| UIUX Pro Max | Design director review, industry rules, design system, anti-pattern detection | Project-defined protocol | Adopted as design protocol |
| Design QA | Browser verification, responsive checks, accessibility checks, visual regression notes | Project workflow | Required for frontend delivery |

## 3. Frontend Design

Frontend Design 是本專案避免 generic AI aesthetics 的主要設計 protocol。它要求前端設計先建立明確的視覺方向，再進入實作。

### 3.1 核心能力

- 建立具辨識度的視覺風格。
- 建立 typography hierarchy。
- 管理留白、版面節奏、視覺重心與空間感。
- 避免制式化卡片堆疊、無理由漸層與模板化 hero。
- 讓 UI 選擇來自產品定位、內容性質與使用者任務。
- 在實作前先形成 design plan，實作後再進行 self-critique。

### 3.2 設計流程

每個重要前端頁面或 workflow 需遵守：

1. Ground the subject：先定義產品主題、主要使用者、頁面單一任務。
2. Design direction：建立色彩、字體、layout、signature element。
3. Anti-template review：檢查是否落入常見 AI 樣板風格。
4. Implementation：依照確認後的 design plan 實作。
5. Visual verification：使用 browser/screenshot 驗證 desktop 與 mobile。
6. Critique again：檢查資訊層級、互動狀態、空狀態、錯誤狀態與可及性。

### 3.3 Taiwan Jackpot Genius 設計方向

本產品是臺灣彩券資料分析與 AI 輔助推薦工具，應避免賭博刺激感與誇大中獎暗示。

建議方向：

- 視覺語氣：可信、清楚、理性、資料導向。
- 資訊密度：高於行銷頁，但低於純內部營運後台。
- 內容重點：開獎資料、趨勢、推薦理由、風險聲明。
- 視覺元素：號碼球、資料表、趨勢圖、期別節奏、台灣電腦型彩券語境。
- 禁止方向：必中感、賭場感、過度金色財富暗示、投資報酬感。

## 4. UIUX Pro Max

UIUX Pro Max 是產品設計總監 protocol，負責從商業、產業、使用者體驗與 design system 角度審查方案。

### 4.1 行業規則引擎

| Industry | Design Priority | Applies To Taiwan Jackpot Genius |
| --- | --- | --- |
| Financial-like data product | Trust, clarity, risk reduction, readable numbers | Yes |
| SaaS / analytical tool | Task efficiency, information density, scanability | Yes |
| Consumer entertainment | Low friction, visual engagement, approachable entry | Limited |
| E-commerce conversion | CTA clarity, funnel reduction | Limited; avoid purchase framing |
| Medical / accessibility-heavy | High readability, low cognitive burden | Accessibility principles apply |

### 4.2 Design System

前端 scaffold 後需逐步建立：

- Typography System：display、body、data、caption、button labels。
- Color System：brand colors、semantic colors、chart colors、risk/disclaimer colors。
- Component Library：buttons、inputs、tabs、tables、cards、draw-number chips、recommendation panels。
- Layout Rules：page grid、toolbar density、dashboard spacing、mobile stacking。
- Interaction Rules：loading、empty、error、disabled、hover、focus、reduced motion。
- Motion Guidelines：只使用有助於理解狀態或資料變化的 motion。

### 4.3 UI / UX Anti-Patterns

主動避免：

- 所有內容都包成同款 card。
- 滿版單一色系或無理由漸層。
- 過度圓角、過度陰影、過度玻璃擬態。
- 沒有資訊層級的 dashboard。
- CTA 過多或語意不一致。
- 資料表與圖表沒有單位、日期範圍、資料來源。
- 推薦結果缺少風險聲明。
- 動畫只為裝飾，沒有狀態或理解價值。
- 手機版文字溢出、按鈕擠壓、表格不可讀。

## 5. Frontend Design Gates

任何 UI 或前端 workflow 交付前需通過以下 gates：

| Gate | Check |
| --- | --- |
| Product fit | 是否符合產品定位與使用者角色。 |
| Visual direction | 是否有明確色彩、字體、layout 與 signature element。 |
| Design system fit | 是否使用或推進一致元件規格。 |
| Usability | 是否能掃描、比較、理解與操作。 |
| Accessibility | 是否有焦點狀態、可讀對比、鍵盤與 reduced motion 考量。 |
| Responsive | Desktop / tablet / mobile 是否不重疊、不溢出。 |
| Compliance | 是否避免保證中獎、投資報酬或官方背書暗示。 |
| Verification | 是否經 browser 或 screenshot 驗證。 |

## 6. Activation Matrix

| Task | Frontend Design | UIUX Pro Max | Design QA |
| --- | --- | --- | --- |
| New page | Required | Required | Required |
| Redesign existing page | Required | Required | Required |
| Dashboard / analytics | Required | Required | Required |
| Form / auth flow | Recommended | Required | Required |
| Component refactor | Recommended | Recommended | Required when visual behavior changes |
| Copy-only UI text | Optional | Recommended | Optional |

## 7. Skill Governance

- `frontend-design` is treated as an external reference until explicitly installed and reviewed.
- `uiux-pro-max` is a project-defined protocol, not an external installed skill.
- Any future install of an external frontend design skill must record source, license, version, safety review, evaluation result, and review date.
- Any custom design skill extracted from this protocol must follow Skill Creator validation and evaluation.

## 8. Candidate Skills

| Candidate Skill | Trigger | Evidence Required |
| --- | --- | --- |
| `frontend-design-direction` | New product page or major redesign | At least 2 successful frontend design slices. |
| `uiux-pro-max-review` | UI design review, usability review, dashboard review | At least 2 review cycles with tracked findings. |
| `design-system-governance` | Shared component or token work | First frontend design system scaffold exists. |

## 9. Sources

- Anthropic Frontend Design Skill: https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md
- Project Agent Foundation Layer: `docs/agent-foundation-layer.md`
- Project Core Skills Foundation: `docs/core-skills-foundation.md`
