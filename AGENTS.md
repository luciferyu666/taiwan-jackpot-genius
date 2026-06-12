# AI Agent Collaboration Guide

This repository is intended for long-running Codex and AI-agent collaboration. Use this file as the default orientation before making changes.

## Language and Naming

- Use Traditional Chinese for product-facing copy, planning documents, and user-facing compliance text.
- Use English for code, folder names, API fields, table names, migrations, test names, and commit messages unless there is a strong product reason.
- Keep the project folder name `taiwan-jackpot-genius`.

## Product Boundaries

- Never describe recommendations as guaranteed, predictive certainty, or an investment outcome.
- Required disclaimer concept: recommendations are based on historical data, statistical features, and model rules; lottery draws are random; no result is guaranteed.
- Include responsible gaming, age 18+ notice, budget reminders, and privacy controls in user-facing flows.
- The app must not sell tickets, place bets, redeem prizes, or imply affiliation with Taiwan Lottery.

## Architecture Defaults

- Frontend lives under `apps/web`.
- Backend API lives under `apps/api`.
- Shared schemas/constants live under `packages/shared`.
- Shared engineering/tool configuration lives under `packages/config`.
- ML, feature engineering, strategy scoring, and backtesting live under `ml`.
- Operational scripts live under `scripts`.
- Local raw and processed data files are not committed; keep only reproducible import scripts and small fixtures.

## Engineering Rules

- Store supported game rules in backend configuration, database seed data, or shared typed config. Do not hard-code lottery rules in UI components.
- Version recommendation models and persist model version with every recommendation.
- Persist enough feature snapshot data to audit a recommendation later.
- Compare every recommendation strategy with a uniform random baseline during backtesting.
- Add tests around data import validation, number range validation, duplicate prevention, scoring behavior, and result checking.
- Avoid logging passwords, tokens, full emails, or sensitive identifiers.

## First Implementation Bias

Start with a small vertical slice before broad scaffolding:

1. Define game configuration and validation.
2. Import a small official-history fixture.
3. Expose game and draw query APIs.
4. Render one game page with history and basic stats.
5. Add random and rule-based recommendation strategies.
6. Add recommendation explanation and risk disclaimer.
