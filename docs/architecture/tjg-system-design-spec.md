# Taiwan Jackpot Genius System Design Specification v0.1

Status: Proposed baseline
Last updated: 2026-06-17
Source: Notion `TJG System Design Specification v0.1`, `https://app.notion.com/p/382baa9ca5ec801cb6efe87c27f5c89d`
Owning ADR: `docs/adr/ADR-System-001-tjg-system-design-specification.md`

## 1. Purpose

This document records the proposed system design baseline for Taiwan Jackpot Genius (TJG).

It consolidates product positioning, lottery probability baselines, data import governance, AI recommendation integrity, ML backtesting discipline, Agent governance, security and privacy boundaries, and TDD verification expectations into one architecture-level reference.

This file is a proposed baseline, not an accepted final standard. It becomes an accepted system design only after the adoption gates in Section 12 are completed.

## 2. Product Positioning

TJG is a rational data-analysis and probability-audit platform for Taiwan lottery games.

TJG must not:

- sell lottery tickets;
- purchase tickets for users;
- redeem prizes;
- imply affiliation with Taiwan Lottery;
- guarantee winning;
- claim predictive certainty;
- promise investment return.

AI recommendations are statistical suggestions based on historical data, rule-based features, and model/versioned logic. Lottery draws remain random, and no recommendation can guarantee an outcome.

User-facing recommendation and model-result screens must include a non-guarantee disclaimer, responsible gaming reminder, age 18+ notice, and privacy controls when member data is involved.

## 3. Supported MVP Games

| Game | Code | Rule | Total jackpot combinations | Correct theoretical jackpot odds |
| --- | --- | --- | --- | --- |
| 大樂透 | `lotto649` | 1-49 choose 6 | 13,983,816 | about 1 / 13.98M |
| 威力彩 | `super-lotto638` | area 1: 1-38 choose 6; area 2: 1-8 choose 1 | 22,085,448 | about 1 / 22.09M |
| 今彩539 | `daily-cash` | 1-39 choose 5 | 575,757 | about 1 / 0.576M |

Calculation basis:

- 大樂透: `C(49, 6) = 13,983,816`.
- 威力彩: `C(38, 6) * 8 = 22,085,448`.
- 今彩539: `C(39, 5) = 575,757`.

Implementation rule:

- Game rules must live in backend configuration, database seed data, or shared typed config.
- UI components must not hard-code lottery rules.
- Tests must cover range validation, count validation, duplicate prevention, and prize/result-checking logic.

## 4. Target System Shape

```text
Next.js Web App
  -> FastAPI Backend
  -> Application Services
       - auth and member profile
       - lottery game rules
       - draw history and statistics
       - recommendations
       - result checking
       - backtesting
  -> Persistence
       - PostgreSQL
       - Redis for cache, rate limiting, and background state
  -> Data / ML Layer
       - official data import
       - feature engineering
       - walk-forward backtesting
       - model/version registry
  -> Agent Governance Layer
       - Memory
       - Skills
       - Tools
       - Agents
       - Projects
```

Current implementation status remains narrower than the target design. See `docs/99-project-state.md` and `docs/project-state/2026-06-17-progress-and-governance.md` for actual completed slices.

## 5. Data Import Governance

Official draw data must be treated as source-controlled evidence, not casual scrape input.

The canonical wording is:

```text
After the monthly official data update window, check Taiwan Lottery official downloadable draw-result data.
The importer must support the actual official format in use, with reviewed support for CSV, XLS, XLSX, or HTML-derived fallback only after source terms and parser behavior are documented.
All data enters staging first and must pass schema validation and data-quality checks before it can update canonical draw tables.
```

Do not write product or engineering documents that assume the source will always be CSV.

### 5.1 Import Flow

```text
official downloadable data
  -> source registry and terms review
  -> local raw-source capture
  -> staging import
  -> schema validation
  -> game-code normalization
  -> date normalization
  -> number range and duplicate validation
  -> draw uniqueness check
  -> idempotent upsert
  -> audit log and source hash
  -> canonical draw tables
  -> statistics / recommendation / backtesting / result checking
```

Remote download and scheduled sync are not enabled in the current repo. They require a separate WBS slice with source terms, rate limit, retry, checksum, rollback, and failure-notification review.

