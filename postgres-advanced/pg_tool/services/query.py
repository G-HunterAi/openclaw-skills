"""Safe SQL execution service.

Scans SQL through the safety scanner, then executes with
parameterized queries. Returns structured results.
"""

from __future__ import annotations

import json
import logging
import re
import time

import psycopg

from pg_tool.config import PgConfig
from pg_tool.db import get_connection
from pg_tool.services.safety import scan

logger = logging.getLogger(__name__)


def _detect_kind(sql: str) -> str:
    """Detect the SQL statement kind (select, insert, update, delete, create).

    Strips comments before checking so that commented SQL is classified correctly.
    For WITH (CTE) queries, detects the actual DML keyword after the CTE.
    """
    # Strip -- and /* */ comments before checking the first keyword
    stripped = re.sub(r"--[^\n]*", " ", sql)
    stripped = re.sub(r"/\*.*?\*/", " ", stripped, flags=re.DOTALL)
    stripped = stripped.strip().upper()
    if stripped.startswith("WITH"):
        # CTE — find the actual DML keyword after the CTE definition(s).
        # Look for INSERT/UPDATE/DELETE as standalone words after WITH.
        # The regex skips over the CTE body by matching the first occurrence
        # of a DML keyword that appears after a closing paren or comma.
        for kw, kind in [("INSERT", "insert"), ("UPDATE", "update"), ("DELETE", "delete")]:
            if re.search(r"\)\s*" + kw + r"\b", stripped):
                return kind
        return "select"
    elif stripped.startswith("SELECT"):
        return "select"
    elif stripped.startswith("INSERT"):
        return "insert"
    elif stripped.startswith("UPDATE"):
        return "update"
    elif stripped.startswith("DELETE"):
        return "delete"
    elif stripped.startswith("CREATE"):
        return "create"
    return "unknown"


def execute_query(
    config: PgConfig,
    sql: str,
    params: list | None = None,
) -> dict:
    """Execute a safe SQL query with optional parameters.

    Args:
        config: Database configuration.
        sql: SQL statement (single statement only).
        params: Optional list of positional parameters (%s placeholders).

    Returns:
        dict with ok, kind, rowcount, columns, rows, elapsed_ms
        or dict with ok=False, error, sql_fragment
    """
    # Safety scan first
    result = scan(sql)
    if not result.safe:
        return {
            "ok": False,
            "error": result.reason,
            "sql_fragment": result.sql_fragment,
        }

    kind = _detect_kind(sql)

    try:
        start = time.monotonic()
        with get_connection(config) as conn:
            cursor = conn.execute(sql, params)
            elapsed = (time.monotonic() - start) * 1000

            response: dict = {
                "ok": True,
                "kind": kind,
                "rowcount": cursor.rowcount,
                "elapsed_ms": round(elapsed, 1),
            }

            # Include columns and rows whenever the cursor has a description.
            # This covers SELECT, WITH, and any INSERT/UPDATE/DELETE ... RETURNING.
            if cursor.description:
                response["columns"] = [desc.name for desc in cursor.description]
                response["rows"] = [list(row) for row in cursor.fetchall()]
            elif kind == "create":
                response["message"] = "Statement executed successfully"

            conn.commit()
            return response

    except psycopg.errors.QueryCanceled:
        return {
            "ok": False,
            "error": "Statement timeout exceeded. Simplify the query or increase PG_STATEMENT_TIMEOUT_MS.",
        }
    except psycopg.Error as exc:
        return {
            "ok": False,
            "error": str(exc),
            "kind": kind,
        }


def parse_params(params_json: str | None) -> list | None:
    """Parse JSON parameter string into a list.

    Args:
        params_json: JSON array string, e.g. '["value1", 42]'

    Returns:
        list of parameters or None
    """
    if not params_json:
        return None

    try:
        parsed = json.loads(params_json)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON for params: {exc}") from exc

    if not isinstance(parsed, list):
        raise ValueError("Params must be a JSON array, e.g. '[\"val1\", 42]'")

    return parsed
