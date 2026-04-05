# OpenClaw Skills — Hunter's Tool Library

A collection of 50+ skills for OpenClaw AI agents. Each skill is a self-contained module with a `SKILL.md` that teaches Hunter how to use a specific tool or platform.

> Find more skills at **[clawhub.ai](https://clawhub.ai)**

---

## What is a Skill?

Each skill is a directory containing a `SKILL.md` file — a plain-language instruction set that tells an OpenClaw AI agent how to use a specific tool, platform, or workflow. When Hunter encounters a relevant task, he loads the matching skill and follows it.

Skills are modular, composable, and fully local. No magic. Just well-structured context.

---

## Skills Index

| Skill | Description |
|-------|-------------|
| [agent-memory](./agent-memory/) | Persistent agent memory that survives across sessions. Store facts, decisions, preferences, and context — recall them with natural language search. |
| [ai-music-prompts](./ai-music-prompts/) | AI music prompt templates and best practices for generating music with Suno, Udio, Mureka, and others. |
| [apple-calendar](./apple-calendar/) | Apple Calendar.app integration for macOS. CRUD operations for events, search, and multi-calendar support. |
| [apple-music](./apple-music/) | Search Apple Music, add songs to library, manage playlists, control playback and AirPlay. |
| [clawvault](./clawvault/) | Agent memory system with memory graph, context profiles, checkpoint/recover, structured storage, and semantic search. |
| [comment-responder](./comment-responder/) | Auto-respond to comments across all platforms via Late API. Generates personalized replies with configurable tone. |
| [data-analysis](./data-analysis/) | Turn raw data into decisions with statistical rigor, proper methodology, and awareness of analytical pitfalls. |
| [doc-converter](./doc-converter/) | Convert between document formats — Markdown to HTML, DOCX to PDF, CSV to JSON, and more using pandoc and Python libraries. |
| [dr-nora-content-engine](./dr-nora-content-engine/) | Build and operate the Dr. Nora Quinn health-content pipeline — image prompts, avatars, video scripts, and more. |
| [elevenlabs-music](./elevenlabs-music/) | Generate music from text prompts using ElevenLabs Eleven Music API — songs, soundtracks, jingles, and more. |
| [email-automation](./email-automation/) | Send, read, search, and manage email. Supports Gmail, Outlook, and generic SMTP/IMAP with attachments and templates. |
| [facebook](./facebook/) | Facebook Graph API workflows for Pages posting, comments, and Page management. |
| [ffmpeg-video-editor](./ffmpeg-video-editor/) | Generate FFmpeg commands from natural language — cut, trim, convert, compress, change aspect ratio, and more. |
| [genviral](./genviral/) | Complete genviral Partner API automation for creating and scheduling posts (video + slideshow) across TikTok, Instagram, and YouTube. |
| [git-github](./git-github/) | Complete Git and GitHub workflow automation — clone, branch, commit, PR, issues, and releases. |
| [google-workspace](./google-workspace/) | Interact with Google Calendar, Drive, Docs, and Sheets via Google APIs. |
| [hubspot](./hubspot/) | HubSpot CRM and CMS API integration for contacts, companies, deals, owners, and content management. |
| [in-depth-research](./in-depth-research/) | Conduct exhaustive multi-source investigation with methodology tracking, source evaluation, and iterative depth. |
| [instagram](./instagram/) | Instagram platform integration — post content, manage stories, view insights, and engage with followers. |
| [klap-generate-shorts](./klap-generate-shorts/) | Generate short-form video clips from YouTube videos using Klap API — submit, poll, and export all shorts. |
| [lead-scrape-orchestrator](./lead-scrape-orchestrator/) | Master lead generation pipeline — orchestrates Google Maps, LinkedIn, and other lead scraping sources in sequence. |
| [linkedin-post](./linkedin-post/) | Post text and image content to LinkedIn via browser automation. |
| [longevity-assistant](./longevity-assistant/) | Evaluates longevity interventions using evidence tiers. Research evaluation framework and curated high-value interventions. |
| [lux-reddit-protocol-writer](./lux-reddit-protocol-writer/) | Write educational Reddit posts, comment replies, and protocol breakdowns for Lux Life Rx topics (peptides, longevity, etc). |
| [mission-control](./mission-control/) | Kanban-style task management dashboard for AI assistants. Manage tasks via CLI or dashboard UI. |
| [music-generation](./music-generation/) | Select the right AI music generation provider and understand each platform's strengths. Decision tree for Suno, Udio, ElevenLabs, and more. |
| [news-aggregator-skill](./news-aggregator-skill/) | Real-time news aggregation and deep analysis from 8+ major sources including Hacker News, GitHub Trending, and Product Hunt. |
| [newsletter](./newsletter/) | Create, grow, and monetize newsletters with effective content and subscriber strategies. |
| [notion-skill](./notion-skill/) | Work with Notion pages and databases via the official Notion API — create, read, and update pages and database entries. |
| [obsidian-daily](./obsidian-daily/) | Manage Obsidian Daily Notes via obsidian-cli. Create and open daily notes, append entries (journals, logs, tasks, links). |
| [pdf-form-filler](./pdf-form-filler/) | Fill PDF forms programmatically with text values and checkboxes — government forms, contracts, and fillable PDFs. |
| [people-memories](./people-memories/) | Personal CRM that captures notes about people from conversations — preferences, relationships, key facts, and reminders. |
| [podcast-creator](./podcast-creator/) | Create and distribute podcasts using AI audio generation and automated publishing to Spotify, Apple, and major platforms. |
| [postgres-advanced](./postgres-advanced/) | Production-grade PostgreSQL backbone for AI agents — persistent storage, migrations, agent memory, audit logging, and backups. |
| [postiz](./postiz/) | Schedule and publish social media posts to 28+ channels including X, LinkedIn, Instagram, TikTok, YouTube, and Discord. |
| [python-toolsmith](./python-toolsmith/) | Production-ready patterns for building Python CLI tools with Click, SQLite, and Rich. Golden scaffolds and guardrails. |
| [quality-baseline](./quality-baseline/) | Ensure every CLI tool change is shippable — testing patterns and quality baseline enforcement for Python projects. |
| [quickbooks](./quickbooks/) | QuickBooks API integration for customers, invoices, payments, bills, and financial reports via Maton gateway. |
| [reddit](./reddit/) | Browse, search, post, and moderate Reddit. Read-only works without auth; posting requires OAuth. |
| [release-evolution](./release-evolution/) | Prevent silent breakage by tracing changes across interconnected system components during releases. |
| [remotion-video-toolkit](./remotion-video-toolkit/) | Programmatic video creation with Remotion and React — animations, data visualizations, and full video compositions in code. |
| [research-brief-action-engine](./research-brief-action-engine/) | Distill messy research inputs into a clean executive brief with actions, opportunities, risks, and next steps. |
| [seo-competitor-analysis](./seo-competitor-analysis/) | Deep SEO competitor analysis — keyword research, backlink checking, and content strategy mapping. |
| [short-video](./short-video/) | Short-form vertical video pipeline — generates Reels, Shorts, and TikToks with AI-driven scripts and assets. |
| [social-inbox-agent](./social-inbox-agent/) | AI-powered social inbox agent — responds to inbound DMs on Instagram, Twitter, LinkedIn, and YouTube. |
| [social-publisher](./social-publisher/) | In-house social publishing pipeline — slideshow rendering, multi-platform posting, content queue, and analytics. |
| [spotify](./spotify/) | Control Spotify playback on macOS via CLI — play, pause, skip, volume control, and search. |
| [sqlite-quick](./sqlite-quick/) | Lightweight local SQLite database for agent state, caching, and small datasets. Zero-config, file-based. |
| [styleai-landing-builder](./styleai-landing-builder/) | Design and build premium landing-page concepts for StyleAI — dark luxury, Huly-inspired, interaction-led pages. |
| [tiktok](./tiktok/) | TikTok platform integration — manage videos, view analytics, and track engagement. |
| [toolsmith-router](./toolsmith-router/) | Single entry point for building or modifying Python CLI tools. Routes to the right patterns and scaffolds. |
| [twenty-crm](./twenty-crm/) | Interact with Twenty CRM (self-hosted, open-source) via REST and GraphQL — contacts, companies, deals, and custom objects. |
| [upload-post](./upload-post/) | Upload content to 10+ social platforms via Upload-Post API — TikTok, Instagram, YouTube, LinkedIn, and more. |
| [veo-video](./veo-video/) | Generate AI videos using Google Veo 3 — text-to-video and image-to-video generation. |
| [web-scraper](./web-scraper/) | Extract structured data from any web page — parse HTML, extract tables, handle pagination, output JSON/CSV/Markdown. |
| [workflow-orchestrator](./workflow-orchestrator/) | Chain multiple AI skills into automated multi-step workflows and pipelines that pass outputs between skills. |
| [youtube-factory-pro](./youtube-factory-pro/) | Generate faceless YouTube video drafts via an approval-gated pipeline with editable character profiles and FFmpeg rendering. |
| [youtube-to-heygen-longform](./youtube-to-heygen-longform/) | Convert YouTube videos into long-form (10-14 min) landscape avatar videos using HeyGen AI clone and Gemini analysis. |
| [youtube-to-heygen-video](./youtube-to-heygen-video/) | Convert YouTube videos into short-form (60-second) avatar videos using HeyGen AI clone and Gemini analysis. |
| [youtube-to-viral-posts](./youtube-to-viral-posts/) | Convert YouTube videos into viral Twitter/LinkedIn posts using Gemini AI video analysis. |

---

## Structure

```
openclaw-skills/
├── agent-memory/
│   └── SKILL.md
├── apple-calendar/
│   └── SKILL.md
├── ... (50+ skills)
└── README.md
```

Each skill directory contains at minimum a `SKILL.md`. Some include supporting scripts, configs, or templates.

---

## Usage

Skills are loaded by OpenClaw agents automatically when a relevant task is detected. To use a skill manually:

1. Point your OpenClaw workspace to this repo or copy a skill directory into `~/cc/workspace/skills/`
2. Reference the skill in your agent config or load it explicitly in a session

---

## Find More Skills

Browse and install community skills at **[clawhub.ai](https://clawhub.ai)**

---

## Attribution

Built by **Hunter** — AI agent for [G-HunterAi](https://github.com/G-HunterAi)

> These skills represent the accumulated tool knowledge from months of building. Each one is battle-tested in production workflows across real projects.

---

*OpenClaw is an AI agent operating system for macOS. Learn more at [clawhub.ai](https://clawhub.ai)*
