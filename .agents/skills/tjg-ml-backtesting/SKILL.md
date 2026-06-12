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
