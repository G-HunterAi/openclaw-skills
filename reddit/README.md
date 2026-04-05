# Reddit Skill

A Node.js-based skill for interacting with Reddit — browse subreddits, search posts, and manage content with or without authentication.

## Features

- **Read-only browsing** — No auth required for viewing posts and comments
- **Search** — Search within subreddits or across all of Reddit
- **Post & comment** — Create threads and replies (requires OAuth)
- **Moderation** — Remove, approve, sticky, lock (requires mod permissions)
- **Flexible sorting** — Hot, new, top by time period

## Installation

This skill requires Node.js. Install dependencies:

```bash
npm install
```

## Quick Start

```bash
# List hot posts from r/wallstreetbets (no auth needed)
node scripts/reddit.mjs posts wallstreetbets

# Search for "bitcoin" across Reddit
node scripts/reddit.mjs search all "bitcoin"

# Post to your subreddit (requires setup)
node scripts/reddit.mjs submit mysubreddit --title "Title" --text "Body"
```

See `SKILL.md` for full command reference and setup instructions.

## Configuration

For posting/moderation, set these environment variables:

```bash
export REDDIT_CLIENT_ID="your_client_id"
export REDDIT_CLIENT_SECRET="your_client_secret"
export REDDIT_USERNAME="your_username"
export REDDIT_PASSWORD="your_password"
```

## License

MIT License — See LICENSE file
