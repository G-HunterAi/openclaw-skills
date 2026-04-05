# Database Migrations & Schema Evolution

Guide for evolving your database schema over time.

## Adding Columns

When you need to add a new column to an existing table:

```python
db = create_database("app.db")

# Get current schema
schema = get_database_schema(db)
print(schema)

# Add new column
alter_table(db, "cache", "ADD COLUMN last_accessed INTEGER")

# Verify
schema = get_database_schema(db)
```

## Migration File Format

Create a `migrations/` directory:

```
migrations/
  001_initial_schema.sql
  002_add_user_tracking.sql
  003_add_indexes.sql
```

### Example: Add User Tracking

File: `migrations/002_add_user_tracking.sql`

```sql
-- Add columns to track user data
ALTER TABLE cache ADD COLUMN user_id TEXT;
ALTER TABLE cache ADD COLUMN access_count INTEGER DEFAULT 0;

-- Create index for user lookups
CREATE INDEX idx_cache_user_id ON cache(user_id);
```

### Migration Runner

```python
def run_migrations(db, migrations_dir="migrations"):
    import os
    import glob

    migration_files = sorted(glob.glob(f"{migrations_dir}/*.sql"))

    for migration_file in migration_files:
        # Check if already run
        migration_name = os.path.basename(migration_file)
        if is_migration_applied(db, migration_name):
            continue

        # Run migration
        with open(migration_file, 'r') as f:
            sql = f.read()

        print(f"Running {migration_name}...")
        execute_migration(db, sql)
        mark_migration_applied(db, migration_name)

def is_migration_applied(db, name):
    result = query(db,
        "SELECT COUNT(*) FROM migrations WHERE name = ?",
        [name]
    )
    return result[0][0] > 0

def mark_migration_applied(db, name):
    execute(db,
        "INSERT INTO migrations (name, applied_at) VALUES (?, ?)",
        [name, int(time.time())]
    )
```

## Common Migration Patterns

### 1. Rename Column

SQLite doesn't support direct rename. Use these steps:

```python
# Step 1: Create new column
alter_table(db, "users", "ADD COLUMN full_name TEXT")

# Step 2: Copy data
execute(db,
    "UPDATE users SET full_name = first_name || ' ' || last_name"
)

# Step 3: Drop old columns (if supported in your version)
# Note: SQLite < 3.35 doesn't support DROP COLUMN, create new table instead
```

### 2. Create New Table Schema

For complex changes, create a new table and migrate:

```python
# Create new table with better schema
execute(db, """
    CREATE TABLE users_v2 (
        id INTEGER PRIMARY KEY,
        username TEXT UNIQUE NOT NULL,
        email TEXT NOT NULL,
        created INTEGER NOT NULL,
        updated INTEGER NOT NULL
    )
""")

# Copy data from old table
execute(db,
    "INSERT INTO users_v2 SELECT id, name, email, created, created FROM users"
)

# Drop old table
execute(db, "DROP TABLE users")

# Rename new table
execute(db, "ALTER TABLE users_v2 RENAME TO users")
```

### 3. Add Index

```python
# Improve query performance
create_index(db, "cache_user_id", "cache", "user_id")

# Composite index for multi-column queries
execute(db,
    "CREATE INDEX idx_metrics_name_ts ON metrics(metric_name, timestamp DESC)"
)
```

### 4. Change Data Type

Since SQLite has loose typing, this is usually safe:

```python
# If you used TEXT for numbers before
execute(db,
    "UPDATE config SET value = CAST(value AS INTEGER) WHERE namespace = 'numbers'"
)
```

## Database Versioning

Track schema version in application:

