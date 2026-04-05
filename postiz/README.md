# Postiz Skill

Schedule and publish social media posts to 28+ channels with precision timing and multi-platform distribution.

## Quick Start

```bash
export POSTIZ_API_KEY="your-api-key"

# Get your integration IDs
curl -X GET "https://api.postiz.com/public/v1/integrations" \
  -H "Authorization: $POSTIZ_API_KEY"

# Schedule a post
curl -X POST "https://api.postiz.com/public/v1/posts" \
  -H "Authorization: $POSTIZ_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{...}'
```

## Key Features

- **28+ Channel Support** — X, LinkedIn, Instagram, TikTok, YouTube, Discord, Slack, and more
- **Batch Scheduling** — Publish the same content across multiple platforms simultaneously
- **Media Upload** — Upload images/videos from files or URLs
- **Content Calendars** — Schedule posts weeks in advance
- **Tag Organization** — Group posts by campaign, theme, or date

## Documentation

See `SKILL.md` for detailed API endpoints, examples, and platform-specific settings.

## Setup

1. Create account at https://postiz.com/
2. Get API key from https://platform.postiz.com/settings
3. Set `POSTIZ_API_KEY` environment variable
4. Use `/integrations` endpoint to find your channel IDs

## Common Tasks

- **Upload media:** POST `/upload` or `/upload-from-url`
- **Schedule post:** POST `/posts` with date and integration IDs
- **List posts:** GET `/posts` with date range
- **Delete draft:** DELETE `/posts/{id}`
- **Find slot:** GET `/find-slot/{integration_id}`

## License

MIT — See LICENSE file
