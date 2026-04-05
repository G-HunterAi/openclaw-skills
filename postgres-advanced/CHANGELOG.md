# Changelog

All notable changes to postgres-advanced will be documented in this file.

## [1.0.0] - 2026-03-21

### Added
- Production-grade PostgreSQL backend for AI agents
- Versioned schema migrations with rollback support
- Agent memory (JSONB KV) with namespace isolation
- Append-only event logging with type-based indexing
- Safe SQL execution with destructive DDL protection
- Health checks for connectivity and server validation
- Backup creation via pg_dump
- Comprehensive error recovery procedures
- Schema ownership map for multi-skill deployments
- Works-well-with integrations (agent-memory, people-memories, sqlite-quick, workflow-orchestrator)

### Changed
- Updated project naming conventions to generic (removed Lux Life Rx, Quantum Nova, AI Influencers references)
- Clarified boundary between core schema and skill-owned tables
- Enhanced Prerequisites section with setup examples for local, Docker, and cloud deployments

### Fixed
- CREATE EXTENSION now properly distinguished from CREATE TABLE
- Migration conflict resolution documented with recovery steps

## [0.2.0] - Previous

- Namespace conventions documented
- Schema ownership map
- Failure recovery actions
- Eval criteria

## [0.1.0] - Previous

- Initial release with core capabilities
