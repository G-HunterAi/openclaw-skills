from __future__ import annotations

import asyncio
from pathlib import Path

from .errors import RenderError

def edge_tts_available() -> bool:
    try:
        import edge_tts  # type: ignore
        return True
    except Exception:
        return False

async def _edge_generate(text: str, voice: str, out_mp3: Path) -> None:
    import edge_tts  # type: ignore
    communicate = edge_tts.Communicate(text=text, voice=voice)
    await communicate.save(str(out_mp3))

def generate_tts_mp3(text: str, voice: str, out_mp3: Path) -> Path:
    out_mp3.parent.mkdir(parents=True, exist_ok=True)
    if not edge_tts_available():
        raise RenderError("Edge TTS not installed. Install extras: pip install -e '.[tts]'")
    asyncio.run(_edge_generate(text, voice, out_mp3))
    return out_mp3
