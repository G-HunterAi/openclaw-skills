# Changelog

All notable changes to the sqlite-quick skill are documented here.

## [1.0.0] - 2026-03-21

### Added

- Initial release
- Key-value storage with JSON serialization
- Time-series schema for metrics and events
- Queue schema for task management
- Cache with TTL (time-to-live) support
- WAL mode enabled by default for better concurrency
- Pre-built schema patterns
- Full SQL query interface
- Database export/import (JSON)
- Vacuum and compact operations
- Transaction support
- Automatic indexing for common queries
- Query functions: query_one, query_all, execute
- Connection pooling for efficiency

### Schemas

- `key-value`: Simple storage for any data
- `time-series`: Timestamped metrics and events
- `queue`: Task management with status tracking
- `cache-ttl`: Entries with automatic expiry

### Features

- Zero-configuration setup
- File-based storage (no server)
- Python 3 compatible
- Comprehensive error handling
- Performance monitoring
- Database size checking
- Clear cache operations

### Integration Points

- agent-memory: Store conversational context
- people-memories: Cache user profiles
- postgres-advanced: Migrate data to PostgreSQL
- mission-control: Persist workflow state

### Documentation

- Main SKILL.md with examples
- Schema patterns reference
- Database migration guide
- Performance tuning tips
- Database initialization script

### Known Limitations

- Single-machine only (file-based)
- Limited concurrent writers (SQLite constraint)
- Not suitable for 100GB+ datasets
- No built-in replication

## Future Enhancements

- Connection pooling optimization
- Advanced query builder
- Schema auto-migration
- Backup and restore utilities
- Performance profiling tools
- Encryption support
