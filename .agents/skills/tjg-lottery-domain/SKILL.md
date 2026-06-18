---
name: tjg-lottery-domain
description: Use when working with Taiwan Jackpot Genius lottery game rules, number validation, prize/result checking, recommendation wording, domain copy, or compliance-sensitive lottery behavior for Lotto 6/49, Super Lotto 6/38, and Daily Cash 539.
---

# TJG Lottery Domain

Use this skill when touching lottery rules, recommendations, result checking, draw data, or user-facing copy about lottery behavior.

## Domain Rules

- Supported MVP games: 大樂透, 威力彩, 今彩 539.
- Game rules should come from shared config or backend domain logic, not hard-coded UI components.
- Validate number ranges, main number counts, duplicate numbers, special numbers, and second-area numbers.
- For draw/result logic, keep deterministic pure functions where practical and add edge-case tests.

## Required Checks

- Main number count is correct.
- Number range is legal.
- Main numbers are unique.
- Special number or second-area number is valid for the game.
- User-facing copy does not include phrases like `必中`, `破解`, `保證`, `穩賺`, or `投資報酬`.

## Result Checking Gate

- Treat result checking as historical matching against an imported draw, not prediction.
- Use `tjg_api.domain.result_checking.ResultCheckingService` or the pure domain helper in the same module for backend result-checking behavior.
- Reject cross-game checking before returning a result.
- Reject invalid count, out-of-range numbers, duplicate main numbers, invalid special numbers, and invalid second-area selections.
- Number ordering must not affect hit counts, matched-number output, or prize-tier matching.
- Keep `validation_warnings` empty for accepted MVP inputs; invalid inputs should fail with a domain validation error instead of returning a partial result.
- Do not encode unconfirmed promotional, payout, tax, redemption, or add-on prize behavior as formal rules.

## Operating System Gate

- Treat lottery draws as random in every implementation and explanation.
- Historical statistics, hot/cold numbers, gaps, and model scores must not be described as future predictions.
- Recommendation, trend, chart, backtest, and result-checking copy must preserve the non-guarantee boundary.
- If a change touches draw data or recommendation behavior, verify data correctness and model-version traceability before handoff.

## Required Disclaimer

Any recommendation-facing copy must preserve this concept:

```text
推薦結果僅供資料分析與娛樂參考，不保證中獎。
```

## Prohibited

- Do not imply official Taiwan Lottery affiliation.
- Do not present historical statistics or model output as predictive certainty.
- Do not remove responsible gaming, age 18+, or non-guarantee reminders from recommendation flows.
