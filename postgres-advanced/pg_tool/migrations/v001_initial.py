"""v001: Initial schema — agent_memory and events tables."""

from __future__ import annotations

import psycopg


def up(conn: psycopg.Connection) -> None:
    """Create core tables: agent_memory and events."""

    # Agent memory — namespaced JSONB key-value store
    conn.execute("""
        CREATE TABLE IF NOT EXISTS agent_memory (
            namespace   TEXT NOT NULL,
            key         TEXT NOT NULL,
            value       JSONB,
            updated_at  TIMESTAMPTZ DEFAULT now(),
            PRIMARY KEY (namespace, key)
        )
    """)

    # Events — append-only audit log
    conn.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id        BIGSERIAL PRIMARY KEY,
            ts        TIMESTAMPTZ DEFAULT now(),
            type      TEXT NOT NULL,
            payload   JSONB,
            actor     TEXT,
            trace_id  TEXT
        )
    """)

    # Indexes for events
    conn.execute("""
        CREATE INDEX IF NOT EXISTS idx_events_ts
        ON events (ts DESC)
    """)
    conn.execute("""
        CREATE INDEX IF NOT EXISTS idx_events_type_ts
        ON events (type, ts DESC)
    """)
