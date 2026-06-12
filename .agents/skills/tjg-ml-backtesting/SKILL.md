---
name: tjg-ml-backtesting
description: Use when designing, changing, evaluating, or documenting Taiwan Jackpot Genius recommendation strategies, model versions, backtests, baseline comparisons, feature snapshots, or model performance reports.
---

# TJG ML Backtesting

Use this skill for recommendation strategy, model evaluation, and backtesting workflows.

## Required Rules

- Every recommendation strategy must be compared with a uniform random baseline.
- Avoid data leakage; do not train or score with future draw information.
- Prefer walk-forward validation for time-ordered evaluation.
- Persist or document model version and feature snapshot requirements.
- Always state that historical backtesting does not guarantee future results.

## Operating System Gate

- No model, strategy, metric, or report may imply guaranteed winning, expected profit, or predictive certainty.
- Backtests must make the evaluation window explicit and prove the strategy only uses information available before each target draw.
- Product-facing model claims must include random baseline comparison and a non-guarantee statement.
- Saved or API-returned recommendation records must preserve `model_version` / `modelVersion`, strategy, explanation, and feature snapshot requirements when persistence exists.

## Metrics

Use the smallest meaningful metric set for the task:

- Hit@K.
- Average hit count.
- Brier Score.
- Log Loss.
- Coverage Score.
- Diversity Score.
- Prize tier hit rate.
- Difference from random baseline.

## Prohibited

- Do not optimize only against a single historical sample.
- Do not present backtest gains as expected profit.
- Do not omit random baseline comparison in model-facing reports.
