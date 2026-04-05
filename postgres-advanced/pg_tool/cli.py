"""Click CLI for postgres-advanced.

Thin CLI layer — all business logic lives in services/.
All commands output JSON to stdout.
"""

from __future__ import annotations

import logging
import sys

import click

from pg_tool.config import load_config
from pg_tool.utils.output import emit, emit_error

# Configure logging to stderr (keeps stdout clean for JSON)
logging.basicConfig(
    level=logging.WARNING,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    stream=sys.stderr,
)


@click.group()
@click.version_option(package_name="postgres-advanced")
@click.option("--debug", is_flag=True, help="Enable debug logging")
@click.pass_context
def cli(ctx: click.Context, debug: bool) -> None:
    """postgres-advanced: Production-grade Postgres backbone for OpenClaw agents."""
    if debug:
        logging.getLogger("pg_tool").setLevel(logging.DEBUG)
    ctx.ensure_object(dict)


# ── health ──────────────────────────────────────────────────────────


@cli.command()
def health() -> None:
    """Check database connectivity and health."""
    config = load_config()
    from pg_tool.services.health import check_health

    result = check_health(config)
    emit(result)
    if not result.get("ok"):
        raise SystemExit(3)


# ── migrate ─────────────────────────────────────────────────────────


@cli.group()
def migrate() -> None:
    """Schema migration management."""


@migrate.command("up")
def migrate_up() -> None:
    """Apply all pending migrations."""
    config = load_config()
    from pg_tool.services.migrate import run_migrate_up

    result = run_migrate_up(config)
    emit(result)
    if not result.get("ok"):
        raise SystemExit(1)


@migrate.command("status")
def migrate_status() -> None:
    """Show current migration status."""
    config = load_config()
    from pg_tool.services.migrate import run_migrate_status

    result = run_migrate_status(config)
    emit(result)
    if not result.get("ok"):
        raise SystemExit(1)


# ── query ───────────────────────────────────────────────────────────


@cli.command()
@click.option("--sql", required=True, help="SQL statement to execute")
@click.option("--params", default=None, help='JSON array of parameters, e.g. \'["val1", 42]\'')
def query(sql: str, params: str | None) -> None:
    """Execute a safe SQL query."""
    config = load_config()
    from pg_tool.services.query import execute_query, parse_params

    try:
        param_list = parse_params(params)
    except ValueError as exc:
        emit_error(str(exc))
        raise SystemExit(2)

    result = execute_query(config, sql, param_list)
    emit(result)
    if not result.get("ok"):
        raise SystemExit(1)


# ── mem ─────────────────────────────────────────────────────────────


@cli.group()
def mem() -> None:
    """Agent memory (namespaced JSONB key-value store)."""


@mem.command("set")
@click.option("--namespace", required=True, help="Isolation namespace")
@click.option("--key", required=True, help="Key name")
@click.option("--json", "json_value", required=True, help="JSON value to store")
def mem_set(namespace: str, key: str, json_value: str) -> None:
    """Set a key-value pair (upsert)."""
    config = load_config()
    from pg_tool.services.memory import mem_set as svc_mem_set

    result = svc_mem_set(config, namespace, key, json_value)
    emit(result)
    if not result.get("ok"):
        raise SystemExit(1)


@mem.command("get")
@click.option("--namespace", required=True, help="Isolation namespace")
@click.option("--key", required=True, help="Key name")
def mem_get(namespace: str, key: str) -> None:
    """Get a value by namespace and key."""
    config = load_config()
    from pg_tool.services.memory import mem_get as svc_mem_get

    result = svc_mem_get(config, namespace, key)
    emit(result)
    if not result.get("ok"):
        raise SystemExit(1)


@mem.command("search")
@click.option("--namespace", required=True, help="Isolation namespace")
@click.option("--contains", required=True, help='Search term (empty string "" lists all keys)')
@click.option("--limit", default=100, help="Max results to return (default 100, max 1000)")
def mem_search(namespace: str, contains: str, limit: int) -> None:
    """Search keys within a namespace."""
    config = load_config()
    from pg_tool.services.memory import mem_search as svc_mem_search

    result = svc_mem_search(config, namespace, contains, limit=limit)
    emit(result)
    if not result.get("ok"):
        raise SystemExit(1)


@mem.command("delete")
@click.option("--namespace", required=True, help="Isolation namespace")
@click.option("--key", required=True, help="Key name")
def mem_delete(namespace: str, key: str) -> None:
    """Delete a key from agent memory."""
    config = load_config()
    from pg_tool.services.memory import mem_delete as svc_mem_delete

    result = svc_mem_delete(config, namespace, key)
    emit(result)
    if not result.get("ok"):
        raise SystemExit(1)


# ── event ───────────────────────────────────────────────────────────


@cli.group()
def event() -> None:
    """Event log (append-only audit trail)."""


@event.command("append")
@click.option("--type", "event_type", required=True, help="Event type (dot notation)")
@click.option("--json", "json_payload", default=None, help="JSON payload")
@click.option("--actor", default=None, help="Actor identifier")
@click.option("--trace-id", default=None, help="Trace ID for correlation")
def event_append(
    event_type: str,
    json_payload: str | None,
    actor: str | None,
    trace_id: str | None,
) -> None:
    """Append an event to the log."""
    config = load_config()
    from pg_tool.services.events import event_append as svc_event_append

    result = svc_event_append(config, event_type, json_payload, actor, trace_id)
    emit(result)
    if not result.get("ok"):
        raise SystemExit(1)


@event.command("tail")
@click.option("--type", "event_type", default=None, help="Filter by event type")
@click.option("--limit", default=50, help="Max events to return (default 50)")
def event_tail(event_type: str | None, limit: int) -> None:
    """Show recent events."""
    config = load_config()
    from pg_tool.services.events import event_tail as svc_event_tail

    result = svc_event_tail(config, event_type, limit)
    emit(result)
    if not result.get("ok"):
        raise SystemExit(1)


# ── backup ──────────────────────────────────────────────────────────


@cli.group()
def backup() -> None:
    """Database backup management."""


@backup.command("create")
@click.option("--out", required=True, help="Output path for .dump file")
def backup_create(out: str) -> None:
    """Create a custom-format backup using pg_dump."""
    config = load_config()
    from pg_tool.services.backup import create_backup

    result = create_backup(config, out)
    emit(result)
    if not result.get("ok"):
        raise SystemExit(3)
