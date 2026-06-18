# Eight Core AI Productivity Skills Radar

Status: Radar / governance intake only
Last updated: 2026-06-19
Source title: `提升頂級 AI 生產力的八大核心技能（Skill）簡報 (1)`

## 1. Purpose

This document records eight AI productivity skill categories as a Taiwan
Jackpot Genius tech-radar item.

It is not an installation plan. It does not make any external skill active in
this repo. It does not change the current engineering mainline, production
workflow, CI, automation, or application runtime.

## 2. Naming Corrections

| Source wording | Corrected / governed wording | Note |
| --- | --- | --- |
| `Superpers` | `Superpowers` | Treat as a Superpowers-style TDD workflow reference. |
| `GS Tech` | `GStack` | Treat as GStack / GSTACK-style multi-role review. |
| `Brilliant Design` | `Frontend Design` / `frontend-design` skill | Map to frontend design quality and anti-generic-UI discipline. |
| `Cloud Code` | likely `Claude Code` | Use `Claude Code` unless a future source proves a different product name. |

## 3. Radar Summary

| Category | TJG interpretation | Current decision | Installation state |
| --- | --- | --- | --- |
| Skill Creator | Convert repeated, verified workflows into scoped skills. | Adopt as governance practice. | No external install. Existing local/system capability only. |
| Skill Discovery / Search | Search for existing skills before building new capabilities. | Watch / governed discovery. | No external install or marketplace auto-install. |
| Superpowers-style TDD workflow | Red -> Green -> Refactor, failing tests first, plan and review gates. | Trial as methodology inspiration. | No external install. Existing `tjg-api-tdd` and core skills cover current need. |
| GStack-style multi-role review | Role lenses such as CEO, product, engineer, QA, security, release. | Trial as review framework inspiration. | No external install. Existing Jstack/review gates cover current need. |
| Frontend Design | High-quality UI direction, layout discipline, anti-generic AI aesthetics. | Trial as design inspiration. | No external install. Existing `tjg-frontend-design-system` is active. |
| UIUX Pro Max | Design-director review for industry fit, usability, hierarchy, and design-system consistency. | Watch. | No external install. Extract only project-specific principles when needed. |
| Baoyu content/visual skills | Content, cover image, information graphics, Markdown packaging, social-card workflows. | Watch. | No external install; external publishing remains blocked by default. |
| NotebookLM-style knowledge workflow | Source-grounded knowledge synthesis, notes-to-briefs, research packs, and memory-friendly source organization. | Watch. | No external integration; no private data upload. |

## 4. Category Notes

### 4.1 Skill Creator

TJG should keep Skill Creator as a governed internal practice:

- Capture repeated workflow only after it is proven.
- Prefer Memory first, Skill second.
- Require a clear trigger, scope, non-goals, safety boundaries, and validation.
- Do not package one-off notes as permanent skills.

Recommended TJG use:

- Convert stable lottery-domain, API TDD, release, data import, and frontend
  workflow patterns only after repeated successful slices.

### 4.2 Skill Discovery / Search

Skill search is useful for avoiding duplicate work, but external skill
discovery is a supply-chain risk.

Required boundaries:

- Search is allowed.
- Auto-install is not allowed.
- External repositories must pass source, license, script, network, filesystem,
  secret, and rollback review before trial.

Recommended TJG use:

- Use discovery as a radar input only until the skill is reviewed and
  registered.

### 4.3 Superpowers-Style TDD Workflow

The useful pattern for TJG is the discipline, not the package:

- Clarify requirement.
- Write or update the failing test first when practical.
- Implement the smallest passing change.
- Refactor only under test coverage.
- Finish with real checks and a review note.

TJG already has equivalent local protocols in:

- `docs/core-skills-foundation.md`
- `.agents/skills/tjg-api-tdd/SKILL.md`
- `scripts/codex-check.ps1`

External Superpowers installation remains out of scope.

### 4.4 GStack-Style Multi-Role Review

The useful pattern is role-scoped decision pressure:

- Office-hours style challenge for assumptions.
- CEO/product review for priority and scope.
- Engineering review for architecture and maintainability.
- QA review for real verification.
- Security/release review for operational risk.

