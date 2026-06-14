---
name: tjg-token-cost-benchmark
description: Use when measuring token usage, compression ratio, latency, answer quality, retrieval behavior, or cost impact for Headroom or any Taiwan Jackpot Genius Agent context optimization workflow.
---

# TJG Token Cost Benchmark

Use this skill to create evidence before adopting context compression or cost-optimization tooling.

## Trigger Areas

- Headroom PoC.
- Large logs or tool-output optimization.
- CodeGraph, MCP, RAG, data import, ML backtesting, or long-session context cost review.
- Any claim that a workflow reduced token use, cost, or context size.

## Required Workflow

1. Read `docs/engineering/token-cost-benchmark.md`.
2. Define the representative task and input type.
3. Record baseline tokens and latency before optimization.
4. Run the candidate workflow in a non-sensitive local sandbox.
5. Record tokens, latency, retrieval count, preserved protected fields, false omissions, and reviewer quality score.
6. Compare against baseline and document the adoption decision.
7. Do not use external savings claims as project evidence.

## Minimum Metrics

- `task_name`
- `input_type`
- `tokens_before`
- `tokens_after`
- `compression_ratio`
- `latency_before_ms`
- `latency_after_ms`
- `retrieval_count`
- `protected_fields_preserved`
- `critical_info_preserved`
- `false_omission_count`
- `answer_quality_score`
- `adoption_decision`

## Prohibited

- Do not benchmark with secrets, member data, browser sessions, `.env`, private keys, or production dumps.
- Do not benchmark legal/privacy/security text as compressible content.
- Do not promote a tool based only on one successful run.
- Do not hide regressions behind aggregate savings numbers.

## Completion Requirements

- Benchmark result includes both savings and quality/safety evidence.
- Failure and no-compression decisions are recorded.
- Results are linked from the relevant WBS, Skill Registry, or Headroom evaluation document when adoption status changes.