```python
def init_database(db_path):
    db = create_database(db_path)

    # Check version
    version = get_schema_version(db)

    if version < 1:
        initialize_v1_schema(db)
    if version < 2:
        migrate_to_v2(db)
    if version < 3:
        migrate_to_v3(db)

    return db

def get_schema_version(db):
    try:
        result = query_one(db,
            "SELECT value FROM config WHERE namespace = 'schema' AND key = 'version'"
        )
        return int(result['value']) if result else 0
    except:
        return 0

def set_schema_version(db, version):
    execute(db,
        "INSERT OR REPLACE INTO config (namespace, key, value) VALUES (?, ?, ?)",
        ["schema", "version", str(version)]
    )
```

## Data Cleanup

Remove old data when changing schema:

```python
# Delete expired cache entries
def cleanup_expired_cache(db):
    result = execute(db,
        "DELETE FROM cache_ttl WHERE expires_at < ?",
        [int(time.time())]
    )
    return result['rows_affected']

# Archive old metrics (monthly retention)
def archive_old_metrics(db, days=30):
    cutoff = int(time.time()) - (days * 86400)

    # Copy to archive table
    execute(db,
        "INSERT INTO metrics_archive SELECT * FROM metrics WHERE timestamp < ?",
        [cutoff]
    )

    # Delete from main table
    execute(db,
        "DELETE FROM metrics WHERE timestamp < ?",
        [cutoff]
    )

    # Compact
    vacuum_database(db)
```

## Zero-Downtime Migration

For production databases:

```python
def migrate_with_shadow_table(db):
    # Create shadow table with new schema
    execute(db, """
        CREATE TABLE cache_shadow AS
        SELECT * FROM cache
        WHERE 0  -- Empty table with same schema
    """)

    # Add new column
    execute(db,
        "ALTER TABLE cache_shadow ADD COLUMN version INTEGER DEFAULT 1"
    )

    # Copy data
    execute(db,
        "INSERT INTO cache_shadow SELECT id, key, value, created, updated, 1 FROM cache"
    )

    # Verify count matches
    old_count = query_one(db, "SELECT COUNT(*) as cnt FROM cache")
    new_count = query_one(db, "SELECT COUNT(*) as cnt FROM cache_shadow")

    if old_count['cnt'] == new_count['cnt']:
        # Safe to swap
        execute(db, "DROP TABLE cache")
        execute(db, "ALTER TABLE cache_shadow RENAME TO cache")
        print("Migration successful")
    else:
        # Rollback
        execute(db, "DROP TABLE cache_shadow")
        print("Migration failed")
```

## Rollback Strategy

Always have a rollback plan:

```python
def backup_before_migration(db, backup_path):
    import shutil
    shutil.copy(db.path, backup_path)

def restore_from_backup(db, backup_path):
    import shutil
    shutil.copy(backup_path, db.path)

# Usage
backup_before_migration(db, "backup_2026_03_21.db")

try:
    run_migrations(db)
except Exception as e:
    print(f"Migration failed: {e}")
    restore_from_backup(db, "backup_2026_03_21.db")
```

## Export Before Large Changes

```python
def export_data(db, output_file):
    """Export all data as JSON for safety"""
    export_to_json(db, output_file)

def import_data(db, input_file):
    """Restore from export"""
    import_from_json(db, input_file)

# Before risky migration
export_data(db, "export_before_migration.json")
```

## Testing Migrations

Create a test database:

```python
import tempfile

def test_migration():
    # Create test DB with sample data
    with tempfile.NamedTemporaryFile(suffix=".db") as tmp:
        test_db = create_database(tmp.name)

        # Add sample data
        set_key(test_db, "test", {"value": 123})

        # Run migration
        run_migrations(test_db)

        # Verify
        assert get_key(test_db, "test") == {"value": 123}
        print("Migration test passed!")
```

## Monitoring Schema Changes

Log all migrations:

```python
def log_migration(db, name, status, details=""):
    execute(db,
        """INSERT INTO migration_log
           (name, status, timestamp, details)
           VALUES (?, ?, ?, ?)""",
        [name, status, int(time.time()), details]
    )

# View migration history
history = query(db,
    "SELECT name, status, timestamp FROM migration_log ORDER BY timestamp DESC LIMIT 10"
)
```
