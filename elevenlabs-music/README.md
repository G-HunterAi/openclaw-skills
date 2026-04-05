# ElevenLabs Music Generation Skill

Generate original music from text prompts using the ElevenLabs Eleven Music API. Create songs with AI-generated lyrics, vocals, and instrumental tracks in any genre or style.

## Features

- **Text-to-music** — Generate complete songs from descriptions
- **AI lyrics** — Automatic lyrical content generation
- **Multi-language** — Vocals in English, Spanish, Portuguese, German, Japanese, and more
- **Instrumental mode** — Generate background music without vocals
- **Duration control** — Up to 10 minutes per track
- **Style flexibility** — Any genre, era, or musical style

## Requirements

- ElevenLabs API key (Creator plan or higher)
- Python with uv package manager
- ELEVENLABS_API_KEY environment variable set

## Installation

Set your API key:

```bash
export ELEVENLABS_API_KEY="your_key_here"
```

## Quick Start

```bash
# Generate a 30-second track
uv run scripts/generate_music.py "upbeat jazz piano"

# 3-minute orchestral composition
uv run scripts/generate_music.py "epic orchestral battle music" --length 180

# Instrumental lo-fi beats
uv run scripts/generate_music.py "lo-fi hip hop beats" --instrumental

# Save to custom location
uv run scripts/generate_music.py "romantic bossa nova" -o ~/music/new_track.mp3
```

See `SKILL.md` for prompt engineering tips and comprehensive examples.

## Pricing

- Creator plan required
- Pay-per-minute model
- Check ElevenLabs dashboard for current rates

## License

MIT License — See LICENSE file
