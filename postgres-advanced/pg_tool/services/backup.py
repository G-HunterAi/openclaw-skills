"""Backup service using pg_dump.

Creates custom-format dumps. Requires pg_dump installed on host.
Uses subprocess with argument list (no shell=True).
"""

from __future__ import annotations

import logging
import os
import shutil
import subprocess
import time

from pg_tool.config import PgConfig

logger = logging.getLogger(__name__)


def _find_pg_dump() -> str | None:
    """Locate pg_dump binary."""
    return shutil.which("pg_dump")


def create_backup(config: PgConfig, output_path: str) -> dict:
    """Create a custom-format Postgres backup.

    Args:
        config: Database configuration (uses DSN).
        output_path: Path for the output .dump file.

    Returns:
        dict with ok, path, size_bytes, elapsed_ms
    """
    pg_dump = _find_pg_dump()
    if not pg_dump:
        return {
            "ok": False,
            "error": (
                "pg_dump not found. Install PostgreSQL client tools: "
                "'brew install libpq && brew link --force libpq' (macOS) "
                "or 'apt install postgresql-client' (Linux). "
                "Alternatively on macOS: 'brew install postgresql@16'."
            ),
        }

    # Ensure output directory exists
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    start = time.monotonic()
    try:
        # Run pg_dump with argument list (no shell expansion)
        result = subprocess.run(
            [pg_dump, "--format=custom", f"--file={output_path}", config.dsn],
            capture_output=True,
            text=True,
            timeout=300,  # 5 minute timeout
        )

        elapsed = (time.monotonic() - start) * 1000

        if result.returncode != 0:
            return {
                "ok": False,
                "error": f"pg_dump failed: {result.stderr.strip()}",
                "elapsed_ms": round(elapsed, 1),
            }

        # Verify output file
        if not os.path.exists(output_path):
            return {
                "ok": False,
                "error": "pg_dump completed but output file not found",
                "elapsed_ms": round(elapsed, 1),
            }

        size = os.path.getsize(output_path)
        if size == 0:
            return {
                "ok": False,
                "error": "pg_dump produced empty file",
                "elapsed_ms": round(elapsed, 1),
            }

        return {
            "ok": True,
            "path": output_path,
            "size_bytes": size,
            "elapsed_ms": round(elapsed, 1),
        }

    except subprocess.TimeoutExpired:
        return {
            "ok": False,
            "error": "pg_dump timed out after 5 minutes",
        }
    except OSError as exc:
        return {
            "ok": False,
            "error": f"Failed to run pg_dump: {exc}",
        }
