# People Memories

A lightweight personal CRM skill for Claude. Capture notes about people you interact with, store their preferences and key facts, and recall them instantly in future conversations.

## Features

- **Auto-capture from voice** — Mention someone's details naturally in conversation; the skill logs them automatically
- **Fast search** — Find people by keywords or tags without scanning your entire history
- **Structured notes** — Timestamps, sources (voice/text), and tags on every entry
- **Exports & summaries** — Generate Markdown or JSON fact cards for sharing or reference
- **Event reminders** — Track birthdays and anniversaries; get daily digests
- **Configurable storage** — Use the default location or point to any custom path
- **Simple CLI** — Python script handles all database operations

## Installation

1. Copy this skill to your Claude skills directory
2. Ensure Python 3.10+ is installed
3. No external dependencies beyond Python stdlib

```bash
export PEOPLE_MEMORY_PATH=~/.people-memory.json
python3 scripts/people_memory.py list
```

## Usage Examples

### Add a note via CLI
```bash
python3 scripts/people_memory.py remember \
  --person "Jordan" \
  --note "Works as a data scientist at TechCorp, loves hiking" \
  --tags career,hobbies
```

### Recall details
```bash
python3 scripts/people_memory.py recall --person Jordan --limit 3
```

### Search across all people
```bash
python3 scripts/people_memory.py search --query "hiking"
```

### Export a summary
```bash
python3 scripts/people_memory.py summarize --person Jordan
```

### Get reminders for the next week
```bash
python3 scripts/people_memory.py reminders --days 0 --window 7 --format message
```

## Voice Integration

Enable the `people-memories` extension to auto-capture from transcripts:

```bash
# The extension listens for "remember ..." phrases in voice transcripts
# No setup needed — enable once and it works automatically
```

When you say things like:
- "Remember Alex loves Thai food"
- "Note that Casey's birthday is March 15th"
- "Remember Pat works at Acme Inc"

The skill automatically logs these details.

## Storage Format

By default, data is stored at `$XDG_DATA_HOME/people-memories/people.json` or `$PEOPLE_MEMORY_PATH` if set:

```json
{
  "people": {
    "jordan": {
      "displayName": "Jordan",
      "notes": [
        {
          "timestamp": "2026-03-21T14:30:00Z",
          "note": "Works as a data scientist at TechCorp, loves hiking",
          "source": "voice",
          "tags": ["career", "hobbies"]
        }
      ]
    }
  },
  "index": {
    "career": ["jordan"],
    "hobbies": ["jordan"],
    "hiking": ["jordan"]
  }
}
```

## Commands

| Command | Options | Description |
|---------|---------|-------------|
| `remember` | `--person NAME` `--note TEXT` `--tags TAG1,TAG2` | Add a note |
| `recall` | `--person NAME` `--limit N` | Fetch notes for a person |
| `summarize` | `--person NAME` | Print a fact card |
| `search` | `--query KEYWORD` | Find people by keyword |
| `export` | `--person NAME` `--format md|json` `--out PATH` | Export as Markdown or JSON |
| `list` | (none) | Show all people and note counts |
| `reminders` | `--days OFFSET` `--window DAYS` `--format message|json` | Find upcoming events |

## Environment Variables

- `PEOPLE_MEMORY_PATH` — Custom path to the JSON database (default: `$XDG_DATA_HOME/people-memories/people.json`)

## Limitations & When NOT to Use

- **Not for enterprise**: Use HubSpot for CRM, sales pipelines, and team collaboration
- **Not for bulk data**: For 10,000+ records, migrate to postgres-advanced
- **Not for general facts**: Use agent-memory for knowledge unrelated to specific people
- **Not for encrypted notes**: This skill stores data in plain JSON. Encrypt the file if needed.

## Works Well With

- **agent-memory** — General knowledge storage
- **hubspot** — Enterprise CRM and sales workflows
- **email-automation** — Personalized outreach using stored preferences
- **postgres-advanced** — Scalable backend when growing beyond JSON
- **reminders** — Event-based notifications

## Testing

```bash
python3 -m pytest tests/ -v
```

## License

MIT License — see LICENSE file for details.

## Contributing

Issues, feature requests, and pull requests welcome. Please ensure tests pass before submitting.
