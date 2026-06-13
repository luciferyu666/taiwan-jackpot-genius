# Agent Operable Tool Layer

版本：v0.1
狀態：Active candidate layer
最後更新：2026-06-13

## 1. 目的

本文件將 Notion「CLI-Anything：適合列為 Agent 可操作工具層候選」落地為 Taiwan Jackpot Genius 的 Agent tooling governance。它定義「Agent 可操作工具層」的定位、CLI-Anything 的候選狀態、可用場景、安全邊界與 trial gate。

本文件不是安裝指令，也不是允許 Codex 自動安裝 CLI-Hub package。任何外部 CLI、skill、harness、desktop automation 或 generated command interface 在使用前都必須通過本文件與 `docs/security-review-checklist.md`。

導入優先級以 `docs/agent-tool-adoption-priority.md` 為準：CLI-Anything 是 B 級 sandbox candidate，建議 v1.0 之後或 frontend/report workflows 穩定後再試行；不得作為 MVP blocker，也不得用於 production、member、admin、secrets 或 external publishing flows。

## 2. Layer Definition

Agent 可操作工具層的目標是把原本需要 GUI、截圖、OCR、滑鼠座標或人工操作的軟體能力，轉成 Agent 可以穩定呼叫的結構化 CLI / command interface。

設計方向：

- Prefer structured commands over screenshots.
- Prefer explicit state over pixel guessing.
- Prefer deterministic feedback over coordinate clicks.
- Prefer reviewed harnesses over ad hoc desktop automation.
- Prefer scoped, reversible operations over open-ended Agent control.

## 3. Candidate: CLI-Anything

| Field | Value |
| --- | --- |
| Candidate ID | `cli-anything-tool-layer` |
| Status | Candidate |
| Priority | B-level sandbox trial |
| Source | `https://github.com/HKUDS/CLI-Anything` |
| Hub | `https://clianything.cc/` |
| License | Apache-2.0, per official GitHub repository. |
| Claimed agent support | Codex, Claude Code, OpenCode, Hermes, Reasonix, GitHub Copilot CLI, and others. |
| Core capability | Generate or install agent-native CLI harnesses for existing software. |
| Primary risk | External executable scripts, third-party CLI packages, desktop software control, file/network side effects. |

## 4. Source Review

| Source | Finding | TJG Decision |
| --- | --- | --- |
| Notion CLI-Anything recommendation | CLI-Anything is recommended as candidate for Agent 可操作工具層; priority uses are development support, report export, chart screenshots, release notes, demo assets, LibreOffice automation. | Accept as candidate layer input. |
| Official GitHub README | CLI-Anything provides CLI-Hub package manager and a 7-phase harness generator; official docs mention Codex skill installation and generated Python harness format. | Candidate only; no installation until safety gates pass. |
| CLI-Hub site | Registry lets agents discover, inspect, install, update, uninstall, and launch CLI tools. | High supply-chain risk; default is no autonomous install. |
| arXiv paper | Argues GUI agents are brittle because of screenshots, UI location, mouse clicks, timing, and coordinate dependency; proposes structured commands, explicit state, deterministic feedback. | Methodology accepted. Tooling remains gated. |

## 5. TJG Use Cases

Priority candidate use cases are development and delivery support, not core lottery product behavior.

| Use Case | Status | Notes |
| --- | --- | --- |
| Generate PDF release or analysis reports through LibreOffice CLI | Candidate | Useful for WBS-16 docs and release packaging. |
| Export chart screenshots for frontend QA or product docs | Candidate | Wait until `apps/web` exists and chart flows are stable. |
| Generate demo assets or design review artifacts | Candidate | Needs output review and no external publishing by default. |
| Automate release note document formatting | Candidate | Must preserve source trace and human review. |
| Operate creative tools such as Blender, GIMP, Inkscape | Low-priority candidate | Not directly relevant to MVP. |
| Operate browser automation CLIs | Restricted candidate | Must not bypass platform rules, CAPTCHA, Cloudflare, auth, or source terms. |
| Operate admin, member, production, or financial workflows | Hold | Too high risk without dedicated authorization, audit, and sandboxing. |

