# Agent Memory

Persistent agent memory that survives across sessions. Store facts, decisions, preferences, and context — recall them later with natural language search.

Think of agent-memory as a personal knowledge base that grows smarter over time. Your AI agent can remember what happened in previous conversations, decisions you've made, and preferences you've set — without storing everything in your conversation history.

## Features

- **Persistent storage** — Memories survive across sessions and conversations
- **Semantic search** — Find memories by meaning, not just keywords
- **Four memory types** — Factual, episodic, procedural, preference
- **Zero-config setup** — Works out of the box with SQLite
- **Privacy-first** — All data stored locally by default
- **Multiple backends** — SQLite (default), PostgreSQL, or JSON
- **Automatic decay** — Memories fade over time unless reinforced
- **Rich organization** — Tags, confidence levels, source tracking
- **GDPR-compliant** — Explicit deletion, full export, audit logs

## Quick Start

### 1. Initialize storage

```bash
./scripts/memory-init.sh
```

This creates `~/.config/agent-memory/` with a fresh SQLite database.

### 2. Store your first memory

```bash
memory store "The staging deploy key is in 1Password under 'Staging Deploy'" --type factual --tags deployment,credential
```

### 3. Recall it later

```bash
memory recall "staging deployment"
```

### 4. Search for related memories

```bash
memory search "deploy"
```

## Common Tasks

### Remember something

```bash
memory store "I prefer dark mode in all tools"
```

### What do we know about X?

```bash
memory recall "Q4 budget"
```

### Find memories about a topic

```bash
memory search "API migration" --semantic
```

### How do we do X?

```bash
memory recall "deploy to production"
```

### Reinforce a memory (prevent decay)

```bash
memory reinforce mem-001
```

### Forget something

```bash
memory forget "Project Phoenix"
```

### Backup all memories

```bash
memory export --format json --output backup.json
```

### See memory stats

```bash
memory stats
```

## Memory Types

- **Factual**: "The API rate limit is 100 requests/minute"
- **Episodic**: "On March 15, we deployed v2.3 and caused a 5-minute outage"
- **Procedural**: "To deploy staging: run `make build`, then `make deploy-staging`"
- **Preference**: "Team prefers PostgreSQL over MongoDB"

See `references/memory-types.md` for detailed examples and best practices.

## Storage Options

### SQLite (Default)

Zero-config, file-based, perfect for individuals and single agents.

```bash
export MEMORY_STORAGE_PATH="~/.config/agent-memory"
```

### PostgreSQL (Production)

Shared across multiple agents, scales to millions of memories.

```bash
export MEMORY_BACKEND="postgresql"
export DATABASE_URL="postgresql://user:pass@localhost/agent_memory"
```

### JSON (Testing)

Single JSON file, no dependencies.

```bash
export MEMORY_BACKEND="json"
export MEMORY_JSON_PATH="~/.config/agent-memory/memories.json"
```

See `references/storage-backends.md` for detailed setup and migration guides.

## Privacy

✅ **Local storage by default** — your memories never leave your machine
✅ **No telemetry** — no tracking, no analytics
✅ **GDPR-compliant** — right to access, delete, export
✅ **Optional encryption** — encrypt at rest for sensitive data
✅ **Audit logs** — full trail of access and changes

See `references/privacy.md` for security details, encryption setup, and compliance.

## Configuration

Set via environment variables or config file `~/.config/agent-memory/config.toml`:

```bash
# Storage backend and path
export MEMORY_BACKEND="sqlite"  # or "postgresql", "json"
export MEMORY_STORAGE_PATH="~/.config/agent-memory"

# Memory decay (days before memories fade)
export MEMORY_DECAY_DAYS=90

# Optional encryption
export MEMORY_ENCRYPTION_KEY="your-key-here"

# PostgreSQL (if using)
export DATABASE_URL="postgresql://user:pass@host/memory"

# Audit logging
export MEMORY_AUDIT_LOG="~/.config/agent-memory/audit.log"
```

