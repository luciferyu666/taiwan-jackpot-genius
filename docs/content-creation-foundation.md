# Codex AI Agent Content Creation Foundation

版本：v0.1
狀態：Draft
最後更新：2026-06-12

## 1. 目的

本文件定義 Taiwan Jackpot Genius 的 Content Intelligence Layer。此層級建立在 `docs/agent-foundation-layer.md`、`docs/core-skills-foundation.md` 與 `docs/frontend-design-foundation.md` 之上，用來讓 Codex AI Agent 具備從內容構思、視覺設計、資訊可視化、格式轉換、出版級翻譯到多平台發布的完整工作流。

此文件目前是專案級 content-to-publishing operating protocol，不代表任何外部發布平台、社群帳號、API、授權或第三方 skill 已經安裝或啟用。實際發布前必須完成平台權限、品牌審核、內容審核、法務/合規審核與人工確認。

## 2. Content Intelligence Layer

| Capability | Role | Status | Primary Output |
| --- | --- | --- | --- |
| Cover Image Skill | 封面圖設計 protocol | Adopted as content protocol | 封面圖 brief、生成提示、版型規格、審核清單 |
| Information Graphic Skill | 資訊可視化 protocol | Adopted as content protocol | 圖解架構、diagram spec、圖表文案 |
| Xiao Image Skill | 社群圖卡與小紅書輪播 protocol | Adopted as content protocol | 1-10 張輪播圖卡、社群摘要、CTA |
| Markdown2HTML | 技術內容排版 protocol | Adopted as content protocol | HTML、程式碼高亮、表格、參考資料區 |
| Publishing Translation System | 出版級翻譯 protocol | Adopted as content protocol | Analysis → Translation → Review → Polishing |
| One-Click Publishing System | 多平台發布 protocol | Planned with approvals | 發布包、平台格式、發布 checklist |

## 3. Cover Image Skill

Cover Image Skill 用於建立穩定、可重複且符合品牌方向的封面圖生成流程。

### 3.1 五維控制系統

| Dimension | Control Questions |
| --- | --- |
| Composition | 主視覺在何處？文字與圖像如何分層？是否符合平台裁切比例？ |
| Color Tone | 是否符合品牌、主題情緒與可讀性？是否避免過度單一或廉價漸層？ |
| Rendering | 寫實、插畫、3D、資料視覺、雜誌風或科技風是否合理？ |
| Typography | 標題、次標、署名、日期是否有清楚層級與足夠對比？ |
| Emotion | 情緒是可信、專業、緊迫、溫暖、理性還是啟發？是否符合內容目的？ |

### 3.2 封面輸出要求

每次封面產出前需先建立 cover brief：

- Topic：主題與單一句子摘要。
- Audience：讀者群。
- Platform：發布平台與尺寸。
- Visual direction：風格、色彩、構圖、主視覺。
- Typography：標題字數、字重、排版。
- Brand constraints：品牌色、禁用元素、語氣。
- Compliance constraints：不得誇大、不得暗示保證收益或中獎。

## 4. Information Graphic Skill

Information Graphic Skill 用於把複雜內容轉成高可讀、可分享的視覺結構。

### 4.1 支援圖解類型

| Diagram Type | Best For |
| --- | --- |
| Fishbone Diagram | 根因分析、風險來源、品質問題。 |
| Funnel Diagram | 轉換流程、漏斗分析、使用者流失。 |
| Pyramid Diagram | 層級、策略分層、價值主張。 |
| Flow Diagram | 流程、系統步驟、資料流。 |
| Comparison Matrix | 方案比較、功能對照、決策評估。 |
| Timeline | Roadmap、歷史演進、版本節奏。 |
| Decision Tree | 規則判斷、分支流程、選擇建議。 |

### 4.2 智能選型流程

1. Extract claims：萃取主要論點與支撐證據。
2. Identify structure：判斷是因果、流程、比較、時間、分層或決策。
3. Select diagram：選擇最能降低認知負荷的圖解類型。
4. Draft labels：將文案壓縮成圖上可讀文字。
5. Validate hierarchy：確認主標、分支、註解與來源關係。
6. Produce spec：輸出 diagram spec，供 Figma、HTML、SVG 或簡報使用。

## 5. Xiao Image Skill

Xiao Image Skill 用於將長內容重組為小紅書與社群平台適用的圖卡或輪播。

### 5.1 輪播結構

建議 1-10 張卡片：

1. Hook cover：明確主題與吸引點。
2. Problem：使用者痛點或背景。
3. Insight：核心觀點。
4. Breakdown：步驟、框架或比較。
5. Example：具體案例。
6. Checklist：可執行清單。
7. Mistakes：常見錯誤。
8. Summary：重點回顧。
9. CTA：下一步行動。
10. Source / disclaimer：來源或風險聲明，視平台與內容需要。

### 5.2 支援風格

- 卡通風：適合輕量教育與入門內容。
- 極簡風：適合專業摘要與知識型內容。
- 商業風：適合 B2B、SaaS、產品發布。
- 雜誌風：適合品牌故事與深度文章。
- 教學風：適合 step-by-step tutorial。
- 科技風：適合 AI、工程、資料分析與工具介紹。

### 5.3 社群合規

