# Performance Tuning

Guide for optimizing SQLite performance.

## WAL Mode (Write-Ahead Logging)

Enabled by default for better concurrency:

```python
db = create_database("data.db", wal_mode=True)
```

### Benefits

- Separates reads and writes
- Multiple readers while writing
- Faster transaction commits
- Better recovery on crash

### Tradeoff

- Extra `-wal` and `-shm` files
- Slightly larger disk footprint

## Indexes

Indexes speed up queries but slow down writes.

### Create Indexes

```python
# Single column
create_index(db, "idx_name", "cache", "user_id")

# Composite (multi-column)
execute(db,
    "CREATE INDEX idx_metric_time ON metrics(metric_name, timestamp DESC)"
)

# Unique constraint
execute(db,
    "CREATE UNIQUE INDEX idx_user_email ON users(email)"
)

# Case-insensitive search
execute(db,
    "CREATE INDEX idx_name_ci ON users(LOWER(name))"
)
```

### When to Index

| Operation | Add Index? | Reason |
|-----------|-----------|--------|
| WHERE id = ? | Yes (already done) | Primary key is indexed |
| WHERE user_id = ? | Yes | Frequent lookups |
| WHERE timestamp > ? | Yes | Range queries |
| WHERE name LIKE ? | Maybe | Only for = or LIKE |
| ORDER BY score | Yes | Sorting large datasets |
| COUNT(*) | No | Full table scan needed |

### Query Plans

Check if index is used:

```python
# Analyze query
plan = query(db,
    "EXPLAIN QUERY PLAN SELECT * FROM cache WHERE user_id = ?",
    ["user123"]
)

print(plan)
# Look for "USING INDEX" to confirm index is used
```

## Batch Operations

Insert multiple rows efficiently:

```python
import time

# Slow: separate inserts
start = time.time()
for i in range(1000):
    set_key(db, f"key_{i}", f"value_{i}")
print(f"Individual inserts: {time.time() - start:.2f}s")

# Fast: batch insert with transaction
start = time.time()
begin_transaction(db)
try:
    for i in range(1000):
        set_key(db, f"key_{i}", f"value_{i}")
    commit(db)
except:
    rollback(db)
    raise
print(f"Batch insert: {time.time() - start:.2f}s")

# Even faster: raw SQL batch
start = time.time()
data = [(f"key_{i}", f"value_{i}") for i in range(1000)]
execute_many(db,
    "INSERT INTO cache (key, value) VALUES (?, ?)",
    data
)
print(f"Raw batch: {time.time() - start:.2f}s")
```

## Connection Pooling

Reuse connections for efficiency:

```python
# Create pool
pool = create_connection_pool("data.db", size=5)

# Use connection
with pool.acquire() as db:
    result = query(db, "SELECT * FROM cache")

# Connections auto-return to pool
```

## Query Optimization

### 1. Use LIMIT

Stop early for limited results:

```python
# Slow: loads all
results = query(db, "SELECT * FROM metrics WHERE value > 100")

# Fast: only needed rows
results = query(db,
    "SELECT * FROM metrics WHERE value > 100 LIMIT 10"
)
```

### 2. Select Specific Columns

Reduce data transfer:

```python
# Slow: all columns
query(db, "SELECT * FROM users WHERE active = 1")

# Fast: only needed
query(db, "SELECT id, name FROM users WHERE active = 1")
```

### 3. Filter Early

```python
# Slow: load then filter
results = [r for r in query(db, "SELECT * FROM logs") if r['level'] == 'ERROR']

# Fast: filter in database
results = query(db, "SELECT * FROM logs WHERE level = ?", ['ERROR'])
```

### 4. Avoid DISTINCT

```python
# Slow
query(db, "SELECT DISTINCT user_id FROM cache")

# Fast: with index
query(db, "SELECT user_id FROM cache GROUP BY user_id")
```

## Transaction Optimization

Batch multiple operations:

```python
# Slow: each operation commits separately
for item in items:
    set_key(db, item['key'], item['value'])

# Fast: single transaction
begin_transaction(db)
try:
    for item in items:
        set_key(db, item['key'], item['value'])
    commit(db)
except:
    rollback(db)
    raise
```

## Vacuuming

Reclaim space after deletes:

```python
# After large deletes
delete_results = execute(db, "DELETE FROM cache WHERE created < ?", [cutoff_time])

# Compact database
vacuum_database(db)

# Check size reduction
before = os.path.getsize("data.db")
vacuum_database(db)
after = os.path.getsize("data.db")
print(f"Freed {before - after} bytes")
```

## Analyze Statistics

Help query planner optimize:

```python
# Generate statistics
execute(db, "ANALYZE")

# Now queries run faster with better index choices
# Re-run after major data changes
```

## PRAGMA Settings

Fine-tune SQLite behavior:

```python
# Cache size (memory for page cache, in KB)
execute(db, "PRAGMA cache_size = -64000")  # 64MB

# Synchronous mode (balance between safety and speed)
execute(db, "PRAGMA synchronous = NORMAL")  # Default FULL

# Journal mode (use WAL instead)
execute(db, "PRAGMA journal_mode = WAL")

# Busy timeout (wait for lock)
execute(db, "PRAGMA busy_timeout = 5000")  # 5 seconds

# Check configuration
config = query(db, "PRAGMA compile_options")
```

## Performance Monitoring

```python
def get_db_stats(db):
    """Get database statistics"""
    size = get_database_size(db)
    count = query_one(db, "SELECT COUNT(*) as cnt FROM cache")
    return {
        "size_bytes": size,
        "rows": count['cnt'],
        "size_mb": size / (1024 * 1024)
    }

stats = get_db_stats(db)
print(f"Database: {stats['size_mb']:.2f}MB with {stats['rows']} rows")
```

## Slow Query Monitoring

```python
import time

def slow_query(db, sql, params, threshold_ms=100):
    """Execute query and warn if slow"""
    start = time.time()
    result = query(db, sql, params)
    elapsed = (time.time() - start) * 1000

    if elapsed > threshold_ms:
        print(f"SLOW QUERY ({elapsed:.1f}ms): {sql}")

    return result
```

## Scaling Beyond SQLite

Migrate to PostgreSQL when:

- Dataset > 1GB
- Concurrent writes > 10/second
- Multiple applications access database
- Need advanced features (JSON, arrays, etc.)

Use `postgres-advanced` skill for migration help.

## Benchmarking

```python
import timeit

def benchmark_operation(db, operation, iterations=1000):
    def run():
        operation(db)

    elapsed = timeit.timeit(run, number=iterations)
    ops_per_sec = iterations / elapsed

    print(f"{operations}: {ops_per_sec:.0f} ops/sec")

# Benchmark
benchmark_operation(db, lambda d: set_key(d, "test", {"val": 123}))
```

## Common Bottlenecks

| Problem | Solution |
|---------|----------|
| Slow reads | Add index on WHERE columns |
| Slow writes | Batch operations, transaction |
| Lock contention | WAL mode, connection pooling |
| High disk usage | VACUUM regularly |
| Memory usage | Reduce cache_size pragma |
| Slow JOIN | Add index on join columns |

## Tips Summary

1. Enable WAL mode
2. Use indexes for frequent queries
3. Batch writes with transactions
4. LIMIT results when possible
5. VACUUM after deletes
6. ANALYZE for statistics
7. Monitor slow queries
8. Use connection pooling
9. Filter early in WHERE
10. Know when to migrate to PostgreSQL
