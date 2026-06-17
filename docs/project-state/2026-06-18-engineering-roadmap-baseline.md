# Taiwan Jackpot Genius Engineering Roadmap Baseline State

日期：2026-06-18
狀態：Active roadmap baseline note

## 1. Purpose

This state note records the adoption of `TJG Engineering Development Blueprint v0.1` as the accepted Engineering Roadmap / WBS schedule baseline.

It does not replace the broader 2026-06-17 progress snapshot. It adds a roadmap-specific baseline that future Codex, Notion, and GitHub planning should use for priority and milestone language.

## 2. Adopted Baseline

| Field | Value |
| --- | --- |
| Baseline doc | `docs/roadmap/tjg-engineering-development-blueprint.md` |
| ADR | `docs/adr/ADR-Plan-001-tjg-engineering-development-blueprint.md` |
| ADR status | Accepted |
| Verification evidence | `docs/verification/2026-06-18-engineering-development-blueprint.md` |
| Accepted Notion baseline | `https://app.notion.com/p/382baa9ca5ec80409830cc05ce0f2c0b` |
| Supporting Notion source | `https://app.notion.com/p/382baa9ca5ec80dc8547d767f6af82b5` |
| Notion confirmation | `https://app.notion.com/p/382baa9ca5ec8065a481e66342567589` |
| Fetch note | Accepted baseline URL was re-fetched on 2026-06-18 Asia/Taipei and now resolves with the accepted roadmap title and content. |

## 3. Roadmap Priority Baseline

| Priority | Name |
| --- | --- |
| P1 | Data and Display Foundation |
| P2 | Statistics and Baseline Recommendation |
| P3 | Member and Result Checking |
| P4 | Advanced AI, Backtesting, and Admin |
| P5 | v1.0 Production Readiness |

## 4. Milestone Baseline

| Milestone | Name |
| --- | --- |
| M1 | Project Foundation |
| M2 | Lottery Data Core |
| M3 | Analytics Dashboard |
| M4 | Recommendation MVP |
| M5 | Member System |
| M6 | Backtesting & Model Versioning |
| M7 | Admin, Security, Production Readiness |

## 5. Implementation Boundary

This adoption is documentation and planning governance only.

It does not:

- change API behavior;
- change database schema;
- change frontend runtime;
- enable remote official-data download;
- enable scheduled sync;
- enable notifications;
- enable deployment;
- enable active loops;
- activate Headroom, CodeGraph, CLI-Anything, Composio-class tooling, or external action providers.

## 6. Next Recommended Implementation Slices

The roadmap baseline preserves the current next-slice sequence:

1. WBS-11.03 / WBS-04.05 / WBS-02.03: persist recommendation result checks and expose owner-scoped result-checking API.
2. WBS-06.04 / WBS-06.05 / WBS-06.07: dedicated game detail, draw-history, and trend-analysis pages.
3. WBS-03.03 / WBS-03.06 / WBS-12.02: import job persistence, row-level audit logs, source checksums, data-quality reports, and admin import review UI.
4. WBS-07.02 / WBS-08.02: auth hardening, rate limits, refresh/logout revocation, password reset, and email verification.
5. WBS-14 / WBS-16: frontend/E2E coverage, release evidence, GitHub issue/milestone templates, and dependency advisory review.
