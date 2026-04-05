# Changelog

All notable changes to python-toolsmith will be documented in this file.

## [1.0.0] - 2026-03-21

### Added
- YAML frontmatter with standardized metadata (name, version, description, author, license, tags)
- Golden Scaffold with complete copy-paste templates:
  - pyproject.toml with Click, Rich, PyYAML, pytest dependencies
  - Canonical src/ module layout
  - cli.py with Click groups, version option, help option
  - db.py with explicit transaction semantics, WAL mode, foreign keys
  - config.py with XDG Base Directory fallback chain
  - errors.py with stable exit codes (1, 2, 130)
  - logging_.py with duplicate handler prevention
  - utils.py with atomic_write and safe_user_path
  - tests/test_smoke.py with pytest fixtures
  - CHANGELOG.md template
- "When to Use / When NOT to Use" section
- Quick Start guide with 3-step bootstrap
- Core Concepts section covering Click, validation, error handling, SQLite, config, atomic writes
- Non-Negotiables checklist
- Guardrails with forbidden and required patterns
- Testing guidance with minimal smoke test template
- Pre-Delivery Checklist (Core)
- Verification section for manual testing
- Works-well-with integrations
- Dependency policy with recommended packages
- References folder structure:
  - golden-scaffold.md — Verbatim copy-paste files
  - anti-patterns.md — 11 common mistakes with examples and fixes
  - sqlite-patterns.md — Advanced techniques (migrations, indexes, transactions, pooling, backup/restore)

### Changed
- Restructured from single 17K file to modular docs:
  - Core patterns in SKILL.md (~300 lines)
  - Detailed scaffolds in references/
  - Anti-patterns as separate reference
  - SQLite deep dive as separate reference
- Clarified ownership of golden scaffold vs. custom features
- Enhanced error handling documentation
- Expanded Click validation examples

### Fixed
- Now includes comprehensive examples for all core patterns
- Added explicit subprocess sanitization guidance
- Included embeddings pattern (optional dependency)

## [0.1.0] - Previous

- Initial patterns for Click CLI, SQLite, atomic writes, subprocess safety
- Config loading, error handling, logging
