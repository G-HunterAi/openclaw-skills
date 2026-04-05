"""Lightweight migration system for postgres-advanced.

Tracks applied migrations in a schema_migrations table.
Each migration module has an `up(conn)` function.
"""

from __future__ import annotations

import importlib
import logging
import pkgutil

import psycopg

logger = logging.getLogger(__name__)

# Migration modules are discovered from this package
_MIGRATIONS_PACKAGE = "pg_tool.migrations"

_SCHEMA_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS schema_migrations (
    version TEXT PRIMARY KEY,
    applied_at TIMESTAMPTZ DEFAULT now()
)
"""


def _ensure_schema_table(conn: psycopg.Connection) -> None:
    """Create the schema_migrations tracking table if missing."""
    conn.execute(_SCHEMA_TABLE_SQL)
    conn.commit()


def _get_applied(conn: psycopg.Connection) -> set[str]:
    """Return set of already-applied migration version strings."""
    rows = conn.execute("SELECT version FROM schema_migrations").fetchall()
    return {r[0] for r in rows}


def _discover_migrations() -> list[tuple[str, object]]:
    """Discover migration modules in pg_tool.migrations package.

    Returns sorted list of (version_name, module) tuples.
    Modules must have an `up(conn)` function.
    Naming convention: v001_description, v002_description, etc.
    """
    package = importlib.import_module(_MIGRATIONS_PACKAGE)
    migrations = []

    for importer, modname, ispkg in pkgutil.iter_modules(package.__path__):
        if modname.startswith("v") and not ispkg:
            mod = importlib.import_module(f"{_MIGRATIONS_PACKAGE}.{modname}")
            if hasattr(mod, "up"):
                migrations.append((modname, mod))

    # Sort by version name (v001, v002, etc.)
    migrations.sort(key=lambda x: x[0])
    return migrations


def get_status(conn: psycopg.Connection) -> dict:
    """Get migration status.

    Returns:
        dict with ok, applied (list), pending (list), current_version
    """
    _ensure_schema_table(conn)
    applied = _get_applied(conn)
    all_migrations = _discover_migrations()

    applied_list = sorted(applied)
    pending_list = [name for name, _ in all_migrations if name not in applied]

    return {
        "ok": True,
        "applied": applied_list,
        "pending": pending_list,
        "current_version": applied_list[-1] if applied_list else None,
        "total_available": len(all_migrations),
    }


def migrate_up(conn: psycopg.Connection) -> dict:
    """Apply all pending migrations in order.

    Returns:
        dict with ok, applied (list of newly applied), already_current (bool)
    """
    _ensure_schema_table(conn)
    applied = _get_applied(conn)
    all_migrations = _discover_migrations()

    pending = [(name, mod) for name, mod in all_migrations if name not in applied]

    if not pending:
        return {
            "ok": True,
            "applied": [],
            "already_current": True,
            "current_version": sorted(applied)[-1] if applied else None,
        }

    newly_applied = []
    for name, mod in pending:
        try:
            logger.info("Applying migration: %s", name)
            mod.up(conn)
            conn.execute(
                "INSERT INTO schema_migrations (version) VALUES (%s)",
                [name],
            )
            conn.commit()
            newly_applied.append(name)
        except Exception as exc:
            conn.rollback()
            return {
                "ok": False,
                "error": f"Migration {name} failed: {exc}",
                "applied_before_failure": newly_applied,
            }

    return {
        "ok": True,
        "applied": newly_applied,
        "already_current": False,
        "current_version": newly_applied[-1],
    }
