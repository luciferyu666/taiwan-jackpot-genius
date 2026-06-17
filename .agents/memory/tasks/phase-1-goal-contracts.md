# Task Memory: First Executable Goal Contracts

Date: 2026-06-18
Status: Active

## Scope

This memory records the transition from accepted Engineering Roadmap baseline into the first executable Goal Contracts for MVP mainline delivery.

## Decisions

- Goal Contracts live under `docs/goals/`.
- The first batch is:
  - Goal-001 Official Data Import Pipeline.
  - Goal-002 Recommendation Result Checking Domain Service.
  - Goal-003 Frontend Read-only Dashboard.
  - Goal-004 Quality Gate Expansion.
- Goal Contracts are execution contracts, not proof that the implementation is complete.
- Each contract must be executed one at a time unless the user explicitly approves a combined scope.
- Each contract must use Strategy Brief first, then the listed project skill gates, and then evidence-based verification.

## Source

- Notion source: `https://app.notion.com/p/382baa9ca5ec805d91e3c416580391c2`
- Notion confirmation: `https://app.notion.com/p/382baa9ca5ec808a8228e3c8c1feee6b`
- Notion follow-up confirmation: `https://app.notion.com/p/382baa9ca5ec8030b982c3825d57ab00`
- Notion second-level confirmation record: `https://app.notion.com/p/382baa9ca5ec8032ba7ee9450206c37a`
- Roadmap baseline: `docs/roadmap/tjg-engineering-development-blueprint.md`
- Goal template: `docs/agent/goal-prompt-template.md`

## Reuse Notes

- Read the target `docs/goals/goal-*.md` file before starting a Codex implementation slice.
- Update the contract status, project state, WBS, verification evidence, and task memory after a contract is completed, blocked, or split.
- Do not use a Goal Contract to imply production deployment, official remote scraping, unattended automation, member-data export, or external publishing.

## Do Not Generalize

- These contracts are specific to Taiwan Jackpot Genius MVP state and WBS priorities.
- Do not promote this exact goal set to global memory.
