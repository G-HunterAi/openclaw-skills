# postgres-advanced

Production-grade PostgreSQL backbone for AI agents. Persistent storage, safe SQL execution, versioned schema migrations, agent memory, audit logging, health checks, and backups.

## Quick Start

1. **Set up PostgreSQL** (see SKILL.md Prerequisites section)
2. **Export your connection string:**
   ```bash
   export PG_DSN="postgresql://user:pass@host:5432/dbname?sslmode=require"
   ```
3. **Run migrations:**
   ```bash
   pg migrate up
   ```
4. **Verify health:**
   ```bash
   pg health
   ```

## Key Features

- **Persistent Storage**: JSONB agent memory with key-value semantics
- **Audit Logging**: Append-only event log with full query history
- **Safe SQL**: Blocked destructive DDL (DROP, ALTER, TRUNCATE), parameterized execution
- **Migrations**: Versioned schema management with rollback support
- **Health Checks**: Connectivity, latency, and server validation
- **Backups**: pg_dump-based backup creation

## When to Use

✓ Multi-agent systems needing shared state
✓ Audit trails and compliance logging
✓ Long-lived agent state across sessions
✓ Production deployments requiring durability

✗ Quick prototyping (use sqlite-quick)
✗ Key-value caching (use Redis)
✗ Document storage (use MongoDB)

## Core Commands

```bash
pg health                          # Validate connectivity
pg migrate up                      # Create core schema
pg mem set --namespace ns --key k --json '{"a":1}'
pg mem get --namespace ns --key k
pg event append --type e.type --json '{...}'
pg event tail --limit 10
pg query --sql "SELECT * FROM events" --params '[]'
pg backup create --out ./db.dump
```

## Documentation

- **SKILL.md** — Full reference with capabilities, prerequisites, error recovery
- **LICENSE** — MIT (2025-2026 G-HunterAi)

## Author

G-HunterAi
