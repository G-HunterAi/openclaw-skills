# SQLite Patterns: Advanced Techniques

Deep dive into SQLite best practices for production Python CLI tools.

---

## Explicit Transaction Semantics

The golden scaffold's `db.py` uses context managers to make transactions explicit:

```python
with Database(db_path) as db:
    db.execute("INSERT INTO items (name) VALUES (?)", ("x",))
    db.fetchall("SELECT * FROM items")
    # Auto-commit on success
```

On exception, the context manager rolls back:

```python
with Database(db_path) as db:
    db.execute("INSERT INTO items (name) VALUES (?)", ("x",))
    raise Exception("oops")
    # Rolls back on exception
```

**Why:** Explicit semantics prevent accidental implicit commits. All-or-nothing logic is clear.

---

## WAL Mode for Concurrency

The golden scaffold enables WAL (Write-Ahead Logging):

```python
self.conn.execute("PRAGMA journal_mode=WAL;")
```

**Benefits:**
- Readers don't block writers
- Writers don't block readers (except at checkpoint)
- Multiple readers concurrent

**Tradeoff:** WAL requires write permission to checkpoint files in the DB directory.

**When to use:**
- ✓ Multi-threaded or multi-process access
- ✓ Local filesystem (not network shares)
- ✗ USB drives or network mounts (stick with DELETE journal mode)

---

## Foreign Keys Enforced

```python
self.conn.execute("PRAGMA foreign_keys=ON;")
```

Ensures referential integrity. Example:

```sql
CREATE TABLE projects (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL
);

CREATE TABLE tasks (
  id INTEGER PRIMARY KEY,
  project_id INTEGER NOT NULL,
  name TEXT NOT NULL,
  FOREIGN KEY(project_id) REFERENCES projects(id)
);

-- Fails if project_id doesn't exist
INSERT INTO tasks (project_id, name) VALUES (999, "Task");
```

**Why:** Catches data inconsistency bugs early.

---

## Busy Timeout for Lock Contention

```python
self.conn.execute("PRAGMA busy_timeout=5000;")  # 5 seconds
```

When one process locks the DB, others wait up to 5 seconds instead of failing immediately.

**Use case:** Multiple CLI invocations running in parallel.

---

## Parameterized Queries (Always!)

**WRONG:**
```python
name = "O'Brien"  # Has a quote!
db.execute(f"SELECT * FROM people WHERE name = '{name}'")
# Syntax error: unmatched quote
```

**RIGHT:**
```python
db.execute("SELECT * FROM people WHERE name = ?", (name,))
```

SQLite sees the value `O'Brien` as data, not SQL syntax.

---

## Row Factory for Dict-Like Access

```python
self.conn.row_factory = sqlite3.Row
```

Turns rows into dict-like objects:

```python
row = db.fetchone("SELECT id, name FROM items WHERE id = ?", (1,))
print(row["id"])      # Works
print(row["name"])    # Works
print(row[0])         # Also works (tuple-style)
```

Without this, rows are plain tuples and you'd use `row[0]`, `row[1]`.

---

## Schema Migrations (Simple Pattern)

For a CLI tool that evolves, track schema versions:

```python
class Database:
    # ... existing code ...

    def apply_migrations(self) -> None:
        """Apply all pending migrations."""
        # Create migrations table if missing
        self.execute(
            """
            CREATE TABLE IF NOT EXISTS schema_version (
              id INTEGER PRIMARY KEY,
              version INTEGER UNIQUE NOT NULL,
              applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        # Get current version
        row = self.fetchone("SELECT MAX(version) as v FROM schema_version")
        current_version = row["v"] or 0

        # Define migrations
        migrations = {
            1: """
                CREATE TABLE IF NOT EXISTS items (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """,
            2: """
                ALTER TABLE items ADD COLUMN status TEXT DEFAULT 'active'
            """,
        }

        # Apply pending migrations in order
        for version in sorted(migrations.keys()):
            if version > current_version:
                self.execute(migrations[version])
                self.execute(
                    "INSERT INTO schema_version (version) VALUES (?)",
                    (version,)
                )
```

Use in `cli.py`:

```python
@cli.command()
def init(ctx):
    config = ctx.obj["config"]
    db_path = config.data_dir / "data.db"
    with Database(db_path) as db:
        db.apply_migrations()
    click.echo("Initialized")
```

---

## Indexes for Performance

If you're doing frequent lookups on a column, add an index:

```python
self.execute("CREATE INDEX IF NOT EXISTS idx_items_name ON items(name)")
```

For compound queries:

```python
self.execute(
    "CREATE INDEX IF NOT EXISTS idx_items_status_created "
    "ON items(status, created_at DESC)"
)
```

**Cost:** Slightly slower writes, faster reads. Use only if reads are bottleneck.

---

