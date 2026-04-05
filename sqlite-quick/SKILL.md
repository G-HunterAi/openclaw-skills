---
name: sqlite-quick
version: 1.0.0
description: >
  Lightweight local SQLite database for agent state, caching, and small datasets. Zero-config, file-based, works everywhere. Use this skill when the user needs a quick local database, key-value storage, caching, queuing, or lightweight persistence. Also trigger for "sqlite", "local database", "cache", "key-value store", "lightweight storage", or when a task needs simple persistence without a full database server.
author: G-HunterAi
license: MIT
tags: [sqlite, database, storage, cache, persistence]
platforms: [all]
category: infrastructure
metadata:
  clawdbot:
    emoji: "🗃️"
    requires:
      bins: [python3]
---

# SQLite Quick Skill

Lightweight local SQLite database for caching, state management, and data persistence. Zero-config, file-based, works everywhere.

## When to Use / When NOT to Use

**Use for:**
- Local agent state and conversation history
- Caching API responses and temporary data
- Small datasets (< 1GB) with simple queries
- Zero-config persistence without server setup
- Development, testing, and prototyping

**NOT for:**
- Production multi-user systems (use postgres-advanced)
- Large datasets over 1GB requiring complex queries
- Concurrent write-heavy workloads needing advanced locking

## Quick Start

### Initialize Database

```python
db = create_database("cache.db")
```

Creates `cache.db` in current directory. File-based, no server needed.

### Key-Value Storage

```python
# Store value
set_key(db, "user_123_prefs", {"theme": "dark", "lang": "en"})

# Retrieve value
prefs = get_key(db, "user_123_prefs")

# Delete value
delete_key(db, "user_123_prefs")

# Check if key exists
exists(db, "user_123_prefs")
```

### Simple Queries

```python
# Execute SQL
results = query(db, "SELECT * FROM cache WHERE key LIKE ?", ["%user_%"])

# Execute with no results
execute(db, "DELETE FROM cache WHERE created < ?", [time.time() - 86400])

# Get single row
row = query_one(db, "SELECT * FROM cache WHERE key = ?", ["settings"])
```

## Pre-Built Schema Patterns

### 1. Key-Value Store (Default)

```
Table: cache
- key (TEXT, PRIMARY KEY)
- value (JSON)
- created (UNIX timestamp)
- expires (UNIX timestamp, optional)
```

**Use for:** Settings, preferences, user data, cached API responses.

```python
db = create_database("cache.db", schema="key-value")
set_key(db, "api_response_weather", {"temp": 72, "condition": "sunny"})
```

### 2. Time Series

```
Table: metrics
- timestamp (UNIX timestamp)
- metric_name (TEXT)
- value (FLOAT)
- tags (JSON)
```

**Use for:** Performance metrics, event logs, sensor data.

```python
db = create_database("metrics.db", schema="time-series")
insert_metric(db, "cpu_usage", 65.2, tags={"host": "server1"})

# Query last hour
recent = query_metrics_since(db, time.time() - 3600)
```

### 3. Queue

```
Table: queue
- id (INTEGER, PRIMARY KEY)
- task (JSON)
- status (TEXT: pending, processing, done, failed)
- created (UNIX timestamp)
- retry_count (INTEGER)
```

**Use for:** Task queues, job processing, async work.

```python
db = create_database("jobs.db", schema="queue")

# Enqueue task
enqueue(db, {"type": "email", "to": "user@example.com"})

# Get next pending task
task = dequeue(db)

# Mark done
mark_done(db, task["id"])
```

### 4. Cache with TTL

```
Table: cache_ttl
- key (TEXT, PRIMARY KEY)
- value (JSON)
- created (UNIX timestamp)
- ttl_seconds (INTEGER)
- expires_at (UNIX timestamp, computed)
```

**Use for:** Session data, temporary results, cache with auto-expiry.

```python
db = create_database("sessions.db", schema="cache-ttl")

# Store with 1-hour expiry
cache_with_ttl(db, "session_abc", {"user_id": 123}, ttl_seconds=3600)

# Expired entries are automatically ignored
session = get_key(db, "session_abc")  # Returns None if expired
```

## Real-World Examples

### Agent Memory