## Installation

### As a Clawdbot Skill

```bash
# Clone the repo
git clone https://github.com/G-HunterAi/agent-memory.git
cd agent-memory

# Install via skill manager
skill install .
```

### Manual Installation

```bash
# Create skill directory
mkdir -p ~/.clawdbot/skills/agent-memory

# Copy files
cp -r . ~/.clawdbot/skills/agent-memory

# Initialize
./scripts/memory-init.sh
```

## API Reference

### Core Commands

| Command | Purpose |
|---------|---------|
| `memory store <text>` | Save a new memory |
| `memory recall <query>` | Retrieve by topic |
| `memory search <query>` | Semantic search |
| `memory reinforce <id>` | Boost memory, reset decay |
| `memory forget <query>` | Delete memories matching query |
| `memory stats` | Show storage info |
| `memory export` | Backup all memories |
| `memory import <file>` | Restore from backup |

### Store Options

```bash
memory store "content" \
  --type factual|episodic|procedural|preference \
  --source "where you learned this" \
  --confidence 0.0-1.0 \
  --tags "tag1,tag2,tag3"
```

### Recall Options

```bash
memory recall "query" \
  --type factual \
  --since 2026-01-01 \
  --before 2026-03-01 \
  --limit 10
```

### Search Options

```bash
memory search "query" \
  --semantic \
  --type procedural \
  --tags "deployment" \
  --confidence 0.8 \
  --limit 20
```

## Examples

### Track a decision

```bash
memory store "Decided to use PostgreSQL over MongoDB for the new service because of ACID guarantees and team familiarity" --type episodic --tags "decision,database" --confidence 0.9
```

Later:
```bash
memory recall "what database did we choose?"
```

### Store a workflow

```bash
memory store "Deploy to prod: (1) make build, (2) make test, (3) git tag release, (4) make deploy-prod, (5) verify metrics, (6) slack team" --type procedural --tags "devops,production"
```

Later:
```bash
memory recall "deploy to production"
```

### Remember preferences

```bash
memory store "Team prefers bullet points over prose in reports" --type preference --tags "communication,reports"
memory store "Alice prefers async updates instead of sync meetings" --type preference --tags "communication,alice"
```

Later:
```bash
memory recall "team preferences for reports"
memory search "alice" --type preference
```

### Track context

```bash
memory store "Had a call with Acme Corp on Feb 25. Negotiated 90-day payment terms, need to finalize contract by April 1" --type episodic --tags "acme,contract,sales"
```

Later:
```bash
memory recall "acme contract"
memory search "april deadline"
```

## Troubleshooting

### Memory not found

```bash
# Broaden your search
memory recall "similar topic"

# Search across all memories
memory stats
memory search "" --limit 100
```

### Database locked error

```bash
# Close other connections and remove lock files
rm ~/.config/agent-memory/memory.db-wal
rm ~/.config/agent-memory/memory.db-shm
```

### Slow semantic search

```bash
# Rebuild indexes
memory optimize
```

### Storage full

```bash
# Export and archive old memories
memory export --before 2025-01-01 --output archive.json
memory forget --before 2025-01-01
```

See `SKILL.md` for more troubleshooting guidance.

## Skill Integration

Works well with:

- **people-memories** — Specialized for contact and relationship data
- **postgres-advanced** — Production database backend
- **workflow-orchestrator** — Remember pipeline outcomes
- **sqlite-quick** — Lightweight embedded storage

## Contributing

Contributions welcome! Please open issues and PRs on GitHub.

## License

MIT License — see LICENSE file for details.

## Support

- 📖 **Docs:** See `SKILL.md` and `references/` directory
- 🐛 **Issues:** Report on GitHub
- 💬 **Questions:** Open a discussion
- 🔐 **Security:** Email security@example.com
