#!/bin/bash

# SQLite Database Initialization Script
# Initialize a new SQLite database with predefined schema

set -e

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

# Database file path
DB_FILE="${1:-.}/app.db"
SCHEMA="${2:-key-value}"

echo "Initializing SQLite database..."
echo "Path: $DB_FILE"
echo "Schema: $SCHEMA"

# Create database and initialize
python3 << EOF
import sqlite3
import json
import time

conn = sqlite3.connect("$DB_FILE")
cursor = conn.cursor()

print(f"Creating database: $DB_FILE")

# Initialize based on schema type
schema_type = "$SCHEMA"

if schema_type == "key-value":
    print("Creating key-value schema...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cache (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL,
            created INTEGER NOT NULL,
            updated INTEGER NOT NULL
        )
    """)
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_created ON cache(created)")

    # Insert sample
    cursor.execute(
        "INSERT OR IGNORE INTO cache (key, value, created, updated) VALUES (?, ?, ?, ?)",
        ["_init_marker", json.dumps({"initialized": True}), int(time.time()), int(time.time())]
    )
    print("✓ Key-value schema created")

elif schema_type == "time-series":
    print("Creating time-series schema...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS metrics (
            id INTEGER PRIMARY KEY,
            timestamp INTEGER NOT NULL,
            metric_name TEXT NOT NULL,
            value REAL NOT NULL,
            tags TEXT
        )
    """)
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_metric_name ON metrics(metric_name)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_timestamp ON metrics(timestamp DESC)")

    # Insert sample
    cursor.execute(
        "INSERT INTO metrics (timestamp, metric_name, value, tags) VALUES (?, ?, ?, ?)",
        [int(time.time()), "test_metric", 0.0, json.dumps({"source": "init"})]
    )
    print("✓ Time-series schema created")

elif schema_type == "queue":
    print("Creating queue schema...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS queue (
            id INTEGER PRIMARY KEY,
            task TEXT NOT NULL,
            status TEXT DEFAULT 'pending',
            created INTEGER NOT NULL,
            processed_at INTEGER,
            error_message TEXT,
            retry_count INTEGER DEFAULT 0
        )
    """)
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_status ON queue(status)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_created ON queue(created)")
    print("✓ Queue schema created")

elif schema_type == "cache-ttl":
    print("Creating cache-ttl schema...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cache_ttl (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL,
            created INTEGER NOT NULL,
            ttl_seconds INTEGER NOT NULL,
            expires_at INTEGER NOT NULL
        )
    """)
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_expires_at ON cache_ttl(expires_at)")

    # Insert sample
    cursor.execute(
        "INSERT OR IGNORE INTO cache_ttl (key, value, created, ttl_seconds, expires_at) VALUES (?, ?, ?, ?, ?)",
        ["_init_marker", json.dumps({"initialized": True}), int(time.time()), 3600, int(time.time()) + 3600]
    )
    print("✓ Cache-TTL schema created")

else:
    print(f"Unknown schema: {schema_type}")
    exit(1)

# Create metadata table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS migrations (
        id INTEGER PRIMARY KEY,
        name TEXT UNIQUE NOT NULL,
        applied_at INTEGER NOT NULL
    )
""")

# Enable WAL mode
cursor.execute("PRAGMA journal_mode = WAL")
wal_result = cursor.fetchone()[0]
print(f"✓ WAL mode: {wal_result}")

# Set pragmas for better performance
cursor.execute("PRAGMA synchronous = NORMAL")
cursor.execute("PRAGMA cache_size = -64000")  # 64MB

conn.commit()
conn.close()

print(f"✓ Database initialized successfully at: $DB_FILE")
EOF

# Verify database
if [ -f "$DB_FILE" ]; then
    SIZE=$(du -h "$DB_FILE" | cut -f1)
    echo "✓ Database file size: $SIZE"
    echo ""
    echo "Next steps:"
    echo "1. Review schema in: $DB_FILE"
    echo "2. See schema patterns: $PROJECT_DIR/references/patterns.md"
    echo "3. Performance tips: $PROJECT_DIR/references/performance.md"
    exit 0
else
    echo "✗ Failed to create database"
    exit 1
fi
