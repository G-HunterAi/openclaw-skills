from __future__ import annotations

import subprocess
from dataclasses import dataclass
from pathlib import Path
from shutil import which
from typing import Any

from .errors import SafetyError
from .safety import ensure_ffmpeg_on_path
from .profile_manager import resolve_profiles_dir, load_profile_resolved, list_profiles
from .project import load_config, project_paths

@dataclass(frozen=True)
class DoctorReport:
    ok: bool
    checks: list[dict[str, Any]]

def _check(name: str, ok: bool, detail: str) -> dict[str, Any]:
    return {"name": name, "ok": ok, "detail": detail}

def run_doctor(project: Path | None = None) -> DoctorReport:
    checks: list[dict[str, Any]] = []

    # ffmpeg presence
    ff = which("ffmpeg")
    checks.append(_check("ffmpeg_on_path", ff is not None, ff or "ffmpeg not found"))

    # ffmpeg drawtext availability
    if ff is not None:
        try:
            proc = subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True, check=False)
            has_drawtext = " drawtext " in proc.stdout or "\ndrawtext\n" in proc.stdout or "drawtext" in proc.stdout
            checks.append(_check("ffmpeg_drawtext_filter", has_drawtext, "drawtext present" if has_drawtext else "drawtext missing"))
        except Exception as e:
            checks.append(_check("ffmpeg_drawtext_filter", False, f"error: {e}"))

    # edge-tts optional
    try:
        import edge_tts  # type: ignore
        checks.append(_check("edge_tts_optional", True, "edge-tts installed"))
    except Exception:
        checks.append(_check("edge_tts_optional", True, "edge-tts not installed (optional)"))

    # project checks
    if project is not None:
        try:
            cfg = load_config(project)
            checks.append(_check("project_config", True, "project.json loaded"))
            paths = project_paths(project)
            # writable dirs
            for dkey in ["out", "work", "assets"]:
                d = paths[dkey]
                d.mkdir(parents=True, exist_ok=True)
                testfile = d / ".write_test"
                testfile.write_text("ok", encoding="utf-8")
                testfile.unlink()
                checks.append(_check(f"writable_{dkey}", True, str(d)))
            # profile resolution
            pd = resolve_profiles_dir(project_dir=project)
            profs = list_profiles(pd)
            checks.append(_check("profiles_dir", True, str(pd)))
            checks.append(_check("profiles_count", True, str(len(profs))))
            try:
                _ = load_profile_resolved(cfg.profile, pd)
                checks.append(_check("profile_resolved", True, cfg.profile))
            except Exception as e:
                checks.append(_check("profile_resolved", False, str(e)))
        except Exception as e:
            checks.append(_check("project_config", False, str(e)))

    ok = all(c["ok"] for c in checks)
    return DoctorReport(ok=ok, checks=checks)
