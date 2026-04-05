"""Agent memory service (JSONB key-value store).

Provides namespaced persistent storage for agents.
Operations: set, get, search, delete, list.
"""

from __future__ import annotations

import json
import logging

import psycopg

from pg_tool.config import PgConfig
from pg_tool.db import get_connection

logger = logging.getLogger(__name__)


def mem_set(config: PgConfig, namespace: str, key: str, value_json: str) -> dict:
    """Set a key-value pair in agent memory (upsert).

    Args:
        config: Database configuration.
        namespace: Isolation namespace (e.g. "quantum-nova").
        key: Key name.
        value_json: JSON string to store.

    Returns:
        dict with ok, namespace, key, action (created|updated)
    """
    # Validate JSON before sending to Postgres
    try:
        json.loads(value_json)
    except json.JSONDecodeError as exc:
        return {"ok": False, "error": f"Invalid JSON value: {exc}"}

    try:
        with get_connection(config) as conn:
            # Use JSONB cast for proper storage
            result = conn.execute(
                """
                INSERT INTO agent_memory (namespace, key, value, updated_at)
                VALUES (%s, %s, %s::jsonb, now())
                ON CONFLICT (namespace, key)
                DO UPDATE SET value = EXCLUDED.value, updated_at = now()
                RETURNING (xmax = 0) AS is_insert
                """,
                [namespace, key, value_json],
            )
            row = result.fetchone()
            action = "created" if (row and row[0]) else "updated"
            conn.commit()

            return {
                "ok": True,
                "namespace": namespace,
                "key": key,
                "action": action,
            }
    except psycopg.Error as exc:
        return {"ok": False, "error": str(exc)}


def mem_get(config: PgConfig, namespace: str, key: str) -> dict:
    """Get a value from agent memory.

    Returns:
        dict with ok, namespace, key, value, updated_at
        or ok=False if not found.
    """
    try:
        with get_connection(config) as conn:
            row = conn.execute(
                "SELECT value, updated_at FROM agent_memory WHERE namespace = %s AND key = %s",
                [namespace, key],
            ).fetchone()

            if row is None:
                return {
                    "ok": False,
                    "error": f"Key not found: {namespace}/{key}",
                    "namespace": namespace,
                    "key": key,
                }

            return {
                "ok": True,
                "namespace": namespace,
                "key": key,
                "value": row[0],
                "updated_at": row[1],
            }
    except psycopg.Error as exc:
        return {"ok": False, "error": str(exc)}


def _escape_ilike(term: str) -> str:
    """Escape ILIKE special characters (%, _, \\) so they match literally."""
    return term.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


def mem_search(config: PgConfig, namespace: str, contains: str, *, limit: int = 100) -> dict:
    """Search agent memory keys within a namespace.

    If contains is empty string, returns all keys in namespace.

    Args:
        config: Database configuration.
        namespace: Isolation namespace.
        contains: Search term (empty string lists all).
        limit: Max results (default 100, clamped to 1000).

    Returns:
        dict with ok, namespace, matches (list of {key, value, updated_at})
    """
    limit = min(max(1, limit), 1000)
    try:
        with get_connection(config) as conn:
            if contains == "":
                # List all keys in namespace (bounded)
                rows = conn.execute(
                    "SELECT key, value, updated_at FROM agent_memory WHERE namespace = %s ORDER BY key LIMIT %s",
                    [namespace, limit],
                ).fetchall()
            else:
                # Search by key name or JSONB content (escape wildcards)
                escaped = _escape_ilike(contains)
                rows = conn.execute(
                    """
                    SELECT key, value, updated_at FROM agent_memory
                    WHERE namespace = %s
                      AND (key ILIKE %s OR value::text ILIKE %s)
                    ORDER BY key
                    LIMIT %s
                    """,
                    [namespace, f"%{escaped}%", f"%{escaped}%", limit],
                ).fetchall()

            matches = [
                {"key": r[0], "value": r[1], "updated_at": r[2]}
                for r in rows
            ]

            return {
                "ok": True,
                "namespace": namespace,
                "query": contains if contains else "(all keys)",
                "count": len(matches),
                "matches": matches,
            }
    except psycopg.Error as exc:
        return {"ok": False, "error": str(exc)}


def mem_delete(config: PgConfig, namespace: str, key: str) -> dict:
    """Delete a key from agent memory.

    Returns:
        dict with ok, namespace, key, deleted (bool)
    """
    try:
        with get_connection(config) as conn:
            result = conn.execute(
                "DELETE FROM agent_memory WHERE namespace = %s AND key = %s",
                [namespace, key],
            )
            deleted = result.rowcount > 0
            conn.commit()

            return {
                "ok": True,
                "namespace": namespace,
                "key": key,
                "deleted": deleted,
            }
    except psycopg.Error as exc:
        return {"ok": False, "error": str(exc)}
