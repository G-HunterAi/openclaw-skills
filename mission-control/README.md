# Mission Control

A production-grade Kanban-style task management dashboard for AI assistants. Manage tasks via web UI or CLI, with webhook-driven automation and GitHub Pages hosting.

## Features

- **Kanban board** — Organize tasks by status (backlog, in progress, review, done)
- **Subtasks** — Break down work into manageable pieces
- **EPIC support** — Group related tickets with parent tasks
- **Webhook automation** — Trigger task processing via GitHub pushes
- **CLI management** — Update tasks via shell commands
- **GitHub Pages** — Host dashboard with automatic deployment
- **Tailscale integration** — Secure local-to-cloud connectivity

## Requirements

- Tailscale with Funnel enabled
- GitHub CLI authenticated
- GitHub repository
- Bash shell

## Installation

Automated setup:

```bash
# Agent will handle setup
"Set up Mission Control for my workspace"
```

Manual setup:

1. Ensure prerequisites are installed
2. Clone or copy dashboard files
3. Configure `~/.clawdbot/mission-control.json`
4. Push to GitHub and enable Pages
5. Set up webhook

## Quick Start

```bash
# Check tasks
cat data/tasks.json

# Update task status
scripts/mc-update.sh status task_001 in_progress

# Mark subtask complete
scripts/mc-update.sh subtask task_001 sub_001 done

# Move to review with summary
scripts/mc-update.sh complete task_001 "Feature implemented and tested"

# Push changes to GitHub
scripts/mc-update.sh push "Task progress update"
```

See `SKILL.md` for comprehensive reference.

## Configuration

Edit `~/.clawdbot/mission-control.json`:

```json
{
  "gateway": { "hookToken": "secure-token" },
  "workspace": { "path": "/path/to/workspace" },
  "slack": { "botToken": "xoxb-...", "channel": "C0123456789" }
}
```

## License

MIT License — See LICENSE file
