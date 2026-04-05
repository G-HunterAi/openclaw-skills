# Database Schema Patterns

Common schema patterns for different use cases.

## 1. Key-Value Store

Simple storage for any data with JSON values.

```
Table: cache
- key (TEXT, PRIMARY KEY)
- value (TEXT, JSON)
- created (INTEGER, UNIX timestamp)
- updated (INTEGER, UNIX timestamp)
```

### Usage

```python
db = create_database("cache.db", schema="key-value")

# Store
set_key(db, "settings", {"theme": "dark", "language": "en"})

# Retrieve
settings = get_key(db, "settings")

# Update
set_key(db, "settings", {"theme": "light"})

# Delete
delete_key(db, "settings")

# List all keys
all_keys = query(db, "SELECT key FROM cache")
```

### Use Cases

- User preferences
- Application settings
- Cached API responses
- Session data
- User profiles

## 2. Time Series

Timestamped data points, optimized for range queries.

```
Table: metrics
- id (INTEGER, PRIMARY KEY)
- timestamp (INTEGER, UNIX timestamp, indexed)
- metric_name (TEXT, indexed)
- value (REAL)
- tags (TEXT, JSON)
```

### Usage

```python
db = create_database("metrics.db", schema="time-series")

# Insert metric
insert_metric(db, "cpu_usage", 65.2, tags={"host": "server1"})
insert_metric(db, "memory_usage", 45.8, tags={"host": "server1"})

# Query recent (last hour)
recent = query_metrics_since(db, time.time() - 3600)

# Query range
data = query_metrics_range(
    db,
    "cpu_usage",
    start=time.time() - 86400,
    end=time.time()
)

# Aggregate
avg = query(db,
    "SELECT AVG(value) FROM metrics WHERE metric_name = ?",
    ["cpu_usage"]
)
```

### Use Cases

- Performance metrics
- Event logs
- Sensor data
- Request latency tracking
- Resource utilization
- Stock prices
- Website traffic

## 3. Task Queue

FIFO queue with status tracking.

```
Table: queue
- id (INTEGER, PRIMARY KEY)
- task (TEXT, JSON)
- status (TEXT: pending, processing, done, failed)
- created (INTEGER, UNIX timestamp)
- processed_at (INTEGER, nullable)
- error_message (TEXT, nullable)
- retry_count (INTEGER)
```

### Usage

```python
db = create_database("jobs.db", schema="queue")

# Enqueue
enqueue(db, {"type": "email", "to": "user@example.com", "subject": "Welcome"})
enqueue(db, {"type": "scrape", "url": "example.com"})

# Dequeue (get next pending task)
task = dequeue(db)

# Process
if task:
    try:
        execute_task(task)
        mark_done(db, task["id"])
    except Exception as e:
        mark_failed(db, task["id"], error=str(e))

# Retry failed tasks
failed = query(db,
    "SELECT * FROM queue WHERE status = ? AND retry_count < 3",
    ["failed"]
)
for task in failed:
    retry_task(db, task["id"])
```

### Use Cases

- Email sending
- Data processing jobs
- Web scraping
- Image processing
- Report generation
- API integrations
- Batch operations

## 4. Cache with TTL

Key-value with automatic expiry.

```
Table: cache_ttl
- key (TEXT, PRIMARY KEY)
- value (TEXT, JSON)
- created (INTEGER, UNIX timestamp)
- ttl_seconds (INTEGER)
- expires_at (INTEGER, UNIX timestamp, indexed)
```

### Usage

```python
db = create_database("sessions.db", schema="cache-ttl")

# Store with expiry
cache_with_ttl(db, "session_xyz", {"user_id": 123}, ttl_seconds=3600)

# Retrieve (returns None if expired)
session = get_key(db, "session_xyz")

# Extend TTL
update_ttl(db, "session_xyz", ttl_seconds=7200)

# Clean expired
cleanup_expired(db)
```

### Use Cases

- Session management
- Login tokens
- Temporary tokens
- Rate limit tracking
- Short-lived cache
- Password reset tokens

## 5. Custom: Configuration Store

Hierarchical configuration.

