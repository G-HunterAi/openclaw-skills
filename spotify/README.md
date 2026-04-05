# Spotify Skill

Control Spotify playback on macOS using the shpotify CLI and AppleScript. No API keys or authentication required.

## Features

- **Playback control** — Play, pause, skip, stop
- **Volume control** — Raise, lower, or set to specific level
- **Artist/album/playlist playback** — Use Spotify URIs to queue content
- **Status display** — Show current playing track
- **Shuffle and repeat** — Control playback modes

## Requirements

- macOS with Spotify desktop app installed
- Homebrew
- shpotify CLI

## Installation

```bash
brew install shpotify
```

Verify installation:

```bash
spotify status
```

## Quick Start

```bash
# Check what's playing
spotify status

# Play/pause
spotify play
spotify pause

# Skip tracks
spotify next
spotify prev

# Volume control
spotify vol 75
spotify vol up
spotify vol down

# Play an artist
osascript -e 'tell application "Spotify" to play track "spotify:artist:6l3HvQ5qqj6DFQLz5qLjpA"'
```

See `SKILL.md` for comprehensive command reference.

## Finding Spotify URIs

1. Open Spotify desktop app
2. Right-click artist/album/playlist
3. Copy Spotify URI
4. Use URI in AppleScript command

## License

MIT License — See LICENSE file
