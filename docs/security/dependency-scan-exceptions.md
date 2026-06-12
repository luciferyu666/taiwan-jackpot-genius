# Dependency Scan Exceptions

This file documents vulnerability scan exceptions that are intentionally ignored in CI.

## `PYSEC-2026-161`

- Package: `starlette`
- Current resolved version: `0.50.0`
- Reported fixed version: `1.0.1`
- Reason for temporary exception: `fastapi==0.124.4` currently declares `starlette<0.51.0,>=0.40.0`, so the reported fixed version is outside FastAPI's supported dependency range.
- Compensating control: keep `fastapi` pinned to the newest available compatible version and keep dependency scan enabled for all other findings.
- Removal condition: remove this ignore rule after FastAPI supports Starlette `1.x` or publishes a compatible fixed dependency range.

