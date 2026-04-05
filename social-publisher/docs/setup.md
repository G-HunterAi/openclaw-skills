# Setup

## Requirements
- Bash 3.2+ (macOS arm64 compatible)
- FFmpeg in PATH
- curl in PATH

## Environment variables
- `UPLOAD_POST_API_KEY` — API key for upload-post.
- `UPLOAD_POST_PROFILE` — profile/user identifier for upload-post.
- `PUBLISHER_PAUSED` — optional runtime override (`true` disables posting).
- `SLIDE_DURATION_SECONDS` — optional override of per-slide duration (default 3).

## Initialize
```bash
cd skills/social-publisher
chmod +x scripts/*.sh
```
