# Apple Music Skill

Control Apple Music on macOS via AppleScript (local playback) or MusicKit API (search, library, playlists). No API key required for basic playback control.

## Features

- **Local playback control** — Play, pause, skip, adjust volume (no setup)
- **API-based search** — Search songs, albums, artists (requires MusicKit setup)
- **Library management** — Add songs to your library
- **Playlist management** — Create playlists and add tracks
- **AirPlay control** — List and select AirPlay devices
- **Current status** — View now playing information

## Requirements

- macOS with Music.app
- Node.js and curl (for API commands)
- Apple Developer account and MusicKit key (for API features)
- Active Apple Music subscription (for API-based operations)

## Installation

Scripts are ready to use. For API features, run:

```bash
./launch-setup.sh
```

## Quick Start

```bash
# Play/pause (no setup needed)
./apple-music.sh player play
./apple-music.sh player pause

# List AirPlay devices
./apple-music.sh airplay list

# Search for a song (requires setup)
./apple-music.sh search "Taylor Swift" --type songs --limit 5

# Add to library (requires setup)
./apple-music.sh library add <song-id>
```

See `SKILL.md` for comprehensive command reference.

## License

MIT License — See LICENSE file
