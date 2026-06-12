---
name: tjg-data-import-pipeline
description: Use when implementing or changing Taiwan Jackpot Genius draw-history import scripts, CSV or Excel normalization, ROC/Gregorian date conversion, draw data cleaning, validation, idempotent imports, or data-quality reports.
---

# TJG Data Import Pipeline

Use this skill for historical draw data ingestion, fixture import, official-source migration, and data quality work.

## Workflow

1. Confirm source, license/terms, fields, encoding, and date format.
2. Normalize CSV/Excel columns into project field names.
3. Convert ROC and Gregorian dates explicitly.
4. Validate each row through lottery domain rules.
5. Make imports idempotent by draw number and game code.
6. Report rejected rows with reasons; do not silently drop data.
7. Add or update fixtures and tests before changing importer behavior.

## Required Checks

- Duplicate draw numbers.
- Missing draw periods.
- Invalid number range.
- Duplicate main numbers.
- Invalid special number or second-area number.
- Parse failures and rejected-row reporting.

## Test Requirements

- Include a sample fixture.
- Include malformed-data tests.
- Include duplicate-import tests.
- Include at least one game-specific edge case for special number or second-area behavior when relevant.