## Transactions for Consistency

For multi-step operations that must all succeed or all fail:

```python
def transfer_balance(self, from_user: int, to_user: int, amount: float) -> None:
    """Transfer amount from one user to another (all-or-nothing)."""
    # Begin explicit transaction
    self.execute("BEGIN")
    try:
        # Deduct from source
        self.execute(
            "UPDATE users SET balance = balance - ? WHERE id = ?",
            (amount, from_user)
        )
        # Add to dest
        self.execute(
            "UPDATE users SET balance = balance + ? WHERE id = ?",
            (amount, to_user)
        )
        # Log the transfer
        self.execute(
            "INSERT INTO transfers (from_id, to_id, amount) VALUES (?, ?, ?)",
            (from_user, to_user, amount)
        )
        # Commit on success
        self.execute("COMMIT")
    except Exception:
        # Rollback on any error
        self.execute("ROLLBACK")
        raise
```

Or use context managers (simpler):

```python
with Database(db_path) as db:
    db.execute("UPDATE users SET balance = balance - ? WHERE id = ?", ...)
    db.execute("UPDATE users SET balance = balance + ? WHERE id = ?", ...)
    db.execute("INSERT INTO transfers ...")
    # Auto-commit on exit
```

---

## Checking Data Integrity

Before shipping, verify your schema:

```python
def check_schema(db: Database) -> bool:
    """Verify schema is as expected."""
    tables = db.fetchall(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite%'"
    )
    table_names = [t["name"] for t in tables]

    expected = ["items", "schema_version"]
    if set(expected).issubset(set(table_names)):
        return True
    else:
        missing = set(expected) - set(table_names)
        print(f"Missing tables: {missing}")
        return False
```

---

## Embedding Binary Data

For storing binary blobs (images, documents):

```python
import base64

# Store
binary_data = open("image.png", "rb").read()
b64_encoded = base64.b64encode(binary_data).decode("utf-8")
db.execute(
    "INSERT INTO assets (name, data) VALUES (?, ?)",
    ("image.png", b64_encoded)
)

# Retrieve
row = db.fetchone("SELECT data FROM assets WHERE name = ?", ("image.png",))
binary_data = base64.b64decode(row["data"])
```

Or store as BLOB directly:

```python
db.execute(
    "INSERT INTO assets (name, data) VALUES (?, ?)",
    ("image.png", binary_data)  # SQLite handles BLOB
)
```

---

## Backup and Restore

Using `iterdump()`:

```python
def backup_to_sql(source_db: Path, dest_file: Path) -> None:
    """Dump DB as SQL statements."""
    with sqlite3.connect(source_db) as conn:
        with open(dest_file, "w") as f:
            for line in conn.iterdump():
                f.write(f"{line}\n")

def restore_from_sql(sql_file: Path, dest_db: Path) -> None:
    """Restore from SQL dump."""
    with sqlite3.connect(dest_db) as conn:
        with open(sql_file, "r") as f:
            conn.executescript(f.read())
        conn.commit()
```

---

## Connection Pooling (For Heavy Use)

If a single CLI has many concurrent operations (rare):

```python
from queue import Queue
from threading import Lock

class DatabasePool:
    def __init__(self, db_path: Path, pool_size: int = 5):
        self.pool = Queue(maxsize=pool_size)
        for _ in range(pool_size):
            conn = sqlite3.connect(db_path)
            self.pool.put(conn)

    def get_connection(self):
        return self.pool.get(timeout=5)

    def return_connection(self, conn):
        self.pool.put(conn)
```

**Most CLI tools don't need this.** Stick with the golden scaffold's single-connection pattern.

---

## VACUUM for Cleanup

After lots of deletes, reclaim space:

```python
db.execute("VACUUM")
```

Rebuilds the DB file, removing unused space. Locks the DB during operation.

---

## Limits & Constraints

Validate at schema level:

```sql
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL CHECK(length(name) > 0 AND length(name) <= 255),
    priority INTEGER CHECK(priority BETWEEN 1 AND 3),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

SQLite enforces these constraints on INSERT/UPDATE.

---

## Summary

| Pattern | When to Use | Impact |
|---------|------------|--------|
| WAL mode | Multi-process access | Faster concurrent reads/writes |
| Foreign keys | Related data | Prevents orphaned records |
| Busy timeout | Parallel CLI invocations | Fewer lock contention errors |
| Parameterized SQL | Always | Prevents SQL injection |
| Row factory | Readability | Dict-like row access |
| Migrations | Schema evolution | Version history, safe upgrades |
| Indexes | Read-heavy queries | Faster SELECT, slower write |
| Explicit transactions | Multi-step operations | All-or-nothing semantics |
| CHECK constraints | Data validation | Enforced at DB level |
| VACUUM | After many deletes | Reclaim disk space |
