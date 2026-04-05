# FFmpeg Video Editor Skill

Translate natural language video editing requests into FFmpeg commands. Generate correct commands for trimming, converting, compressing, resizing, extracting audio, and more.

## Features

- **Smart command generation**: Understands common video editing requests
- **Comprehensive reference**: Covers 15+ operations with examples
- **Platform agnostic**: Works on macOS, Linux, and Windows
- **Quality handling**: Configurable compression with CRF values
- **Format support**: MP4, MKV, WebM, AVI, MOV, FLV, WMV and more
- **Audio tools**: Extract, remove, and manipulate audio tracks
- **Visual effects**: Watermarks, overlays, subtitles, rotation, flipping

## Installation

### macOS
```bash
brew install ffmpeg
```

### Linux
```bash
sudo apt install ffmpeg  # Debian/Ubuntu
sudo dnf install ffmpeg  # RedHat/Fedora
```

### Windows
- Download: https://ffmpeg.org/download.html
- Or: `choco install ffmpeg` (Chocolatey)

Verify: `ffmpeg -version`

## Quick Examples

**Trim a video:**
```bash
ffmpeg -y -hide_banner -i "video.mp4" -ss 00:01:21 -to 00:01:35 -c copy "video_trimmed.mp4"
```

**Compress for email:**
```bash
ffmpeg -y -hide_banner -i "video.mp4" -c:v libx264 -crf 23 -preset medium -c:a aac -b:a 128k "video_compressed.mp4"
```

**Convert to MP4:**
```bash
ffmpeg -y -hide_banner -i "input.mkv" -c:v libx264 -c:a aac "output.mp4"
```

**Extract audio as MP3:**
```bash
ffmpeg -y -hide_banner -i "video.mp4" -vn -acodec libmp3lame "video.mp3"
```

**Resize to 720p:**
```bash
ffmpeg -y -hide_banner -i "video.mp4" -vf "scale=1280:720" -c:a copy "video_720p.mp4"
```

## Use Cases

- **Social media preparation**: Format videos for YouTube, TikTok, Instagram
- **File optimization**: Reduce size for email, messaging, storage
- **Format conversion**: Adapt videos for different platforms or players
- **Audio extraction**: Get MP3 or other audio from video files
- **Video assembly**: Combine clips, add watermarks, burn subtitles
- **Orientation correction**: Rotate or flip videos from phone recordings

## Common Operations

| Operation | Time | File Size | Quality | Difficulty |
|-----------|------|-----------|---------|------------|
| Trim/Cut | Instant (copy codec) | Same | Perfect | Easy |
| Format convert | 2-5 min | Varies | Good | Easy |
| Compress | 5-15 min | 20-50% | Good-Excellent | Easy |
| Resize | 5-15 min | 30-60% | Good | Easy |
| Extract audio | 1-2 min | Much smaller | Perfect | Easy |
| Add watermark | 10-30 min | +5-10% | Good | Medium |
| Speed change | 5-10 min | Same | Perfect | Medium |

## Resources

- **FFmpeg Documentation**: https://ffmpeg.org/documentation.html
- **FFmpeg Filters**: https://ffmpeg.org/ffmpeg-filters.html
- **Codec Selection Guide**: https://trac.ffmpeg.org/wiki/Encode

## License

MIT - See LICENSE file for details
