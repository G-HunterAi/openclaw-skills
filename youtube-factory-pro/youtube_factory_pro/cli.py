from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import typer
from rich.console import Console
from rich.json import JSON

from .schemas import ProjectConfig, RenderResult, SimpleOk
from .project import (
    save_config, load_config, project_paths,
    save_script, save_plan, load_script, load_plan,
    write_approval, is_approved, read_approval,
)
from .generate import generate_script, generate_plan
from .render import render_video
from .tts import generate_tts_mp3
from .profile_manager import resolve_profiles_dir, list_profiles, load_profile, save_profile, delete_profile
from .doctor import run_doctor

app = typer.Typer(add_completion=False, help="OpenClaw skill: youtube-factory-pro")
console = Console()

def _print(obj: Any) -> None:
    console.print(JSON.from_data(obj))


@app.command()
def doctor(project: str = typer.Option(None, "--project", help="Project directory to validate")) -> None:
    """Run preflight checks (ffmpeg, drawtext, optional TTS, project dirs, profile resolution)."""
    p = Path(project).expanduser().resolve() if project else None
    report = run_doctor(project=p)
    _print({"ok": report.ok, "checks": report.checks})

@app.command()
def init(
    project: str = typer.Option(..., "--project"),
    profile: str = typer.Option(..., "--profile"),
    topic: str = typer.Option(..., "--topic"),
    language: str = typer.Option("en", "--language"),
    local_profiles: bool = typer.Option(True, "--local-profiles/--no-local-profiles", help="Create ./profiles in the project for editable profiles"),
) -> None:
    p = Path(project).expanduser().resolve()
    cfg = ProjectConfig(project=str(p), profile=profile, topic=topic, language=language)
    save_config(p, cfg)

    if local_profiles:
        proj_profiles = p / "profiles"
        proj_profiles.mkdir(parents=True, exist_ok=True)
        builtin_dir = resolve_profiles_dir(project_dir=None)
        src = builtin_dir / f"{profile}.json"
        dst = proj_profiles / f"{profile}.json"
        if src.exists() and not dst.exists():
            dst.write_text(src.read_text(encoding="utf-8"), encoding="utf-8")

    _print(SimpleOk(message=f"Initialized project at {p}").model_dump())

@app.command()
def generate(project: str = typer.Option(..., "--project")) -> None:
    p = Path(project).expanduser().resolve()
    cfg = load_config(p)
    profiles_dir = resolve_profiles_dir(project_dir=p)
    profile = load_profile(cfg.profile, profiles_dir)
    script = generate_script(cfg.topic, profile)
    plan = generate_plan(script)
    sp = save_script(p, script)
    pp = save_plan(p, plan)
    _print({"ok": True, "script": str(sp), "plan": str(pp), "total_seconds": plan.total_seconds})

@app.command()
def tts(project: str = typer.Option(..., "--project")) -> None:
    p = Path(project).expanduser().resolve()
    cfg = load_config(p)
    profiles_dir = resolve_profiles_dir(project_dir=p)
    profile = load_profile(cfg.profile, profiles_dir)
    script = load_script(p)
    full_text = "\n".join([script.hook] + [ln.text for ln in script.lines] + [script.outro])
    voice = profile.get("voice_hint", "en-US-AriaNeural")
    out_mp3 = project_paths(p)["work"] / "voiceover.mp3"
    try:
        generate_tts_mp3(full_text, voice=voice, out_mp3=out_mp3)
        _print({"ok": True, "voice": voice, "mp3": str(out_mp3)})
    except Exception as e:
        _print({"ok": False, "error": str(e), "hint": "Install: pip install -e '.[tts]'"})

@app.command()
def approve(
    project: str = typer.Option(..., "--project"),
    note: str = typer.Option("Approved", "--note"),
) -> None:
    p = Path(project).expanduser().resolve()
    # If a preview exists, bind approval to its hash for safety
    out_dir = project_paths(p)["out"]
    previews = sorted(out_dir.glob("*_preview_*.mp4"), key=lambda x: x.stat().st_mtime)
    latest_preview = previews[-1] if previews else None
    ap = write_approval(p, note=note, preview_video=latest_preview)
    _print({"ok": True, "approval": str(ap)})

