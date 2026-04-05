"""Database connection management for postgres-advanced.

Provides connection context manager with statement timeout
and idle transaction timeout enforcement.
"""

from __future__ import annotations

import contextlib
import logging
from typing import TYPE_CHECKING, Generator

import psycopg

if TYPE_CHECKING:
    from pg_tool.config import PgConfig

logger = logging.getLogger(__name__)


@contextlib.contextmanager
def get_connection(config: PgConfig) -> Generator[psycopg.Connection, None, None]:
    """Open a connection with statement timeout applied.

    Usage:
        with get_connection(config) as conn:
            conn.execute("SELECT 1")

    Yields:
        psycopg.Connection with timeout configured.
    """
    conn = psycopg.connect(**config.connection_kwargs())
    try:
        # Apply statement timeout (milliseconds)
        # Note: SET doesn't accept bind parameters in Postgres.
        # int() cast is defense-in-depth — config already validates as int.
        conn.execute(
            f"SET statement_timeout = {int(config.statement_timeout_ms)}"
        )
        # Apply idle-in-transaction timeout (30 seconds)
        conn.execute("SET idle_in_transaction_session_timeout = 30000")
        yield conn
    except Exception:
        try:
            conn.rollback()
        except Exception:
            logger.debug("Rollback failed (connection may be broken)", exc_info=True)
        raise
    finally:
        conn.close()


def test_connection(config: PgConfig) -> dict:
    """Test connectivity and return server info.

    Returns:
        dict with ok, server_version, latency_ms, db, user, host, ssl
    """
    import time

    start = time.monotonic()
    try:
        with get_connection(config) as conn:
            row = conn.execute("SELECT version()").fetchone()
            elapsed = (time.monotonic() - start) * 1000

            # Get connection info
            info = conn.info
            return {
                "ok": True,
                "server_version": row[0] if row else "unknown",
                "latency_ms": round(elapsed, 1),
                "db": info.dbname or "unknown",
                "user": info.user or "unknown",
                "host": info.host or "unknown",
                "ssl": getattr(info, "ssl_in_use", None) or getattr(info, "ssl", None),
            }
    except psycopg.Error as exc:
        elapsed = (time.monotonic() - start) * 1000
        return {
            "ok": False,
            "error": str(exc),
            "latency_ms": round(elapsed, 1),
        }