TJG should keep this lightweight. Do not import a full role framework unless a
future repeated workflow proves the overhead is worth it.

### 4.5 Frontend Design

Frontend Design is relevant to TJG because public lottery-data UI must feel
trustworthy, data-oriented, and responsible rather than gambling-hype driven.

TJG application:

- Use product-grade layout, typography, spacing, and accessible states.
- Avoid generic card-heavy AI UI and decorative gradients.
- Preserve compliance copy: no guarantee, no prediction certainty, no ticket
  sales, no Taiwan Lottery affiliation.
- Keep the existing `tjg-frontend-design-system` as the project-specific gate.

### 4.6 UIUX Pro Max

Treat this as a design-director lens, not an install target.

Potential TJG value:

- Review usability and risk in public read-only flows.
- Review member recommendation history and result-checking flows.
- Review information hierarchy for stats, trends, and disclaimers.
- Keep design-system rules consistent across pages.

Watch status is appropriate until there is a concrete project workflow to
extract.

### 4.7 Baoyu Content / Visual Skills

This radar bucket covers content and visual-output skills such as:

- Cover image.
- Information graphic.
- Social carousel.
- Markdown-to-HTML.
- Publication-grade translation.
- Content packaging.

TJG boundary:

- Draft-only by default.
- No external publishing without explicit user authorization.
- No platform account connection by default.
- Preserve sources, copyright constraints, brand review, and compliance review.

### 4.8 NotebookLM-Style Knowledge Workflow

This is a knowledge workflow pattern for source-grounded research and project
memory, not a default external integration.

Potential TJG value:

- Convert source notes into traceable briefs.
- Build engineering knowledge-base summaries.
- Organize project history, verification evidence, and WBS decisions.
- Support Memory Layer consolidation.

Boundaries:

- No secrets, member data, production data, private browser sessions, or raw
  official lottery dumps.
- No upload to external services without explicit review.

## 5. TJG Adoption Position

| Ring | Skill categories |
| --- | --- |
| Adopt | Internal project-specific skills, Skill Creator as governed practice. |
| Trial | Superpowers-style TDD, GStack-style review, Frontend Design inspiration. |
| Watch | Skill Search, NotebookLM-style workflow, Baoyu content/visual skills, UIUX Pro Max. |
| Avoid | Auto-installed unreviewed skills, production-mutating skills, skills that require secrets or production DB access, skills that publish externally by default. |

## 6. Governance Requirements

Any future external skill evaluation must use:

- `docs/agent/skill-governance.md`
- `docs/security/external-skill-review-checklist.md`
- `docs/skill-registry.md`
- `docs/security-review-checklist.md`

Required gates:

- Human approval before install.
- Source URL, maintainer, license, version or commit hash.
- Script review before execution.
- Network and filesystem scope review.
- Secret and production-data denial by default.
- Rollback/removal plan.
- Registry decision: `allowed`, `trial`, `watch`, or `avoid`.

## 7. Current Decision

This radar item is accepted as methodology input only.

No external skill was installed. No external script was executed. No automation
was enabled. No production config, CI workflow, runtime application code, or
Goal-004 implementation behavior changed.

Goal-004 Quality Gate Expansion remains the current engineering quality path.

## 8. Sources

- User-provided Codex task, 2026-06-19, referencing Notion source title:
  `提升頂級 AI 生產力的八大核心技能（Skill）簡報 (1)`.
- Repo governance: `docs/skill-registry.md`, `docs/agent-foundation-layer.md`,
  `docs/core-skills-foundation.md`, `docs/frontend-design-foundation.md`, and
  `docs/content-creation-foundation.md`.
- External reference for Superpowers/GStack/GSD positioning:
  `https://www.pulumi.com/blog/claude-code-orchestration-frameworks/`.
- External reference for combining Superpowers, gstack, and GSD:
  `https://dev.to/imaginex/a-claude-code-skills-stack-how-to-combine-superpowers-gstack-and-gsd-without-the-chaos-44b3`.
- Anthropic public skill references:
  `https://github.com/anthropics/skills/tree/main/skills/skill-creator` and
  `https://github.com/anthropics/skills/tree/main/skills/frontend-design`.
