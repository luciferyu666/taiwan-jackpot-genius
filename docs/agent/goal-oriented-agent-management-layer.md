# Goal-Oriented Agent Management Layer

版本：v0.1
狀態：Active governance
最後更新：2026-06-19

## 1. Purpose

Goal-Oriented Agent Management 將長任務轉成可驗證的 completion contract。它不是新的自動化工具，也不是啟用無人值守 runner 的授權。

本層要解決的問題：

- 長任務容易變成連續補丁，缺少明確 done condition。
- Agent 可能在沒有 rubrics 的情況下自評完成。
- loop、worktree、subagent 或 automation PoC 容易把「能持續做」誤解成「可以無限制做」。

專案政策：

```text
Goal Mode is a scoped, evidence-based management method.
Runtime Goal mode or /goal is optional; TJG governance is mandatory.
```

## 2. Precise Positioning

本層位於 Strategy-First 與 Loop Engineering 之間：

| Layer / Protocol | Job |
| --- | --- |
| Memory Layer | 取回已驗證的決策、pitfalls、phase state。 |
| Strategy-First | 決定 why、trajectory、allowed scope、revision gate。 |
| Goal-Oriented Agent Management | 定義 concrete outcome、rubric、iteration policy、stop rule、evidence。 |
| Project Skills | 執行 task-specific gates，例如 API TDD、資料匯入、安全、frontend design。 |
| Loop Engineering | 管理 recurring runs、worktree、runner safety、audit、promotion。 |
| Release Check | 驗證、交付、commit / handoff readiness。 |

簡化公式：

```text
Strategy Brief = why and trajectory
Goal Prompt = completion contract
Rubric = judging criteria
Plan Compliance Gate = execution followed the contract
Minimal Diff Gate = change stayed task-relevant and avoided over-engineering
Plan Conflict Report = stop artifact when the plan is unsafe or wrong
Plan Compliance Evidence = reusable proof packet for Goal / Slice completion
Loop = repetition rhythm
Guardrails = forbidden scope and approvals
Evidence = proof
```

## 3. Goal Mode Types

| Type | Status | Use |
| --- | --- | --- |
| Manual Goal Packet | Default active | 在一般 Codex 任務中用模板定義目標、rubric、verification。 |
| Codex `/goal` | Allowed with constraints | 可用於 bounded long-running work；仍需遵守本文件、AGENTS、loop safety 與 human gates。 |
| Worktree Goal | Recommended for code-changing long tasks | 長任務或多檔修改應優先在獨立 worktree 或獨立 branch 中執行。 |
| Automation-backed Goal | Candidate only | 必須先通過 Loop Engineering registry、safety review、PoC evidence、disable path 與人工核准。 |

## 4. When To Use

Use a Goal Prompt when the task has any of these signals:

- 多步驟、可能跨多輪或長時間執行。
- 需要 Doer / Judge、QA、Ship 或多角色 review。
- 會改 WBS、ADR、Agent governance、skills、memory、loop registry。
- 會改 API contract、資料匯入、推薦策略、回測、auth、member data、frontend workflow、deployment。
- 需要明確 score、rubric、stop condition 或 iteration policy。
- 可能使用 worktree、automation、subagent、browser verification 或外部 connector。

Skip explicit Goal Prompt only when the task is small, low-risk, and has an obvious done condition.

## 5. Required Goal Contract

Every explicit Goal Prompt must define:

| Field | Required Meaning |
| --- | --- |
| Goal name | Stable short name. |
| Outcome | Observable result. |
| Non-goals | What must not be done. |
| Scope | Allowed files, modules, docs, APIs, data. |
| Forbidden scope | Production, secrets, member data, deploys, external writes, legal/privacy edits unless approved. |
| Source of truth | Docs, WBS, API contract, Notion source, code, tests. |
| Required memory | Project / task memory to read. |
| Required skills | Smallest skill gates. |
| Verification | Commands, browser checks, static review, evidence files. |
| Plan compliance gate | Coverage, order, and out-of-bounds checks. |
| Rubric | Selected rubric and pass threshold. |
| Iteration policy | Max iterations, revision rule, when to stop. |
| Error handling | What to do on failing tests, missing source, permissions, unclear scope. |
| Human approval gates | External writes, deploys, auth/privacy/legal, production data, publishing. |
| Completion evidence | Files changed, tests, commit, residual risks. |

## 6. Rubric Judging

Rubric Judge is evidence-based. It must not accept:

