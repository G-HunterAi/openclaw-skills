# YouTube Factory Pro

A safe, approval-gated faceless video generation pipeline. Create video drafts with customizable character profiles, preview before finalizing, and render only with explicit approval.

## Features

- **Character profiles** — Editable JSON presets for voice and style
- **Script generation** — Deterministic template-based content creation
- **Preview rendering** — Watermarked videos for review
- **Approval gating** — Blocks final render until approved
- **Voiceover** — Optional Edge TTS integration
- **FFmpeg rendering** — High-quality video output
- **Safety controls** — No arbitrary command execution, filename sanitization

## Requirements

- FFmpeg (installed and on PATH)
- Python 3.11+
- Optional: Edge TTS (`pip install -e ".[tts]"`)

## Installation

```bash
pip install youtube-factory-pro
```

## Quick Start

```bash
# Create project
yfp init --project ./my_video --profile default_host --topic "Productivity tips"

# Generate script
yfp generate --project ./my_video

# Preview render
yfp render preview --project ./my_video

# Approve
yfp approve --project ./my_video --note "Looks great"

# Final render
yfp render final --project ./my_video
```

See `SKILL.md` for comprehensive command reference and workflow.

## Project Structure

```
my_video/
  project.json        # Project config
  script.json         # Generated script
  plan.json           # Scene plan
  approval.json       # Approval record
  profiles/           # Custom character profiles
  out/                # Rendered videos
```

## Customizing Profiles

```bash
# View profile
yfp profile get --name default_host

# Create custom profile
yfp profile set --name my_profile --json '{"voice":"...", "style":"..."}' --overwrite

# List all
yfp profile list
```

## Preflight Check

```bash
yfp doctor --project ./my_video
```

## License

MIT License — See LICENSE file
