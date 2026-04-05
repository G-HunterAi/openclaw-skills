from __future__ import annotations

import json
import subprocess
from pathlib import Path
from datetime import datetime

from .schemas import ProjectConfig, ScenePlan, ScriptDoc
from .errors import RenderError
from .safety import ensure_ffmpeg_on_path, safe_slug
from .assets import make_text_card
from .captions import write_srt

def _run(cmd: list[str]) -> None:
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RenderError(f"FFmpeg failed: {' '.join(cmd)}\n{proc.stderr.strip() or proc.stdout.strip()}")

def _concat_list(paths: list[Path], out_txt: Path) -> Path:
    out_txt.parent.mkdir(parents=True, exist_ok=True)
    out_txt.write_text("\n".join([f"file '{p.as_posix()}'" for p in paths]), encoding="utf-8")
    return out_txt

def _ensure_cards(cfg: ProjectConfig, plan: ScenePlan, project_dir: Path, size: str) -> list[Path]:
    assets_dir = project_dir / cfg.assets_dir / "cards"
    assets_dir.mkdir(parents=True, exist_ok=True)
    imgs: list[Path] = []
    for sc in plan.scenes:
        p = assets_dir / f"scene_{sc.idx:02d}.png"
        text = (sc.caption or sc.visual or "").strip()
        if not p.exists():
            make_text_card(p, text=text[:120], size=size)
        imgs.append(p)
    return imgs

def render_video(cfg: ProjectConfig, script: ScriptDoc, plan: ScenePlan, project_dir: Path, kind: str, voice_mp3: Path | None = None):
    ensure_ffmpeg_on_path()
    out_dir = project_dir / cfg.output_dir
    work_dir = project_dir / cfg.work_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    work_dir.mkdir(parents=True, exist_ok=True)

    size = cfg.resolution_preview if kind == "preview" else cfg.resolution_final
    fps = cfg.fps

    imgs = _ensure_cards(cfg, plan, project_dir, size=size)

    clips: list[Path] = []
    for sc, img in zip(plan.scenes, imgs):
        clip = work_dir / f"clip_{sc.idx:02d}.mp4"
        if not clip.exists():
            cmd = ["ffmpeg","-y","-loop","1","-i", str(img), "-t", str(sc.seconds), "-r", str(fps),
                   "-vf", f"scale={size}", "-pix_fmt","yuv420p", str(clip)]
            _run(cmd)
        clips.append(clip)

    concat_list = _concat_list(clips, work_dir / "concat.txt")
    video_no_audio = work_dir / f"{kind}_video_no_audio.mp4"
    _run(["ffmpeg","-y","-f","concat","-safe","0","-i", str(concat_list), "-c","copy", str(video_no_audio)])

    srt_path = out_dir / f"{safe_slug(script.title)}_{kind}.srt"
    write_srt(plan, srt_path)

    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    out_video = out_dir / f"{safe_slug(script.title)}_{kind}_{timestamp}.mp4"

    if voice_mp3 is None:
        total = plan.total_seconds
        silent = work_dir / "silent.mp3"
        if not silent.exists():
            _run(["ffmpeg","-y","-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-t", str(total), str(silent)])
        voice_mp3 = silent

    cmd = ["ffmpeg","-y","-i", str(video_no_audio), "-i", str(voice_mp3), "-c:v","libx264","-c:a","aac","-shortest"]
    if kind == "preview":
        cmd += ["-vf","drawtext=fontcolor=white:fontsize=40:x=40:y=40:text='PREVIEW - NOT APPROVED'"]
    cmd += [str(out_video)]
    _run(cmd)

    meta_path = out_dir / f"{safe_slug(script.title)}_{kind}_{timestamp}.json"
    meta = {
        "title": script.title,
        "kind": kind,
        "topic": cfg.topic,
        "profile": cfg.profile,
        "video": str(out_video),
        "srt": str(srt_path),
        "generated_at": datetime.utcnow().isoformat(),
        "total_seconds": plan.total_seconds,
    }
    meta_path.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return out_video, srt_path, meta_path
