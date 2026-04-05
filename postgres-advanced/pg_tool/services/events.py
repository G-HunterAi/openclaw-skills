"""Event log service (append-only audit log).

Provides append and tail operations for event tracking.
Events are immutable once written.
"""

from __future__ import annotations

import json
import logging

import psycopg

from pg_tool.config import PgConfig
from pg_tool.db import get_connection

logger = logging.getLogger(__name__)


def event_append(
    config: PgConfig,
    event_type: str,
    payload_json: str | None = None,
    actor: str | None = None,
    trace_id: str | None = None,
) -> dict:
    """Append an event to the log.

    Args:
        config: Database configuration.
        event_type: Dot-notation type (e.g. "aggregator.completed").
        payload_json: Optional JSON payload string.
        actor: Optional actor identifier.
        trace_id: Optional trace ID for correlation.

    Returns:
        dict with ok, id, type, ts
    """
    # Validate payload JSON if provided
    payload = None
    if payload_json is not None and payload_json != "":
        try:
            payload = json.loads(payload_json)
        except json.JSONDecodeError as exc:
            return {"ok": False, "error": f"Invalid JSON payload: {exc}"}

    try:
        with get_connection(config) as conn:
            row = conn.execute(
                """
                INSERT INTO events (type, payload, actor, trace_id)
                VALUES (%s, %s::jsonb, %s, %s)
                RETURNING id, ts
                """,
                [event_type, json.dumps(payload) if payload is not None else None, actor, trace_id],
            ).fetchone()
            conn.commit()

            return {
                "ok": True,
                "id": row[0],
                "type": event_type,
                "ts": row[1],
            }
    except psycopg.Error as exc:
        return {"ok": False, "error": str(exc)}


def event_tail(
    config: PgConfig,
    event_type: str | None = None,
    limit: int = 50,
) -> dict:
    """Retrieve recent events, optionally filtered by type.

    Args:
        config: Database configuration.
        event_type: Optional filter by event type.
        limit: Max events to return (default 50, max 1000).

    Returns:
        dict with ok, count, events (list)
    """
    limit = min(max(1, limit), 1000)

    try:
        with get_connection(config) as conn:
            if event_type:
                rows = conn.execute(
                    "SELECT id, ts, type, payload, actor, trace_id FROM events WHERE type = %s ORDER BY ts DESC LIMIT %s",
                    [event_type, limit],
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT id, ts, type, payload, actor, trace_id FROM events ORDER BY ts DESC LIMIT %s",
                    [limit],
                ).fetchall()

            events = [
                {
                    "id": r[0],
                    "ts": r[1],
                    "type": r[2],
                    "payload": r[3],
                    "actor": r[4],
                    "trace_id": r[5],
                }
                for r in rows
            ]

            return {
                "ok": True,
                "count": len(events),
                "filter": event_type or "(all)",
                "events": events,
            }
    except psycopg.Error as exc:
        return {"ok": False, "error": str(exc)}
