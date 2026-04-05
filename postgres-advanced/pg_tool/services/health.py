"""Health check service.

Validates connectivity, SSL, latency, and server version.
"""

from __future__ import annotations

from pg_tool.config import PgConfig
from pg_tool.db import test_connection


def check_health(config: PgConfig) -> dict:
    """Run health check and return structured result."""
    return test_connection(config)
