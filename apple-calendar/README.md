# Apple Calendar Skill

Control macOS Calendar.app using AppleScript. Create, read, update, and delete events with support for recurring events and multi-calendar management.

## Features

- **CRUD operations** — Create, read, update, delete calendar events
- **Recurring events** — Full RRULE support for complex recurrence patterns
- **Multi-calendar** — Manage events across multiple calendars
- **Search** — Find events by keywords or date range
- **Event details** — Access full event metadata including description, location, recurrence

## Requirements

- macOS (AppleScript support)
- Calendar.app
- Bash shell

## Installation

Scripts are ready to use. Ensure Calendar.app is available on your system.

## Quick Start

```bash
# List all calendars
scripts/cal-list.sh

# List events for next 7 days
scripts/cal-events.sh 7

# Create an event
scripts/cal-create.sh "Calendar" "Team Meeting" "2026-03-22 10:00" "2026-03-22 11:00" "Conference Room" "Weekly sync" false "FREQ=WEEKLY;BYDAY=MO"

# Search for events
scripts/cal-search.sh "meeting" 30

# Delete an event
scripts/cal-delete.sh "event-uid"
```

See `SKILL.md` for comprehensive command reference.

## License

MIT License — See LICENSE file
