"""Migration service — CLI-facing wrapper.

Delegates to pg_tool.migrations for actual migration logic.
"""

from __future__ import annotations

import psycopg

from pg_tool.config import PgConfig
from pg_tool.db import get_connection
from pg_tool.migrations import get_status, migrate_up


def run_migrate_up(config: PgConfig) -> dict:
    """Apply all pending migrations."""
    try:
        with get_connection(config) as conn:
            return migrate_up(conn)
    except psycopg.Error as exc:
        return {"ok": False, "error": str(exc)}


def run_migrate_status(config: PgConfig) -> dict:
    """Get current migration status."""
    try:
        with get_connection(config) as conn:
            return get_status(conn)
    except psycopg.Error as exc:
        return {"ok": False, "error": str(exc)}