- 不為了點擊率製造誤導標題。
- 不誇大彩券、財務、健康或投資結果。
- 不未授權使用第三方圖片、商標或人物肖像。
- 平台發布前需保留人工審核點。

## 6. Markdown2HTML

Markdown2HTML 用於將技術內容與知識內容轉為高品質可發布 HTML。

### 6.1 排版能力

- Markdown 轉 HTML。
- 程式碼高亮。
- 數學公式渲染。
- 引用格式優化。
- 表格美化。
- 圖文混排。
- 文末 references / sources 區塊。

### 6.2 輸出要求

每次轉換需保留：

- 原文 source path 或 URL。
- 生成時間與版本。
- 引用來源列表。
- 圖片 alt text。
- heading hierarchy。
- code language tags。
- responsive table strategy。

## 7. 出版級翻譯系統

出版級翻譯系統使用四階段流程，避免直譯造成語氣僵硬或技術含義失真。

### 7.1 四階段流程

| Stage | Goal | Output |
| --- | --- | --- |
| Analysis | 分析作者意圖、專業背景、技術深度、讀者定位。 | Translation brief |
| Translation | 完成語意等價轉換。 | Draft translation |
| Review | 檢查術語、邏輯、上下文、引用。 | Reviewed translation |
| Polishing | 依目標讀者調整語氣與閱讀節奏。 | Publication-ready text |

### 7.2 讀者定位

- 資深開發者：保留精確術語與技術細節。
- 產品經理：強調決策、風險、影響與流程。
- 創業者：強調商業意義與行動建議。
- 技術主管：強調架構、風險、成本與治理。
- 一般使用者：降低術語密度，保留準確性。

## 8. 一鍵發布系統

一鍵發布系統在本專案中先定義為 publish package protocol。實際自動發布需等待平台 API、帳號權限、審核流程與安全策略確認。

### 8.1 支援場景

- 微信公眾號。
- 微博。
- 小紅書。
- 部落格平台。
- 技術社群平台。
- 企業知識庫。

### 8.2 發布模式

| Mode | Output |
| --- | --- |
| Standard Article | 完整文章、HTML/Markdown、封面、摘要、SEO metadata、sources。 |
| Image Summary | 封面圖、摘要圖卡、短文案、CTA、hashtag、平台尺寸。 |
| Knowledge Base | 內部知識庫文章、tags、owner、更新日期、版本紀錄。 |

### 8.3 發布前 Gate

- Content Review：內容正確、完整、無誤導。
- Brand Review：符合品牌與語氣。
- Legal / Compliance Review：引用、授權、風險聲明、平台規範。
- Platform Fit：格式、尺寸、字數、hashtag、CTA 適配。
- Human Approval：外部平台發布前需人工確認。

## 9. Content-to-Publishing Pipeline

標準 pipeline：

1. Brief：定義目標、讀者、平台、語氣、輸出格式。
2. Draft：產生內容草稿。
3. Review：進行事實、結構、合規與品牌審查。
4. Visualize：建立封面或資訊圖。
5. Adapt：轉成平台格式、輪播、HTML 或社群短文。
6. Localize：需要時執行出版級翻譯。
7. Package：產生 publish package。
8. Approve：人工審核。
9. Publish：依平台工具或人工流程發布。
10. Retrospective：記錄表現、回饋與可抽取 Skill 的候選流程。

## 10. Activation Matrix

| Task | Cover Image | Information Graphic | Xiao Image | Markdown2HTML | Translation | Publishing |
| --- | --- | --- | --- | --- | --- | --- |
| Blog article | Recommended | Optional | Optional | Required | Optional | Package only |
| Technical tutorial | Optional | Recommended | Optional | Required | Optional | Package only |
| Social campaign | Required | Recommended | Required | Optional | Optional | Requires approval |
| Product update | Required | Optional | Recommended | Recommended | Optional | Requires approval |
| Knowledge base | Optional | Optional | Optional | Recommended | Optional | Internal approval |
| Localization | Optional | Optional | Optional | Optional | Required | Requires review |

## 11. Governance

- Content skills must not bypass copyright, platform terms, brand review, or human approval.
- External publishing requires explicit user authorization and connected platform tools.
- Generated visuals require source tracking, prompt/version tracking, and license awareness.
- Translation output must preserve meaning, sources, technical terms, and disclaimers.
- Any future installed content skill must be registered in `docs/agent-foundation-layer.md`.

## 12. Candidate Skills

| Candidate Skill | Trigger | Evidence Required |
| --- | --- | --- |
| `cover-image-brief` | Need a cover image for a content package | At least 2 approved cover workflows. |
| `information-graphic-planner` | Need a diagram from article or research | At least 2 diagram specs accepted. |
| `xiao-image-carousel` | Need social carousel from long-form content | At least 2 social packages reviewed. |
| `markdown-to-html-publisher` | Need styled HTML from Markdown | First HTML publishing workflow completed. |
| `publication-translation` | Need polished translation | At least 2 reviewed translation workflows. |
| `publish-package-builder` | Need multi-platform publish package | Platform requirements documented. |

## 13. Sources

- Project Agent Foundation Layer: `docs/agent-foundation-layer.md`
- Project Core Skills Foundation: `docs/core-skills-foundation.md`
- Project Frontend Design Foundation: `docs/frontend-design-foundation.md`
