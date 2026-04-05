"""Shared test fixtures for postgres-advanced."""

from __future__ import annotations

import json
from unittest.mock import MagicMock, patch

import pytest

from pg_tool.config import PgConfig


@pytest.fixture
def config():
    """Minimal test config (no real DB needed)."""
    return PgConfig(dsn="postgresql://test:test@localhost:5432/testdb")


@pytest.fixture
def mock_conn():
    """Mock psycopg connection with cursor behavior."""
    conn = MagicMock()
    conn.info = MagicMock()
    conn.info.dbname = "testdb"
    conn.info.user = "test"
    conn.info.host = "localhost"
    conn.info.ssl_in_use = False

    # Default: execute returns a cursor-like mock
    cursor = MagicMock()
    cursor.description = None
    cursor.rowcount = 0
    cursor.fetchone.return_value = None
    cursor.fetchall.return_value = []
    conn.execute.return_value = cursor

    return conn


@pytest.fixture
def patch_connection(config, mock_conn):
    """Patch get_connection to yield mock_conn."""
    with patch("pg_tool.db.psycopg.connect", return_value=mock_conn):
        yield mock_conn
