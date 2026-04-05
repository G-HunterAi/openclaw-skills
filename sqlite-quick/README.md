# SQLite Quick Skill

Lightweight local SQLite database for caching, state management, and data persistence. Zero configuration required.

## What It Does

- **Key-Value Storage:** Store and retrieve any JSON-serializable data
- **Time Series:** Log metrics and events with timestamps
- **Task Queues:** Manage async jobs and workflows
- **Caching:** Store API responses with TTL (auto-expiry)
- **Local Persistence:** File-based storage, no server needed
- **Full SQL Access:** Write custom queries when needed

## Quick Start

```python
# Create database (auto-initializes)
db = create_database("mydb.db")

# Store value
set_key(db, "user_prefs", {"theme": "dark"})

# Retrieve value
prefs = get_key(db, "user_prefs")

# Close when done
close_database(db)
```

## Real Examples

### Cache API Responses

```python
db = create_database("cache.db", schema="cache-ttl")

# Cache for 1 hour
cache_with_ttl(db, "weather_NYC", {"temp": 72}, ttl_seconds=3600)

# Later: returns cached value if still valid
data = get_key(db, "weather_NYC")
```

### Store Agent State

```python
db = create_database("agent.db", schema="key-value")

# Save conversation state
set_key(db, "conversation_5", {
    "user_id": 123,
    "step": 2,
    "messages": ["Hello", "Hi there!"]
})

# Restore state later
state = get_key(db, "conversation_5")
```

### Track Metrics

```python
db = create_database("metrics.db", schema="time-series")

# Log metric
insert_metric(db, "cpu_usage", 65.2)

# Get average over last hour
avg = query(db,
    "SELECT AVG(value) FROM metrics WHERE timestamp > ?",
    [time.time() - 3600]
)[0][0]
```

### Queue Tasks

```python
db = create_database("jobs.db", schema="queue")

# Enqueue
enqueue(db, {"type": "email", "to": "user@example.com"})

# Process
task = dequeue(db)
if task:
    send_email(task["to"])
    mark_done(db, task["id"])
```

## Features

- Zero configuration - just create and use
- Pre-built schemas for common patterns
- WAL mode enabled for concurrency
- Automatic indexing for performance
- TTL support for automatic expiry
- Full SQL access when needed
- JSON data serialization
- Transaction support

## Schema Options

1. **key-value** (default) - Simple storage
2. **time-series** - Timestamped metrics
3. **queue** - Task management
4. **cache-ttl** - Expiring cache entries

## File Size

- Minimal overhead: 32KB per database
- Grows with data (text, JSON)
- Can be compacted with `vacuum_database(db)`

## When to Use

Great for:
- Caching and temporary data
- Agent state and memory
- Performance metrics
- Job queues
- User preferences
- Local development/testing

Not ideal for:
- Large datasets (>1GB)
- Multiple users simultaneously
- Complex distributed systems
- High-throughput writes (>1000/sec)

## Performance Tips

1. Use schema="time-series" for metrics
2. Enable WAL mode (default)
3. Create indexes for frequent queries
4. Batch inserts when possible
5. Use query_one() for single rows

## Integrations

Works with:
- agent-memory: Store conversational context
- people-memories: Cache user profiles
- mission-control: Persist workflow state
- postgres-advanced: Migrate to full database

## License

MIT License - See LICENSE file