- "Looks good" without changed files or checks.
- Test claims without command output or documented skip reason.
- Security-sensitive changes without review notes.
- Recommendation or lottery copy that implies certainty, guaranteed winning, investment return, or official affiliation.
- Automation claims without registry, stop condition, rollback, and human approval gates.
- Claims about tests, CI, dependencies, production, security, or external tools without direct evidence or documented skip reasons.
- Over-engineered work that adds unrelated abstractions, dependencies, framework expansion, or deferred-goal implementation.
- Broad diffs where unrelated files, comments, formatting, runtime behavior, or public API shape changed without task evidence.
- Completed Goal / Slice work that lacks Plan Compliance Evidence or explicit
  residual-risk notes.

Default decisions:

| Decision | Meaning |
| --- | --- |
| Pass | Meets outcome, verification, rubric, and no blocking residual risk. |
| Needs Revision | Work is close but has scoped gaps that can be fixed safely. |
| Blocked | External input, approval, missing dependency, or source access is required. |
| Stop | Task should not continue under current scope due to safety, quality, or product risk. |
| Escalate | Human review needed before continuing. |

## 7. Stop Conditions

Stop and revise the goal when:

- The task needs forbidden scope.
- A high-risk area appears unexpectedly.
- Tests fail twice without a new hypothesis.
- Required source is unavailable or conflicts.
- The Agent needs secrets, member data, production access, or external posting.
- Diff, runtime, iteration count, or token budget exceeds the contract.
- The current approach would weaken lottery randomness, privacy, security, TDD, API contract, loop safety, or release gates.
- The plan conflicts with repo state, validation evidence, `AGENTS.md`, a Goal Contract, or safety policy.

## 8. Plan Compliance and Bad-Plan Escalation

Goal tasks must be judged against `docs/quality/agent-plan-compliance-gate.md` when they are non-trivial, governance-changing, release-sensitive, security-sensitive, or driven by a strict task packet.

Use `docs/quality/plan-compliance-evidence-template.md` to collect the evidence
for completed non-trivial Goals / Slices before Rubric Judge decides `Pass`.

Default dimensions:

- Coverage: required deliverables, checks, and evidence were completed or explicitly blocked.
- Order: required sequencing was respected.
- Out-of-bounds: forbidden scope remained untouched.

For minimal coding discipline, also apply
`docs/quality/minimal-diff-and-overengineering-gate.md`. It checks that the diff
is task-relevant, avoids unnecessary abstractions, avoids dependency or
framework expansion, preserves docs-only boundaries, and does not start deferred
goals.

If the accepted plan is wrong, unsafe, impossible, or contradicted by evidence, stop and produce a Plan Conflict Report using `docs/quality/bad-plan-escalation-policy.md`. Do not keep executing a bad plan to create the appearance of progress.

## 9. Human Approval Gates

Explicit user approval is required before:

- installing external tools, skills, MCP servers, connectors, or scripts,
- pushing, opening PRs, merging, deploying, or publishing,
- writing production databases,
- reading or exporting member data,
- sending external notifications,
- changing legal, privacy, responsible-gaming, or public compliance policy text,
- enabling active automations or unattended loop runners.

## 10. TJG Default Rubrics

Default rubric files:

- `docs/agent/rubrics/backend-feature-rubric.md`
- `docs/agent/rubrics/frontend-ui-rubric.md`
- `docs/agent/rubrics/data-import-rubric.md`
- `docs/agent/rubrics/recommendation-rubric.md`
- `docs/agent/rubrics/security-review-rubric.md`
- `docs/agent/rubrics/docs-quality-rubric.md`
- `docs/agent/rubrics/rubric-judge-report-template.md`

Pass threshold:

- Default: all critical dimensions at 4 or above, no dimension below 3.
- Security, privacy, lottery randomness, auth, production deployment, and legal/privacy/responsible-gaming changes require no unresolved critical issue.

## 11. Sources

- Notion source：AI Agent 自動化與「目標模式」實務指南，`https://app.notion.com/p/382baa9ca5ec80fda813f89e565ccaf1`
- Notion confirmation：Goal-Oriented Agent Management 已正式納入 Taiwan Jackpot Genius，`https://app.notion.com/p/382baa9ca5ec805ea292f4375f503632`
- OpenAI Codex use case：Follow a goal，`https://developers.openai.com/codex/use-cases/follow-goals`
- OpenAI Codex app commands：`https://developers.openai.com/codex/app/commands`
- OpenAI Codex automations：`https://developers.openai.com/codex/app/automations`
- OpenAI Codex worktrees：`https://developers.openai.com/codex/app/worktrees`