### 5.2 Raw Source Schema

Raw-source storage should preserve enough evidence to reconstruct the import:

| Field | Purpose |
| --- | --- |
| `source_name` | Official or reviewed source label |
| `source_url` | Source page or download URL |
| `source_file_name` | Local file or downloaded artifact name |
| `source_file_hash` | Hash of original artifact |
| `source_format` | CSV, XLS, XLSX, HTML-derived, or future reviewed format |
| `downloaded_at` | Timestamp if downloaded by the system |
| `imported_by` | Admin/system actor |
| `raw_payload_location` | Internal artifact path or object reference |
| `format_version` | Parser/format contract version |

Raw official source dumps must not be committed to the repository.

### 5.3 Canonical Draw Schema

Canonical draw records should normalize source-specific details:

| Field | Purpose |
| --- | --- |
| `game_code` | `lotto649`, `super-lotto638`, or `daily-cash` |
| `draw_no` | Official draw number |
| `draw_date` | Gregorian date |
| `sales_amount` | Optional official sales amount |
| `sales_count` | Optional official sales count |
| `total_prize` | Optional official prize total |
| `main_numbers` | Sorted validated main numbers |
| `special_number` | 大樂透 special number when present |
| `second_area_number` | 威力彩 second-area number when present |
| `source_file_hash` | Provenance link to raw artifact |
| `import_job_id` | Link to import execution |
| `imported_at` | Canonical import timestamp |

## 6. Recommendation Engine Integrity

The recommendation engine is an explainable statistical assistance feature, not a prediction engine.

Required strategies for baseline comparison:

- `uniform-random` baseline.
- `frequency-weighted`.
- `balanced-combination`.
- `collision-avoidance`.

Hard rule:

```text
No new recommendation strategy may become the default strategy unless it has passed walk-forward validation and has been compared against a uniform-random baseline.
```

Every recommendation record must persist:

- game code;
- chosen numbers;
- strategy;
- `model_version`;
- feature snapshot or enough audit metadata;
- created timestamp;
- user/member scope when authenticated;
- disclaimer acceptance state when required.

Recommendation-facing copy must state:

```text
Historical backtesting describes model behavior on past data only and does not predict future draws.
Recommendations are for data analysis and entertainment reference only and do not guarantee winning.
```

## 7. ML Backtesting Discipline

Backtesting must follow walk-forward evaluation.

Rules:

- Never train, score, or evaluate with future draw data.
- Always compare strategy output against `uniform-random`.
- Record model version, strategy version, training window, evaluation window, data version, and random seed when applicable.
- Report hit distribution and confidence intervals only as historical diagnostics.
- Do not use backtesting results as marketing proof of improved winning odds.

Future WBS slices should add:

- model version table;
- backtest run table;
- artifact storage;
- multi-game and multi-seed summaries;
- admin review UI;
- approval gate before default strategy changes.

## 8. Agent Governance Integration

TJG uses Agent methodology as governance, not as permission for uncontrolled automation.

| Method | Role in TJG |
| --- | --- |
| Memory Layer | Retrieve stable project and task decisions before skill/tool selection |
| Skills Layer | Apply narrow project-specific workflow gates |
| Tools Layer | Use reviewed tools only within documented boundaries |
| Agents Layer | Use role reviews and rubric judging for quality control |
| Projects Layer | Keep work tied to WBS, docs, tests, and release evidence |
| Strategy-First | Create strategy before broad or high-risk work |
| Goal-Oriented Agent Management | Define durable completion contract and stop conditions |
| Loop Engineering | Govern recurring loops with registry, safety policy, PoC evidence, and human approval |
| Rubric Judge | Evaluate evidence before accepting non-trivial work |

Loop Engineering is not permission to run unattended automation. All loop candidates remain governed by `docs/agent/loop-registry.md`, `docs/agent/loop-runbook.md`, and `docs/agent/loop-safety-policy.md`.

## 9. Context Compression and Headroom Boundary

Headroom-style context compression is an optional developer workflow PoC candidate only.

Allowed candidate use after review:

- compress generated logs;
- compress test output;
- compress large JSON/API responses;
- compress data-quality reports;
- compress ML/backtest reports for agent-readable summaries.

Forbidden default use:

- legal, privacy, responsible-gaming, auth, RBAC, security review, deployment approval, or destructive-operation text;
- production secrets, credentials, tokens, private keys, browser cookies, `.env`, production dumps, or member data;
- raw official lottery source data;
- official audit records where exact values must be preserved.

Headroom must not become a production runtime dependency unless a later WBS item explicitly approves it after benchmark, telemetry, storage, security, Windows reliability, and rollback review.

## 10. External Action Provider Boundary

Composio-class connector or action-provider tooling is not an active TJG dependency.

If evaluated later, the default boundary is:

- no direct production DB operations;
- no member PII access;
- no automatic external notifications;
- no automatic PR merge;
- no production deployment;
- no deletion of external resources;
- no bypass of platform permissions, login restrictions, or approval prompts.

Initial allowed evaluation scope, if separately approved:

- GitHub issue draft generation;
- PR summary draft;
- documentation sync draft;
- monitoring metadata summary.

Every external action provider must pass `docs/security-review-checklist.md` and be recorded in `docs/skill-registry.md` or the relevant tool registry before use.

## 11. Security, Privacy, and Compliance Baseline

Security-sensitive work must use `tjg-security-privacy-review`.

Baseline requirements:

- Own-user boundaries for member records.
- No full email address, password, token, private key, or sensitive identifier in logs.
- No unreviewed external scripts, skills, MCP servers, or connector actions.
- No production data access from candidate Agent tools.
- No automated public publishing or external notification without explicit authorization.
- Responsible-gaming and age 18+ notices preserved in user-facing flows.

Agentic AI risks include prompt injection, supply-chain vulnerabilities, sensitive information disclosure, insecure plugin/tool design, excessive agency, and overreliance. TJG mitigates these through allowlists, human approval gates, security review, non-production defaults, and traceable verification.

## 12. Adoption Gates Before Accepted

This specification must remain `Proposed baseline` until these gates are done:

- Correct jackpot probability display in any source spec or downstream document that still shows 大樂透 as about 1 / 1.4M or 威力彩 as about 1 / 2.2M.
- Replace any unqualified "official CSV" wording with "official downloadable data" or a format-versioned importer contract.
- Keep Headroom as PoC / optional developer workflow layer, not production runtime dependency.
- Keep Composio-class external action providers as not adopted; add hard no-production-write and no-PII-access rules before any evaluation.
- Confirm this document does not conflict with `AGENTS.md`, `docs/prd.md`, `docs/data/official-import-pipeline.md`, `docs/ml/backtesting-discipline.md`, or `docs/agent-tool-adoption-priority.md`.
- Run repository verification after the documentation landing change.

After these gates pass, update `ADR-System-001` from `Proposed` to `Accepted`.

## 13. Maintenance

Update this document when:

- WBS-03 official import pipeline becomes production-grade;
- WBS-09 recommendation/backtesting strategy changes;
- WBS-11 result checking gains persistence or APIs;
- security/privacy/auth boundaries change;
- external Agent tools move from candidate to approved PoC;
- Loop Engineering or Goal Mode governance changes;
- official lottery source format or source terms change.

Synchronization targets:

- `AGENTS.md` when mandatory workflow changes;
- `docs/99-project-state.md`;
- `docs/project-state/*.md`;
- `.agents/memory/project.md`;
- `docs/wbs-master-backlog.md` if new WBS work is created;
- relevant skills under `.agents/skills` only when a repeated verified workflow changes.

## 14. Sources

- Notion source: `TJG System Design Specification v0.1`, `https://app.notion.com/p/382baa9ca5ec801cb6efe87c27f5c89d`.
- Taiwan Lottery official draw-result data download page: `https://www.taiwanlottery.com/lotto/history/result_download/`.
- Taiwan Lottery manual match page for 大樂透: `https://www.taiwanlottery.com/lotto/manual_match/lotto649/`.
- Taiwan Lottery manual match page for 威力彩: `https://www.taiwanlottery.com/lotto/manual_match/super_lotto638/`.
- OWASP Top 10 for Large Language Model Applications: `https://owasp.org/www-project-top-10-for-large-language-model-applications/`.
- OpenAI Codex follow-goals use case: `https://developers.openai.com/codex/use-cases/follow-goals`.
