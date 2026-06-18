# Taiwan Jackpot Genius Goal Contracts

Status: Active
Last updated: 2026-06-19
Source: `https://app.notion.com/p/382baa9ca5ec805d91e3c416580391c2`
Confirmation: `https://app.notion.com/p/382baa9ca5ec808a8228e3c8c1feee6b`
Follow-up confirmation: `https://app.notion.com/p/382baa9ca5ec8030b982c3825d57ab00`
Second-level confirmation record: `https://app.notion.com/p/382baa9ca5ec8032ba7ee9450206c37a`
Goal-002 immediate-mainline confirmation: `https://app.notion.com/p/383baa9ca5ec80788b78c18743db0888`

## Purpose

This directory converts the accepted TJG Engineering Roadmap baseline into the first executable Goal Contracts.

The roadmap remains the planning baseline. Goal Contracts define the bounded execution unit that a Codex session can pick up with clear outcome, non-goals, source of truth, required skills, acceptance criteria, verification, rubric, iteration policy, stop conditions, and human approval gates.

The Notion confirmation page verifies that commit `3a749aa docs(goals): add first executable goal contracts` added execution contracts only. It did not implement API, UI, DB changes, production-impacting automation, remote official data downloads, or external tool execution.

The follow-up confirmation page verifies that commit `f4afa1d docs(goals): record Notion confirmation` added the Goal Contracts confirmation to the repo traceability chain without changing any Goal execution status or enabling automation.

The second-level confirmation record verifies that commit `81cf29e docs(goals): record follow-up Notion confirmation` added the follow-up confirmation to this traceability chain and kept the same non-implementation, non-automation boundary.

## Contract Index

| Goal | Title | Primary WBS | Status | Recommended order |
| --- | --- | --- | --- | --- |
| Goal-001 | Official Data Import Pipeline | WBS-03.03, WBS-03.06, WBS-02.03, WBS-12.02 | Local auditable slice accepted; production hardening deferred | 1 |
| Goal-002 | Recommendation Result Checking Domain Service | WBS-11.03, WBS-04.05, WBS-02.01, WBS-05.04 | In progress; Slice 1 pure domain accepted, Slice 2 schema assessment / validation hardening complete, Slice 3 local/test persistence complete, Slice 4 local/test orchestration complete, Slice 5 API contract / owner-boundary planning complete, Slice 6 local/test owner-scoped `POST /check` API complete, Slice 7 local/test owner-scoped `GET /result` API complete, Slice 8 API polish / error contract / Goal-003 readiness gate complete; member UI, batch, notifications, production hardening, and production release deferred | 2 |
| Goal-003 | Frontend Read-only Dashboard | WBS-06.04, WBS-06.05, WBS-06.07, WBS-10.03, WBS-14.03 | Slice 1 app shell complete; Slice 2 homepage data integration / UI states complete; Slice 3 read-only game detail / recent draw history route complete; Slice 4 frontend smoke/E2E route regression complete; Slice 5 draw-history controls / trend copy refinement complete; Slice 6 lightweight trend visualization complete; Slice 7 dedicated draw-history explorer complete; Slice 8 dedicated trend/statistics explorer complete; Slice 9 SEO / metadata / sitemap / accessibility readiness complete; draw-number/date backend lookup, date-range trend filtering, production canonical URL, full WCAG audit, frontend unit tests, CI E2E provisioning, and charting remain future slices | 3 |
| Goal-004 | Quality Gate Expansion | WBS-14.03, WBS-14.04, WBS-14.07, WBS-16.02, WBS-16.04 | Ready for execution | 4 |

## Execution Rules

- Execute one Goal Contract at a time unless the user explicitly approves a combined scope.
- Start each execution with `AGENTS.md`, `.agents/memory/project.md`, relevant task memory, and the selected Goal Contract.
- Use Strategy Brief first for non-trivial execution.
- Use the smallest project skill gates listed in the selected contract.
- Keep implementation inside the contract scope. If a needed change is outside scope, revise the Goal Contract before continuing.
- Do not infer production deployment, scheduled automation, external write actions, official remote scraping, or member-data export from any Goal Contract.
- Every completed Goal Contract must update verification evidence, project state, WBS status, and task memory when durable decisions or lessons are created.

## Maintenance

Update this index when:

- A Goal Contract is completed, superseded, blocked, or split.
- The accepted Engineering Roadmap changes priority order.
- A new project-state snapshot changes the recommended next slice.
- A Goal Contract needs an explicit human approval gate before execution.
