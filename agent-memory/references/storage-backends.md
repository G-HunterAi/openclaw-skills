# Storage Backends Reference

Agent memory supports three storage backends. Choose based on your scale and deployment model.

---

## SQLite (Default)

**Best For:** Single agents, local development, individual users, zero-config deployments

### Setup

```bash
# Automatic (via memory-init.sh)
./scripts/memory-init.sh

# Manual
mkdir -p ~/.config/agent-memory
sqlite3 ~/.config/agent-memory/memory.db < schema.sql
```

### Configuration

Set in environment or config file:
```bash
export MEMORY_STORAGE_PATH="~/.config/agent-memory"
export MEMORY_BACKEND="sqlite"
export MEMORY_DB_PATH="~/.config/agent-memory/memory.db"
```

### Schema

```sql
CREATE TABLE memories (
  id TEXT PRIMARY KEY,
  content TEXT NOT NULL,
  type TEXT NOT NULL,  -- 'factual', 'episodic', 'procedural', 'preference'
  source TEXT,
  confidence REAL DEFAULT 1.0,  -- 0.0 to 1.0
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  last_referenced_at TIMESTAMP,
  decay_days INTEGER DEFAULT 90,
  tags TEXT,  -- comma-separated
  embedding BLOB,  -- vector for semantic search
  metadata TEXT  -- JSON
);

CREATE TABLE memory_refs (
  id TEXT PRIMARY KEY,
  memory_id TEXT NOT NULL,
  referenced_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  context TEXT,
  FOREIGN KEY (memory_id) REFERENCES memories(id)
);

CREATE INDEX idx_type ON memories(type);
CREATE INDEX idx_created ON memories(created_at);
CREATE INDEX idx_tags ON memories(tags);
```

### Performance Characteristics

| Operation | Time | Notes |
|-----------|------|-------|
| Store memory | ~1ms | Very fast local write |
| Recall by topic | 10–50ms | Index-based lookup |
| Semantic search | 100–500ms | Vector similarity, scales with memory count |
| Export all | 500ms–2s | Depends on memory count |
| Decay calculation | 1–5s | Runs on startup, optional background job |

### Limits

- Single agent usage (not concurrent multi-agent)
- ~100,000 memories before performance degrades
- SQLite file typically 1–10MB for moderate usage
- Maximum query complexity limits very large result sets

### Best Practices

1. **Reinforce frequently accessed memories** to prevent unnecessary decay
2. **Organize with tags** — search is faster with specific tags
3. **Run stats regularly** to monitor database health
4. **Export weekly** for manual backup
5. **Repair if corrupted** using `memory repair` command

### Troubleshooting

**Database locked error:**
```bash
# Close any open connections
# Remove stale lock file
rm ~/.config/agent-memory/memory.db-wal
rm ~/.config/agent-memory/memory.db-shm
```

**Slow semantic search:**
```bash
# Rebuild vector index
memory optimize
```

**Full database:**
```bash
# Archive old memories
memory archive --before 2025-01-01 --output archive.json
memory forget --before 2025-01-01
```

---

## PostgreSQL (Production)

**Best For:** Multiple agents, team deployments, shared memory, enterprise use

### Setup via postgres-advanced

```bash
# Configure postgres-advanced skill first
postgres-advanced setup

# Then initialize agent-memory with PostgreSQL backend
export MEMORY_BACKEND="postgresql"
export DATABASE_URL="postgresql://user:pass@host:5432/agent_memory"
memory init
```

### Configuration

```bash
export MEMORY_BACKEND="postgresql"
export DATABASE_URL="postgresql://user:password@localhost:5432/agent_memory"
export MEMORY_POOL_SIZE=10
export MEMORY_QUERY_TIMEOUT=30
```

### Schema

```sql
CREATE TABLE memories (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  content TEXT NOT NULL,
  type TEXT NOT NULL CHECK (type IN ('factual', 'episodic', 'procedural', 'preference')),
  source TEXT,
  confidence NUMERIC(3,2) DEFAULT 1.0 CHECK (confidence >= 0.0 AND confidence <= 1.0),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  last_referenced_at TIMESTAMP WITH TIME ZONE,
  decay_days INTEGER DEFAULT 90,
  tags TEXT ARRAY,
  embedding vector(1536),  -- pgvector extension
  metadata JSONB,
  agent_id UUID,  -- optional: tie to specific agent
  owner_id TEXT,
  is_shared BOOLEAN DEFAULT FALSE,
  created_by_agent_id UUID REFERENCES agents(id)
);

CREATE TABLE memory_refs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  memory_id UUID NOT NULL REFERENCES memories(id) ON DELETE CASCADE,
  referenced_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
  context TEXT,
  agent_id UUID
);

CREATE INDEX idx_memories_type ON memories(type);
CREATE INDEX idx_memories_created ON memories(created_at);
CREATE INDEX idx_memories_tags ON memories USING GIN(tags);
CREATE INDEX idx_memories_embedding ON memories USING ivfflat(embedding);
CREATE INDEX idx_memories_agent ON memories(agent_id);
CREATE INDEX idx_memories_owner ON memories(owner_id);
```

