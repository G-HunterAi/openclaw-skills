---
name: youtube-factory-pro
version: 0.1.3
description: Generate faceless video drafts using a safe, approval-gated pipeline. Create editable character profiles, deterministic scripts, and renders with optional voiceover. Final render blocked until explicitly approved.
author: G-HunterAi
license: MIT
status: production-mvp
runtime: python3.11
entrypoint: yfp
tags: [video, youtube, automation, ffmpeg, tts, approval-workflow, safety, profiles]
platforms: [macos, linux, windows]
category: media
emoji: "🎬"
metadata: {"clawdbot":{"emoji":"🎬"}}
---

# youtube-factory-pro

## Purpose

`youtube-factory-pro` generates faceless video drafts using a **safe, approval-gated** pipeline designed for AI agents.

MVP includes:
- **Editable character profiles** (voice/style presets)
- Deterministic script + scene plan generation (template-based)
- Optional voiceover via Edge TTS
- FFmpeg rendering for **preview** (watermarked) and **final**
- Final render blocked unless explicitly approved

---

## When to Use

- Creating faceless video content from scripts
- Generating video previews for approval before final rendering
- Automating video production with character profiles
- Testing video layouts and timing before finalization

## When NOT to Use

- Videos requiring real-time interaction or live content
- Projects needing advanced editing features beyond FFmpeg
- High-complexity scene compositions or 3D elements
- Operating without explicit approval before final render

---

## Editable Profiles (Key Feature)

Profiles are **JSON files** and can be edited, replaced, or expanded at any time.

Resolution order:
1) `--profiles-dir` (explicit path; centralized management)
2) `./<project>/profiles/` (project-local; recommended for iteration)
3) builtin package `youtube_factory_pro/profiles/`

Profile commands:
- `yfp profile list`
- `yfp profile get --name <profile>`
- `yfp profile set --name <profile> --json '{...}' [--overwrite]`
- `yfp profile delete --name <profile>`

`yfp init` (default) creates a project-local `./profiles/` folder to make profiles easy to edit without touching the package.

---

## Core Workflow (MVP)

1) `init` project bundle
2) `generate` script and plan
3) optional `tts` voiceover
4) `render preview` (watermarked)
5) `approve` (writes `approval.json`)
6) `render final`

---

## Commands (MVP)

```bash
yfp init --project ./projects/my_project --profile default_host --topic "3 tips for better productivity"
yfp generate --project ./projects/my_project
pip install -e ".[tts]"   # optional
yfp tts --project ./projects/my_project
yfp render preview --project ./projects/my_project
yfp approve --project ./projects/my_project --note "Approved"
yfp render final --project ./projects/my_project
```

---

## Outputs & Artifacts

Project bundle files:
- `project.json`, `script.json`, `plan.json`, `approval.json`

Render outputs in `./out`:
- `*_preview_*.mp4`, `*_final_*.mp4`
- `*_preview.srt`, `*_final.srt`
- `*_preview_*.json`, `*_final_*.json` (render metadata)

---

## Safety & Controls

- **Approval gate** blocks final render unless approved.
- No `shell=True` usage.
- Fixed-form FFmpeg commands (no arbitrary command execution).
- Filenames are slug-sanitized.

Exit codes:
- `0` success
- `2` final render blocked due to missing approval

---

## Profile Inheritance

Profiles may include an `extends` field to inherit from a base profile and override fields. Use `yfp profile get --resolved` to see the merged result.

## Preflight Checks

Use `yfp doctor [--project <dir>]` to validate ffmpeg/drawtext, optional TTS, project directories, and profile resolution.

## Approval Binding (Safety)

When you run `yfp approve`, if a preview video exists the approval file will store a `preview_sha256` hash. Final render verifies the hash matches the latest preview to prevent rendering a different plan than the approved preview.

---

## Error Handling

| Error | Cause | Solution |
|-------|-------|----------|
| `ffmpeg not found` | FFmpeg not installed or not on PATH | Install via brew: `brew install ffmpeg` |
| `Final render blocked` | Approval not yet given | Run `yfp approve` first to unblock |
| `Profile not found` | Profile name doesn't exist | List available: `yfp profile list` |
| `Project not found` | Project directory doesn't exist | Create with `yfp init` first |
| `TTS dependency missing` | Optional TTS not installed | Run `pip install -e ".[tts]"` |

---

## Works Well With

- ffmpeg-video-editor — Post-process final renders with effects
- image-gen — Generate custom thumbnails or background images
- remotion-video-toolkit — Combine with advanced animations
- upload-post — Automate YouTube upload workflow

---

## Requirements

- `ffmpeg` installed and on PATH
- Python 3.11+
- Optional TTS: `pip install -e ".[tts]"`

---

## Roadmap

- v0.2.0: LLM-based script generation with sanitization, asset fetching, thumbnails
- v0.3.0: batch mode, transitions, templates
- v1.0.0: YouTube upload (explicit opt-in + double approval)