```sql
CREATE TABLE IF NOT EXISTS config (
    namespace TEXT NOT NULL,
    key TEXT NOT NULL,
    value TEXT,  -- JSON
    created INTEGER,
    PRIMARY KEY (namespace, key)
);

CREATE INDEX idx_config_namespace ON config(namespace);
```

### Usage

```python
db = create_database("config.db")

# Store
execute(db,
    "INSERT OR REPLACE INTO config (namespace, key, value, created) VALUES (?, ?, ?, ?)",
    ["database", "host", '"localhost"', int(time.time())]
)

# Retrieve
config = query(db,
    "SELECT value FROM config WHERE namespace = ? AND key = ?",
    ["database", "host"]
)

# Get namespace
all_db_config = query(db,
    "SELECT key, value FROM config WHERE namespace = ?",
    ["database"]
)
```

## 6. Custom: User Activity Log

Track user actions with metadata.

```sql
CREATE TABLE IF NOT EXISTS activity_log (
    id INTEGER PRIMARY KEY,
    user_id TEXT NOT NULL,
    action TEXT NOT NULL,
    timestamp INTEGER NOT NULL,
    metadata TEXT,  -- JSON
    ip_address TEXT
);

CREATE INDEX idx_activity_user ON activity_log(user_id);
CREATE INDEX idx_activity_timestamp ON activity_log(timestamp);
```

### Usage

```python
def log_activity(db, user_id, action, metadata=None, ip=None):
    execute(db,
        """INSERT INTO activity_log
           (user_id, action, timestamp, metadata, ip_address)
           VALUES (?, ?, ?, ?, ?)""",
        [user_id, action, int(time.time()), json.dumps(metadata), ip]
    )

# Log
log_activity(db, "user123", "login", {"method": "password"})
log_activity(db, "user123", "view_page", {"page": "/dashboard"})

# Query user activity
activity = query(db,
    "SELECT * FROM activity_log WHERE user_id = ? ORDER BY timestamp DESC LIMIT 10",
    ["user123"]
)
```

## 7. Custom: Leaderboard

Top scores/rankings.

```sql
CREATE TABLE IF NOT EXISTS leaderboard (
    id INTEGER PRIMARY KEY,
    user_id TEXT UNIQUE NOT NULL,
    username TEXT NOT NULL,
    score INTEGER NOT NULL,
    updated INTEGER
);

CREATE INDEX idx_leaderboard_score ON leaderboard(score DESC);
```

### Usage

```python
def update_score(db, user_id, username, points):
    execute(db,
        """INSERT OR REPLACE INTO leaderboard
           (user_id, username, score, updated)
           VALUES (?, ?, ?, ?)""",
        [user_id, username, points, int(time.time())]
    )

def get_top_scores(db, limit=10):
    return query(db,
        "SELECT username, score FROM leaderboard ORDER BY score DESC LIMIT ?",
        [limit]
    )

# Update
update_score(db, "user1", "Alice", 9500)
update_score(db, "user2", "Bob", 8200)

# Get top 5
top = get_top_scores(db, 5)
```

## Migration Between Patterns

```python
# Start with key-value
db = create_database("data.db", schema="key-value")
set_key(db, "metrics_raw", [{"ts": 1000, "val": 50}])

# Decide to use time-series
db2 = create_database("metrics.db", schema="time-series")

# Migrate data
for item in get_key(db, "metrics_raw"):
    insert_metric(db2, "metric", item["val"], tags={})
```

## Choosing a Pattern

| Use Case | Pattern | Reason |
|----------|---------|--------|
| Settings, preferences | Key-value | Simple, flexible |
| Metrics, time-based data | Time-series | Indexed for range queries |
| Task processing | Queue | Built-in status tracking |
| Session/token storage | Cache-TTL | Auto-expiry |
| Custom data | Create custom schema | Full control |

## Performance Tips

1. **Indexes:** Time-series has pre-built indexes
2. **Batch Operations:** Insert multiple rows at once
3. **Cleanup:** Remove old data regularly
4. **VACUUM:** Compact database after deletes
5. **WAL Mode:** Already enabled for concurrency
