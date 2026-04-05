from __future__ import annotations

import subprocess
from pathlib import Path

from .errors import RenderError
from .safety import ensure_ffmpeg_on_path


def _run(cmd: list[str]) -> None:
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RenderError(f"Command failed: {' '.join(cmd)}\n{proc.stderr.strip() or proc.stdout.strip()}")


def _make_text_card_pillow(out_png: Path, text: str, size: str = "1920x1080") -> Path:
    """Fallback: create a title card using Pillow (no ffmpeg drawtext needed)."""
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        raise RenderError("Pillow not installed. Run: pip install Pillow")

    w, h = (int(x) for x in size.split("x"))
    img = Image.new("RGB", (w, h), color=(0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Try to use a system font; fall back to default
    font = None
    for font_path in [
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]:
        if Path(font_path).exists():
            try:
                font = ImageFont.truetype(font_path, size=52)
                break
            except Exception:
                pass
    if font is None:
        font = ImageFont.load_default()

    # Word-wrap text
    words = text.split()
    lines, current = [], []
    for word in words:
        current.append(word)
        test = " ".join(current)
        bbox = draw.textbbox((0, 0), test, font=font)
        if bbox[2] > w - 120:
            if len(current) > 1:
                current.pop()
                lines.append(" ".join(current))
                current = [word]
            else:
                lines.append(test)
                current = []
    if current:
        lines.append(" ".join(current))

    # Center the block
    line_h = 64
    total_h = len(lines) * line_h
    y = (h - total_h) // 2
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        x = (w - (bbox[2] - bbox[0])) // 2
        draw.text((x, y), line, fill=(255, 255, 255), font=font)
        y += line_h

    out_png.parent.mkdir(parents=True, exist_ok=True)
    img.save(str(out_png))
    return out_png


def make_text_card(out_png: Path, text: str, size: str = "1920x1080") -> Path:
    """Create a title card image. Uses Pillow (reliable) with ffmpeg drawtext as fallback."""
    out_png.parent.mkdir(parents=True, exist_ok=True)

    # Try Pillow first (more reliable across systems)
    try:
        return _make_text_card_pillow(out_png, text, size)
    except Exception:
        pass

    # Fallback: ffmpeg drawtext with -frames:v 1 -update 1 for single PNG output
    ensure_ffmpeg_on_path()
    txt_path = out_png.with_suffix(".txt")
    safe_text = (text or "").replace("\r\n", "\n").replace("\r", "\n")[:400]
    txt_path.write_text(safe_text, encoding="utf-8")

    cmd = [
        "ffmpeg", "-y",
        "-f", "lavfi", "-i", f"color=c=black:s={size}:d=1",
        "-vf",
        "drawtext=fontcolor=white:fontsize=48:x=(w-text_w)/2:y=(h-text_h)/2:"
        f"textfile='{txt_path.as_posix()}':reload=0",
        "-frames:v", "1", "-update", "1",
        str(out_png),
    ]
    _run(cmd)
    return out_png
