"""Structured JSON output for postgres-advanced.

All commands output JSON to stdout. This module ensures consistency.
"""

from __future__ import annotations

import datetime
import decimal
import json
import sys


def _json_default(obj: object) -> object:
    """Custom JSON serializer for types not handled by default.

    Handles datetime/date objects with ISO 8601 format.
    Falls back to str() for anything else.
    """
    if isinstance(obj, datetime.datetime):
        return obj.isoformat()
    if isinstance(obj, datetime.date):
        return obj.isoformat()
    if isinstance(obj, decimal.Decimal):
        return float(obj)
    return str(obj)


def emit(data: dict) -> None:
    """Print a JSON object to stdout and flush.

    Always includes "ok" key. Adds it as True if missing.
    Does NOT mutate the input dict — works on a shallow copy.
    """
    output = data if "ok" in data else {**data, "ok": True}
    json.dump(output, sys.stdout, default=_json_default)
    print(file=sys.stdout)  # newline
    sys.stdout.flush()


def emit_error(error: str, **extra: object) -> None:
    """Print an error JSON object to stdout."""
    data: dict = {"ok": False, "error": error, **extra}
    emit(data)
