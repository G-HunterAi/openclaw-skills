# Changelog — People Memories

All notable changes to the People Memories skill are documented in this file.

## [1.0.0] — 2026-03-21

### Added

- Initial release of People Memories skill
- Core CLI tool (`people_memory.py`) with full CRUD operations
- `remember` command — add notes about people with tags and sources
- `recall` command — retrieve latest notes for a specific person
- `summarize` command — generate fact cards with tag counts and last updated timestamp
- `search` command — find people by keywords or tags across the database
- `export` command — output notes as Markdown or JSON for sharing/archival
- `list` command — enumerate all stored people and note counts
- `reminders` command — find upcoming birthdays and anniversaries in stored notes
- Voice transcript integration via `extensions/people-memories` extension
- Automatic capture of "remember ..." phrases from voice transcripts
- Smart tag indexing for fast keyword lookups
- JSON-based storage with configurable path via `$PEOPLE_MEMORY_PATH`
- Normalized name handling (lowercase keys, proper display names)
- Timestamp and source tracking on every note
- Full test suite with unit tests for core operations
- Comprehensive documentation (SKILL.md, README.md, CHANGELOG.md)
- MIT License

### Features

- **Voice integration** — Auto-capture from transcripts without manual typing
- **Smart indexing** — Fast searches via tag extraction and keyword mapping
- **Flexible export** — Markdown or JSON formats for integration with other tools
- **Event automation** — Track birthdays/anniversaries for scheduled reminders
- **Configurable storage** — Custom paths via environment variable
- **Data structure** — Normalized, timestamped, tagged notes for consistency

### Documentation

- SKILL.md with quickstart, CLI reference, error handling, and integration guide
- README.md with feature overview and usage examples
- CHANGELOG.md (this file)
- LICENSE (MIT)

---

## Future Roadmap (Planned)

- [ ] Web UI for browsing and editing contacts
- [ ] Encryption at rest for sensitive notes
- [ ] Cross-device sync via cloud storage
- [ ] Integration with email and calendar for automatic contact updates
- [ ] Machine learning-based tag suggestions
- [ ] Backup and restore utilities
- [ ] Bulk import from CSV or vCard format
- [ ] Notification channel abstraction (Slack, Discord, email, webhook, etc.)

---

## Known Issues

None reported for v1.0.0. Please file issues on the project repository if you encounter problems.
