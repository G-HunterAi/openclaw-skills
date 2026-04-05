from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import urlparse
from shutil import which

from .errors import SafetyError, NetworkError

SAFE_FILENAME_RE = re.compile(r"[^a-zA-Z0-9._-]+")
ALLOWED_SCHEMES = {"https"}
ALLOWED_NETLOCS = {"images.pexels.com","cdn.pixabay.com","images.unsplash.com"}

def safe_slug(s: str, max_len: int = 80) -> str:
    s = s.strip().replace(" ", "_")
    s = SAFE_FILENAME_RE.sub("_", s)
    s = s.strip("._-")
    return (s[:max_len] if len(s) > max_len else s) or "item"

def ensure_ffmpeg_on_path() -> None:
    if which("ffmpeg") is None:
        raise SafetyError("ffmpeg not found on PATH. Install ffmpeg to use render commands.")

def validate_url(url: str) -> None:
    p = urlparse(url)
    if p.scheme not in ALLOWED_SCHEMES:
        raise NetworkError(f"Blocked URL scheme: {p.scheme}")
    if not p.netloc:
        raise NetworkError("URL missing host")
    if p.netloc not in ALLOWED_NETLOCS:
        raise NetworkError(f"Host not allowlisted: {p.netloc}")

def ensure_within_dir(path: Path, base_dir: Path) -> None:
    path = path.resolve()
    base_dir = base_dir.resolve()
    if base_dir not in path.parents and path != base_dir:
        raise SafetyError(f"Path escapes project directory: {path}")
