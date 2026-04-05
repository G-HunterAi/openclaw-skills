from __future__ import annotations

from pathlib import Path
from .schemas import ScenePlan

def _fmt_ts(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h = ms // 3600000
    ms %= 3600000
    m = ms // 60000
    ms %= 60000
    s = ms // 1000
    ms %= 1000
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def write_srt(plan: ScenePlan, out_path: Path) -> Path:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    t = 0.0
    lines = []
    idx = 1
    for sc in plan.scenes:
        caption = (sc.caption or "").strip()
        if not caption:
            t += sc.seconds
            continue
        start = t
        end = t + sc.seconds
        lines.append(str(idx))
        lines.append(f"{_fmt_ts(start)} --> {_fmt_ts(end)}")
        lines.append(caption)
        lines.append("")
        idx += 1
        t = end
    out_path.write_text("\n".join(lines), encoding="utf-8")
    return out_path
