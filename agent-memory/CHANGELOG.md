# Changelog

All notable changes to agent-memory will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-03-21

### Added

- Initial release of agent-memory skill
- Persistent storage for facts, decisions, preferences, and episodic context
- Four memory types: factual, episodic, procedural, preference
- SQLite backend (default, zero-config)
- PostgreSQL backend for multi-agent and production use
- JSON backend for minimal environments
- Natural language semantic search
- Memory decay system (configurable refresh)
- Confidence levels (0.0-1.0) for memory certainty
- Rich metadata and tagging system
- Source tracking (where memories came from)
- Command-line interface: store, recall, search, forget, export, stats
- Local-by-default privacy (no external transmission)
- Optional encryption at rest
- GDPR-compliant deletion (forget command)
- Full data export for portability
- Audit logging for compliance
- Multi-backend support with easy migration
- Auto-deduplication of similar memories
- Automatic reinforcement tracking
- Time-based queries (since, before)
- Type filtering in searches
- Memory optimization and repair tools
- Comprehensive documentation and examples
- Reference guides for memory types, storage backends, and privacy

### Features

**Core Operations:**
- `memory store` — Save facts, decisions, experiences, preferences
- `memory recall` — Retrieve by topic or query
- `memory search` — Semantic similarity search
- `memory reinforce` — Boost memory, prevent decay
- `memory forget` — Delete by ID or query
- `memory export` — Backup all memories
- `memory import` — Restore from backup
- `memory stats` — Show storage statistics
- `memory repair` — Fix corrupted databases
- `memory optimize` — Rebuild indexes for performance

**Configuration:**
- Environment variable support
- Config file (TOML format)
- Per-memory decay customization
- Privacy controls (telemetry opt-out)
- Audit logging configuration

**Backends:**
- SQLite (file-based, single-agent, zero-config)
- PostgreSQL (shared, multi-agent, production)
- JSON (minimal, testing)

**Privacy:**
- Local storage by default
- No telemetry or tracking
- Optional encryption (coming in v1.1)
- GDPR right-to-access, right-to-delete
- Full audit trail

### Documentation

- Comprehensive SKILL.md (skill definition and quick start)
- references/memory-types.md (factual, episodic, procedural, preference)
- references/storage-backends.md (SQLite, PostgreSQL, JSON setup and migration)
- references/privacy.md (privacy, security, encryption, compliance)
- README.md (GitHub-style documentation)
- This changelog

### Known Limitations

- Semantic search requires embeddings backend (SQLite/PostgreSQL with vector extension)
- JSON backend has no semantic search
- Single-agent limit for SQLite (no concurrent access)
- Embeddings generated locally (requires embedding model)

### Future Roadmap (v1.1+)

- [ ] Encryption at rest (AES-256-GCM for SQLite)
- [ ] Cloud backup integration (optional)
- [ ] Memory synthesis (extract insights from many memories)
- [ ] Conversation auto-memory (automatically extract and save from chats)
- [ ] Advanced conflict resolution (when memories contradict)
- [ ] Memory sharing between agents (team memories)
- [ ] Web UI for browsing/editing memories
- [ ] Integration with popular LLM frameworks
- [ ] Memory analytics and reporting

### Dependencies

- Python 3.10+ or Node.js 18+
- SQLite (included with Python)
- PostgreSQL driver (optional, if using PostgreSQL backend)
- pgvector extension (optional, for vector search in PostgreSQL)

### Migration Guide

No migrations needed for v1.0 (initial release).

For future upgrades, migration tools will be provided to move between backends.

### Contributors

- G-HunterAi — Initial design and implementation

### Support

- 📖 Documentation: See SKILL.md and references/ directory
- 🐛 Issues: Report on GitHub
- 💬 Discussions: Open on GitHub
- 🔐 Security: Email security@example.com

### License

MIT License — see LICENSE file