## 6. Prohibited Defaults

- Do not let Codex auto-install unknown CLI-Hub packages.
- Do not install CLI-Anything global skills or Codex skills without source, version, script, and rollback review.
- Do not run generated harnesses against production data, member data, secrets, real browser sessions, or admin systems.
- Do not use CLI-Anything to bypass GUI permission prompts, website protection, CAPTCHA, Cloudflare, platform rate limits, or source terms.
- Do not commit generated harnesses, local registries, caches, binary outputs, PDFs, screenshots, videos, or desktop app state unless the task explicitly approves the artifact and review is complete.
- Do not use a generated CLI as final verification without checking produced artifacts.

## 7. Installation / Trial Gate

CLI-Anything or a CLI-Hub package may not be installed, generated, or launched until all gates below are complete:

| Gate | Requirement |
| --- | --- |
| Source | Confirm official repository, package, skill, or CLI-Hub entry. |
| License | Confirm upstream license and target software license. |
| Version | Pin exact CLI-Anything version, commit, package version, or registry entry. |
| Script review | Review installer, generated harness, and wrapper commands before execution. |
| Scope | Define allowed filesystem paths, network access, target app, input, and output. |
| Secrets | Confirm `.env`, credentials, browser sessions, member data, and production dumps are inaccessible. |
| Sandbox | Prefer local sandbox or disposable workspace. |
| Git hygiene | Ignore local CLI-Hub / CLI-Anything state and generated outputs unless explicitly reviewed. |
| Artifact review | Inspect output files before use or publication. |
| Rollback | Confirm uninstall, cleanup, and generated-file removal path. |
| Evaluation | Record whether the CLI reduced brittle GUI work or created maintenance risk. |

## 8. Candidate Evaluation Plan

Start with non-sensitive local tasks:

| Trial | Success Criteria |
| --- | --- |
| LibreOffice report export sandbox | Generate a local PDF from a non-sensitive markdown/doc source; inspect file; no external upload; no committed binary unless approved. |
| Chart screenshot export after frontend scaffold | Produce reproducible chart screenshot from local app; verify viewport and output; no external service. |
| Release note formatting | Convert repo-local markdown release notes into a reviewed document artifact. |
| Demo asset generation | Produce a disposable local artifact; confirm source, prompt, file paths, and cleanup. |

Promotion criteria:

- At least two successful low-risk TJG tasks.
- Clear install and uninstall path.
- Known package/version provenance.
- No unexpected files, network calls, or permission prompts.
- Generated outputs are reproducible enough for review.
- Security review finds no high-severity unresolved issue.

## 9. Governance Mapping

| Governance Area | Mapping |
| --- | --- |
| Skill Registry | `cli-anything-tool-layer` remains candidate until trial passes. |
| Security Review | External scripts, CLI-Hub packages, desktop tools, generated harnesses, browser tools all trigger review. |
| Tech Radar | GUI-to-CLI / CLI-Anything moves from generic Assess to named Candidate. |
| WBS / Epic | `EPIC-023 Agent Operable Tool Layer` tracks candidate layer work. |
| Release Check | Docs-only changes still run full `scripts/codex-check.ps1 -SkipInstall`. Tool activation requires additional artifact and rollback evidence. |

## 10. Source

- Notion source：CLI-Anything：適合列為「Agent 可操作工具層」候選，`https://app.notion.com/p/37dbaa9ca5ec80bfae5bd1e7e470bd3f`
- Official repository：`https://github.com/HKUDS/CLI-Anything`
- CLI-Hub：`https://clianything.cc/`
- arXiv：`https://arxiv.org/abs/2606.03854`
- Fetched / checked on 2026-06-13 Asia/Taipei.