```python
db = create_database("agent_memory.db", schema="key-value")

# Store conversation context
set_key(db, "conversation_state", {
    "user_id": 123,
    "step": 2,
    "data": {"name": "Alice", "email": "alice@example.com"}
})

# Retrieve later
state = get_key(db, "conversation_state")
print(f"User: {state['data']['name']}")
```

### Performance Monitoring

```python
db = create_database("perf.db", schema="time-series")
import time

# Log metrics periodically
for i in range(10):
    insert_metric(db, "request_time_ms", 150 + i*5)
    time.sleep(1)

# Analyze
avg = query(db, "SELECT AVG(value) as avg FROM metrics WHERE metric_name = ?", ["request_time_ms"])
print(f"Average response: {avg[0]['avg']:.2f}ms")
```

### Task Queue

```python
db = create_database("tasks.db", schema="queue")

# Add tasks
enqueue(db, {"type": "scrape", "url": "example.com/page1"})
enqueue(db, {"type": "scrape", "url": "example.com/page2"})

# Process
while True:
    task = dequeue(db)
    if not task:
        break
    try:
        result = scrape_url(task["url"])
        mark_done(db, task["id"])
    except Exception as e:
        mark_failed(db, task["id"], error=str(e))
```

### API Response Caching

```python
db = create_database("api_cache.db", schema="cache-ttl")

def get_weather(city):
    cache_key = f"weather_{city}"

    # Check cache first
    cached = get_key(db, cache_key)
    if cached:
        return cached

    # Fetch from API
    response = fetch_weather_api(city)

    # Cache for 1 hour
    cache_with_ttl(db, cache_key, response, ttl_seconds=3600)
    return response

# First call: fetches from API
print(get_weather("NYC"))

# Second call (within 1 hour): returns cached
print(get_weather("NYC"))
```

## WAL Mode (Optimized for Concurrency)

Enabled by default for better performance:

```python
db = create_database("data.db", wal_mode=True)
```

Benefits:
- Better concurrent read/write performance
- Automatic checkpointing
- Faster commits

## Common Operations

### Check Database Size

```python
size = get_database_size(db)
print(f"Database: {size / 1024:.2f} KB")
```

### Clear Cache

```python
clear_cache(db)  # Delete all key-value entries
```

### Export Data

```python
export_to_json(db, "backup.json")
import_from_json(db, "backup.json")
```

### Compact Database

```python
vacuum_database(db)  # Reduces file size
```

## Indexes for Performance

Pre-built indexes for common queries:

```python
# Time-series queries are indexed on timestamp
db = create_database("metrics.db", schema="time-series")

# These are fast:
query_metrics_since(db, start_timestamp)
query_metrics_range(db, start, end)
```

## Works Well With

- **postgres-advanced** — SQLite for dev/testing, Postgres for production scaling
- **agent-memory** — Default local storage backend for persistent conversation state
- **people-memories** — Store user profiles and preferences with local persistence
- **mission-control** — Lightweight task queue and workflow state storage

## When to Upgrade

Use `sqlite-quick` for:
- Cache and temporary data
- Single-user/single-process access
- Datasets < 100MB
- Simple queries without complex joins
- Local development and testing

**Upgrade to `postgres-advanced` when:**
- Multiple concurrent users
- Dataset > 1GB
- Complex queries with many joins
- Need distributed access
- Need advanced features (replication, partitioning)

## Error Handling

```python
try:
    set_key(db, "data", {"value": 123})
except DatabaseLockedError:
    print("Database locked, retry later")
except DatabaseError as e:
    print(f"Error: {e}")
finally:
    close_database(db)
```

## Integration Points

- **agent-memory**: Store conversation state and context
- **people-memories**: Cache user profiles and preferences
- **postgres-advanced**: Migrate historical data
- **mission-control**: Store workflow state and logs

## Limitations

- Single machine only (no network access)
- SQLite handles ~5 concurrent writers
- Not suitable for very large datasets (100GB+)
- No built-in replication

## See Also

- [Schema Patterns](references/patterns.md)
- [Database Migrations](references/migration.md)
- [Performance Tuning](references/performance.md)
- [db-init.sh Script](scripts/db-init.sh)
