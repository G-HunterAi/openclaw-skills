# News Aggregator Skill

Comprehensive real-time news aggregation and deep analysis from 8+ sources across tech, finance, startups, and global markets.

## Quick Start

```bash
# Fetch AI/LLM news from Hacker News
python3 fetch_news.py --source hackernews --limit 15 \
  --keyword "AI,LLM,GPT,Claude,Generative" --deep

# Global scan across all sources
python3 fetch_news.py --source all --limit 15 --deep

# Finance market watch
python3 fetch_news.py --source wallstreetcn --limit 10 --deep
```

## Supported Sources

- **Hacker News** — Tech, startups, AI
- **GitHub Trending** — Open source projects
- **Product Hunt** — New product launches
- **36Kr** — Chinese startups & tech
- **Tencent News** — Chinese news (tech focus)
- **WallStreetCN** — Finance & markets
- **V2EX** — Developer forums
- **Weibo** — Chinese trending topics

## Key Features

- **Multi-Source Aggregation** — Fetch from 1 or all 8 sources simultaneously
- **Smart Keyword Expansion** — Auto-expand simple terms ("AI" → includes LLM, GPT, agents, etc.)
- **Deep Content Extraction** — Full article text with `--deep` flag
- **Semantic Filtering** — Filter results by topic and relevance
- **Time-Window Smart Fill** — Sparse results? Auto-fill with high-value older items
- **Concurrent Fetching** — ~120 items from all sources in 3-5 seconds
- **Multiple Output Formats** — JSON, Markdown, HTML

## Configuration

```bash
--source          hackernews|github|producthunt|36kr|tencent|
                  wallstreetcn|v2ex|weibo|all
--limit           1-50 items per source (default: 10)
--keyword         Comma-separated filters (auto-expands)
--deep            Extract full article content
--language        english|中文|auto (configurable output language)
--output          json|markdown|html (default: json)
```

## Common Workflows

**1. Daily Tech Briefing**
```bash
python3 fetch_news.py --source all --limit 15 --deep \
  --keyword "AI,Tech,Software,Startup" --language english --output markdown
```

**2. GitHub Trends Analysis**
```bash
# Lists all top trending repos with deep analysis of each
python3 fetch_news.py --source github --limit 25 --deep
```

**3. Finance Market Watch**
```bash
python3 fetch_news.py --source wallstreetcn --limit 10 --deep \
  --keyword "Market,Crypto,Stock,Economy"
```

**4. Chinese Tech Scene**
```bash
python3 fetch_news.py --source 36kr,tencent,v2ex --limit 12 --deep --language 中文
```

## Output Format

Reports include:
- Title as clickable link
- Source and score/heat
- Timestamp and age
- 1-liner summary
- Deep interpretation (2-3 bullets explaining why it matters)
- Relevant tags and context

## Concurrent Python Scraper

The aggregator uses concurrent requests:
- Fetches multiple sources simultaneously
- ~120 items from all sources in 3-5 seconds
- Respects rate limits and source policies
- Gracefully handles timeouts

## Intelligence Use Cases

- **Daily intelligence briefings** — Morning tech/finance summary
- **Competitive tracking** — Monitor startup launches and product releases
- **Trend spotting** — Identify emerging technologies and topics
- **Research context** — Understand broader industry landscape
- **Multi-language coverage** — Monitor both English and Chinese sources

## Prerequisites

- Python 3.10+
- requests library (`pip install requests`)
- Internet access

## License

MIT — See LICENSE file
