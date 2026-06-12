# Project Brief

## Positioning

Taiwan Jackpot Genius is a Taiwan lottery data analysis and AI-assisted recommendation platform. It supports historical draw lookup, statistical trend analysis, number-combination recommendation, saved recommendation records, result checking, preference settings, and backtesting.

The core value is transparent data analysis, not guaranteed prediction.

## Core Value

| Value | Description |
| --- | --- |
| Historical data organization | Structure official draw history for search, visualization, and analysis. |
| Statistical insight | Show frequency, missing periods, odd/even ratio, high/low ratio, consecutive numbers, sum ranges, and co-occurrence. |
| AI-assisted recommendation | Generate combinations through multi-strategy scoring with visible reasoning. |
| Backtesting | Show historical hit distribution without overstating performance. |
| Member records | Save generated combinations and later result-checking status. |
| Responsible gaming | Include budget reminders, risk warnings, and non-guarantee statements. |

## MVP Games

| Code | Name | Rule model | Jackpot combination count |
| --- | --- | --- | --- |
| `lotto649` | 大樂透 | Main: 1-49 pick 6; special number exists | 13,983,816 |
| `super-lotto638` | 威力彩 | Area 1: 1-38 pick 6; Area 2: 1-8 pick 1 | 22,085,448 |
| `daily-cash` | 今彩 539 | Main: 1-39 pick 5 | 575,757 |

## MVP Capabilities

- Home page with recent draw summary, supported game entry points, and risk statement.
- Per-game pages for 大樂透, 威力彩, and 今彩 539.
- Historical draw search by game, date, and draw number.
- Trend analysis for hot numbers, cold numbers, gaps, and frequency.
- AI recommendation generation for 1-10 combinations.
- User recommendation records with model version and explanation.
- Result checking after official draw data is available.
- Email login, OAuth-ready structure, password reset, and member dashboard.
- Responsive desktop, tablet, and mobile flows.

## v1.0 Expansion

- Walk-forward model backtesting.
- Strategy comparison: random, hot-number, cold-number, balanced, AI composite.
- Charts for frequency trend, sum distribution, odd/even ratio, high/low ratio, and co-occurrence network.
- Advanced recommendation modes: conservative, balanced, high coverage, hot-number avoidance.
- Notification after result checking.
- CSV and JSON export.
- Admin dashboard for data import status, model versions, error monitoring, and users.
- Responsible gaming budget reminder, self-check, and cooldown prompts.