### Performance Characteristics

| Operation | Time | Notes |
|-----------|------|-------|
| Store memory | 5–10ms | Network latency included |
| Recall by topic | 20–100ms | Index-based, scales well |
| Semantic search | 200–1000ms | Vector similarity with HNSW |
| Export all | 1–10s | Depends on memory count |
| Decay calculation | 5–30s | Background job recommended |
| Multi-agent query | 50–200ms | Access control applied |

### Advantages Over SQLite

- Concurrent multi-agent access
- Shared memory across agents
- Better scaling (millions of memories)
- Full-text search via PostgreSQL
- Vector similarity search via pgvector extension
- Role-based access control
- Built-in backups and replication

### Configuration Best Practices

1. **Install pgvector extension:**
   ```sql
   CREATE EXTENSION IF NOT EXISTS vector;
   ```

2. **Set connection pooling:**
   ```bash
   export MEMORY_POOL_SIZE=10
   export MEMORY_POOL_TIMEOUT=30
   ```

3. **Enable background decay jobs:**
   ```bash
   memory configure decay --background --interval 3600
   ```

4. **Monitor table size:**
   ```sql
   SELECT pg_size_pretty(pg_total_relation_size('memories'));
   ```

---

## JSON (Minimal)

**Best For:** Testing, minimal environments, environments without SQLite, temporary deployments

### Setup

```bash
export MEMORY_BACKEND="json"
export MEMORY_JSON_PATH="~/.config/agent-memory/memories.json"
memory init
```

### Configuration

```bash
export MEMORY_BACKEND="json"
export MEMORY_JSON_PATH="/path/to/memories.json"
export MEMORY_COMPACT_ON_SAVE=true
```

### File Format

```json
{
  "version": "1.0",
  "created_at": "2026-03-21T10:30:00Z",
  "memories": [
    {
      "id": "mem-001",
      "content": "The API rate limit is 100 requests/minute",
      "type": "factual",
      "source": "documentation",
      "confidence": 1.0,
      "created_at": "2026-03-21T10:30:00Z",
      "last_referenced_at": "2026-03-21T10:30:00Z",
      "decay_days": 180,
      "tags": ["api", "rate-limit"],
      "metadata": {}
    }
  ]
}
```

### Limitations

- **No semantic search** — only exact/substring matching
- **Single-agent only** — no concurrent access
- **Slow with large datasets** — O(n) search time
- **File-based conflicts** — difficult to merge concurrent edits
- **No access control** — all data in plain file

### Performance Characteristics

| Operation | Time | Notes |
|-----------|------|-------|
| Store memory | ~5ms | Rewrite entire file |
| Recall by topic | 50–500ms | Linear scan of JSON |
| Semantic search | Not available | Only substring matching |
| Export | ~1ms | Already JSON format |

### Best Practices

1. **Limit to <1000 memories** before switching to SQLite
2. **Enable auto-compact** to keep file size small
3. **Backup frequently** since it's a single file
4. **Use only for testing** — not production

### Migration from JSON to SQLite

```bash
# Export from JSON
memory export --format json --output backup.json

# Switch backend
export MEMORY_BACKEND="sqlite"

# Import into SQLite
memory import backup.json

# Verify
memory stats
```

---

## Choosing a Backend

| Factor | SQLite | PostgreSQL | JSON |
|--------|--------|------------|------|
| **Setup time** | 1 minute | 10+ minutes | 30 seconds |
| **Agent count** | 1 | Many | 1 |
| **Memory limit** | ~100k | Millions | ~1k |
| **Semantic search** | Yes | Yes | No |
| **Backups** | File copy | pg_dump | File copy |
| **Cost** | Free | $5–50/mo | Free |
| **Best for** | Individual | Teams/production | Testing |

---

## Migration Path

Typical upgrade path:

1. **Start with JSON** for quick testing
2. **Move to SQLite** when you have >500 memories
3. **Upgrade to PostgreSQL** when you have multiple agents or >50k memories

Migration is straightforward: export from source, switch backend, import to destination.
