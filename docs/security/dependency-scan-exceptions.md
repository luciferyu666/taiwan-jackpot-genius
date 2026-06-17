# Dependency Scan Exceptions

This file documents vulnerability scan exceptions that are intentionally ignored in CI.

## Active Exceptions

None.

## Resolved Exceptions

### `PYSEC-2026-161`

- Package: `starlette`
- Previous resolved version: `0.50.0`
- Previous reason for temporary exception: `fastapi==0.124.4` declared `starlette<0.51.0,>=0.40.0`, so the reported fixed version was outside the pinned FastAPI dependency range.
- Resolution: upgraded to `fastapi==0.137.1` and pinned `starlette==1.3.1`; removed the `pip-audit` ignore rule from `scripts/dependency-scan.ps1`.
- Resolved on: 2026-06-17.