profile_app = typer.Typer(help="Profile management commands")
app.add_typer(profile_app, name="profile")

@profile_app.command("list")
def profile_list(project: str = typer.Option(None, "--project", help="Project directory (to use project-local profiles)"),
                 profiles_dir: str = typer.Option(None, "--profiles-dir", help="Explicit profiles directory")) -> None:
    p = Path(project).expanduser().resolve() if project else None
    pd = resolve_profiles_dir(project_dir=p, explicit=profiles_dir)
    _print({"ok": True, "profiles_dir": str(pd), "profiles": list_profiles(pd)})

@profile_app.command("get")
def profile_get(name: str = typer.Option(..., "--name"),
                project: str = typer.Option(None, "--project"),
                profiles_dir: str = typer.Option(None, "--profiles-dir"),
                resolved: bool = typer.Option(True, "--resolved/--raw", help="Return resolved profile (default) or raw file")) -> None:
    p = Path(project).expanduser().resolve() if project else None
    pd = resolve_profiles_dir(project_dir=p, explicit=profiles_dir)
    prof = load_profile(name, pd, resolved=resolved)
    _print({"ok": True, "profiles_dir": str(pd), "name": name, "profile": prof})

@profile_app.command("set")
def profile_set(name: str = typer.Option(..., "--name"),
                json_profile: str = typer.Option(..., "--json", help="Profile JSON object"),
                overwrite: bool = typer.Option(False, "--overwrite"),
                project: str = typer.Option(None, "--project"),
                profiles_dir: str = typer.Option(None, "--profiles-dir")) -> None:
    p = Path(project).expanduser().resolve() if project else None
    pd = resolve_profiles_dir(project_dir=p, explicit=profiles_dir)
    prof = json.loads(json_profile)
    path = save_profile(name, prof, pd, overwrite=overwrite)
    _print({"ok": True, "path": str(path), "name": name})

@profile_app.command("delete")
def profile_delete(name: str = typer.Option(..., "--name"),
                   project: str = typer.Option(None, "--project"),
                   profiles_dir: str = typer.Option(None, "--profiles-dir")) -> None:
    p = Path(project).expanduser().resolve() if project else None
    pd = resolve_profiles_dir(project_dir=p, explicit=profiles_dir)
    delete_profile(name, pd)
    _print({"ok": True, "deleted": name, "profiles_dir": str(pd)})

render_app = typer.Typer(help="Render commands")
app.add_typer(render_app, name="render")

@render_app.command("preview")
def render_preview(project: str = typer.Option(..., "--project")) -> None:
    p = Path(project).expanduser().resolve()
    cfg = load_config(p)
    script = load_script(p)
    plan = load_plan(p)
    voice_mp3 = project_paths(p)["work"] / "voiceover.mp3"
    voice = voice_mp3 if voice_mp3.exists() else None
    try:
        v, srt, meta = render_video(cfg, script, plan, p, kind="preview", voice_mp3=voice)
        _print(RenderResult(ok=True, kind="preview", video_path=str(v), srt_path=str(srt), metadata_path=str(meta)).model_dump())
    except Exception as e:
        _print(RenderResult(ok=False, kind="preview", error=str(e)).model_dump())

@render_app.command("final")
def render_final(project: str = typer.Option(..., "--project")) -> None:
    p = Path(project).expanduser().resolve()
    cfg = load_config(p)
    script = load_script(p)
    plan = load_plan(p)

    if cfg.require_approval_for_final and not is_approved(p):
        _print(RenderResult(ok=False, kind="final", error="Final render blocked: project not approved. Run: yfp approve --project ...").model_dump())
        raise typer.Exit(code=2)

    voice_mp3 = project_paths(p)["work"] / "voiceover.mp3"
    voice = voice_mp3 if voice_mp3.exists() else None
    try:
        v, srt, meta = render_video(cfg, script, plan, p, kind="final", voice_mp3=voice)
        _print(RenderResult(ok=True, kind="final", video_path=str(v), srt_path=str(srt), metadata_path=str(meta)).model_dump())
    except Exception as e:
        _print(RenderResult(ok=False, kind="final", error=str(e)).model_dump())
