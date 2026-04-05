#!/bin/bash

# memory-init.sh
# Initialize agent-memory storage and database
# Creates default directory structure and empty SQLite database

set -e

# Configuration
MEMORY_STORAGE_PATH="${MEMORY_STORAGE_PATH:-$HOME/.config/agent-memory}"
MEMORY_DB_PATH="${MEMORY_DB_PATH:-$MEMORY_STORAGE_PATH/memory.db}"
MEMORY_AUDIT_LOG="${MEMORY_AUDIT_LOG:-$MEMORY_STORAGE_PATH/audit.log}"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${YELLOW}Initializing agent-memory...${NC}"
echo "Storage path: $MEMORY_STORAGE_PATH"
echo ""

# Create directory structure
if [ ! -d "$MEMORY_STORAGE_PATH" ]; then
  echo -e "${GREEN}Creating directory:${NC} $MEMORY_STORAGE_PATH"
  mkdir -p "$MEMORY_STORAGE_PATH"
  chmod 700 "$MEMORY_STORAGE_PATH"  # rwx------
else
  echo -e "${YELLOW}Directory already exists:${NC} $MEMORY_STORAGE_PATH"
fi

# Check if database already exists
if [ -f "$MEMORY_DB_PATH" ]; then
  echo -e "${YELLOW}Database already exists:${NC} $MEMORY_DB_PATH"
  echo ""
  echo -e "${YELLOW}Verify database integrity...${NC}"

  # Quick integrity check
  if sqlite3 "$MEMORY_DB_PATH" "PRAGMA integrity_check;" > /dev/null 2>&1; then
    echo -e "${GREEN}✓ Database integrity OK${NC}"
  else
    echo -e "${RED}✗ Database corruption detected!${NC}"
    echo "Run: memory repair"
    exit 1
  fi
else
  echo -e "${GREEN}Creating database:${NC} $MEMORY_DB_PATH"

  # Initialize SQLite with memory schema
  sqlite3 "$MEMORY_DB_PATH" <<EOF
-- Agent Memory SQLite Schema

CREATE TABLE memories (
  id TEXT PRIMARY KEY,
  content TEXT NOT NULL,
  type TEXT NOT NULL CHECK (type IN ('factual', 'episodic', 'procedural', 'preference')),
  source TEXT,
  confidence REAL DEFAULT 1.0 CHECK (confidence >= 0.0 AND confidence <= 1.0),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  last_referenced_at TIMESTAMP,
  last_reinforced_at TIMESTAMP,
  decay_days INTEGER DEFAULT 90,
  tags TEXT,
  embedding BLOB,
  metadata TEXT,
  is_deleted BOOLEAN DEFAULT 0
);

CREATE TABLE memory_refs (
  id TEXT PRIMARY KEY,
  memory_id TEXT NOT NULL,
  referenced_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  context TEXT,
  FOREIGN KEY (memory_id) REFERENCES memories(id) ON DELETE CASCADE
);

CREATE TABLE memory_audit (
  id TEXT PRIMARY KEY,
  action TEXT NOT NULL,
  memory_id TEXT,
  timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  agent_id TEXT,
  details TEXT
);

-- Indexes for performance
CREATE INDEX idx_memories_type ON memories(type);
CREATE INDEX idx_memories_created ON memories(created_at);
CREATE INDEX idx_memories_tags ON memories(tags);
CREATE INDEX idx_memories_confidence ON memories(confidence);
CREATE INDEX idx_memories_is_deleted ON memories(is_deleted);
CREATE INDEX idx_refs_memory_id ON memory_refs(memory_id);
CREATE INDEX idx_audit_action ON memory_audit(action);
CREATE INDEX idx_audit_timestamp ON memory_audit(timestamp);

-- Metadata table for tracking schema version
CREATE TABLE metadata (
  key TEXT PRIMARY KEY,
  value TEXT
);

INSERT INTO metadata (key, value) VALUES ('schema_version', '1.0');
INSERT INTO metadata (key, value) VALUES ('created_at', CURRENT_TIMESTAMP);

-- Enable WAL mode for better concurrent access
PRAGMA journal_mode=WAL;
PRAGMA synchronous=NORMAL;
PRAGMA cache_size=10000;
PRAGMA temp_store=MEMORY;

EOF

  chmod 600 "$MEMORY_DB_PATH"  # rw-------
  echo -e "${GREEN}✓ Database created${NC}"
fi

# Create audit log file if needed
if [ ! -f "$MEMORY_AUDIT_LOG" ]; then
  echo -e "${GREEN}Creating audit log:${NC} $MEMORY_AUDIT_LOG"
  touch "$MEMORY_AUDIT_LOG"
  chmod 600 "$MEMORY_AUDIT_LOG"
else
  echo -e "${YELLOW}Audit log exists:${NC} $MEMORY_AUDIT_LOG"
fi

# Create .gitignore to prevent accidental commits
if [ ! -f "$MEMORY_STORAGE_PATH/.gitignore" ]; then
  cat > "$MEMORY_STORAGE_PATH/.gitignore" <<EOF
# Agent memory storage
memory.db
memory.db-shm
memory.db-wal
*.json
audit.log
config.toml
.DS_Store
EOF
  echo -e "${GREEN}✓ Created .gitignore${NC}"
fi

# Summary
echo ""
echo -e "${GREEN}✓ Agent memory initialized successfully!${NC}"
echo ""
echo "Next steps:"
echo "  1. Store a memory:    memory store 'Hello world' --type factual"
echo "  2. Recall it:         memory recall 'hello'"
echo "  3. Check stats:       memory stats"
echo ""
echo "Documentation:"
echo "  - SKILL.md           (Quick start and core operations)"
echo "  - README.md          (GitHub documentation)"
echo "  - references/        (Detailed guides)"
echo ""
