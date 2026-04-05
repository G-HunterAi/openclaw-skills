"""Configuration management for postgres-advanced.

Loads PG_DSN and optional tuning parameters from environment.
Validates required values and provides typed access.
"""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class PgConfig:
    """Validated Postgres configuration."""

    dsn: str
    app_name: str = "openclaw-postgres-advanced"
    statement_timeout_ms: int = 15000
    connect_timeout_s: int = 5

    def connection_kwargs(self) -> dict:
        """Return kwargs for psycopg.connect()."""
        return {
            "conninfo": self.dsn,
            "application_name": self.app_name,
            "connect_timeout": self.connect_timeout_s,
            "autocommit": False,
        }


def load_config() -> PgConfig:
    """Load config from environment variables.

    Required:
        PG_DSN — Postgres connection string

    Optional:
        PG_APP_NAME — application_name (default: openclaw-postgres-advanced)
        PG_STATEMENT_TIMEOUT_MS — per-statement timeout (default: 15000)
        PG_CONNECT_TIMEOUT_S — connect timeout (default: 5)

    Returns:
        PgConfig

    Raises:
        SystemExit if PG_DSN is missing.
    """
    dsn = os.environ.get("PG_DSN", "").strip()
    if not dsn:
        from pg_tool.utils.output import emit_error

        emit_error(
            "PG_DSN environment variable not set. "
            "Export it with your connection string."
        )
        raise SystemExit(1)

    app_name = os.environ.get("PG_APP_NAME", "openclaw-postgres-advanced").strip()

    try:
        timeout_ms = int(os.environ.get("PG_STATEMENT_TIMEOUT_MS", "15000"))
    except ValueError:
        timeout_ms = 15000

    try:
        connect_s = int(os.environ.get("PG_CONNECT_TIMEOUT_S", "5"))
    except ValueError:
        connect_s = 5

    return PgConfig(
        dsn=dsn,
        app_name=app_name,
        statement_timeout_ms=timeout_ms,
        connect_timeout_s=connect_s,
    )
