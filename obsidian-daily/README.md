# Obsidian Daily Notes Skill

Create, read, append, and search Obsidian daily notes using obsidian-cli. Supports relative dates, custom vaults, and cross-platform compatibility.

## Features

- **Create and open** — Daily notes with automatic template support
- **Append entries** — Add journal entries, tasks, links, or logs
- **Read by date** — Access past notes using specific or relative dates
- **Search** — Find content or notes by keyword
- **Multi-vault** — Switch between Obsidian vaults
- **Cross-platform** — macOS, Linux, Windows support
- **Relative dates** — "yesterday", "last Friday", "3 days ago" syntax

## Requirements

- Obsidian with Daily Notes plugin enabled
- obsidian-cli installed (via Homebrew, Scoop, or package manager)
- Default vault configured

## Installation

Install obsidian-cli:

```bash
# macOS/Linux
brew install obsidian-cli

# Windows
scoop install obsidian-cli
```

Configure default vault:

```bash
obsidian-cli set-default "My Vault"
```

## Quick Start

```bash
# Open/create today's note
obsidian-cli daily

# Append an entry
obsidian-cli daily && obsidian-cli create "$(date +%Y-%m-%d).md" --content "$(printf '\n%s' "- Task completed")" --append

# Read yesterday's note
obsidian-cli print "$(date -d yesterday +%Y-%m-%d 2>/dev/null || date -v-1d +%Y-%m-%d).md"

# Search vault
obsidian-cli search-content "keyword"

# Switch vaults
obsidian-cli print "2026-03-21.md" --vault "Work"
```

See `SKILL.md` for comprehensive command reference and use cases.

## License

MIT License — See LICENSE file
