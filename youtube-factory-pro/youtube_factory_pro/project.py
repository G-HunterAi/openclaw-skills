from __future__ import annotations

import json
from pathlib import Path

from .schemas import ProjectConfig, ScriptDoc, ScenePlan
from .errors import ConfigError

CONFIG_NAME = "project.json"
SCRIPT_NAME = "script.json"
PLAN_NAME = "plan.json"
APPROVAL_NAME = "approval.json"

def _sha256(path: Path) -> str:
    h = __import__("hashlib").sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 128), b""):
            h.update(chunk)
    return h.hexdigest()

def project_paths(project_dir: Path) -> dict[str, Path]:
    return {
        "root": project_dir,
        "config": project_dir / CONFIG_NAME,
        "script": project_dir / SCRIPT_NAME,
        "plan": project_dir / PLAN_NAME,
        "approval": project_dir / APPROVAL_NAME,
        "assets": project_dir / "assets",
        "work": project_dir / "work",
        "out": project_dir / "out",
    }

def load_config(project_dir: Path) -> ProjectConfig:
    paths = project_paths(project_dir)
    if not paths["config"].exists():
        raise ConfigError(f"Missing project config: {paths['config']}")
    return ProjectConfig.model_validate_json(paths["config"].read_text(encoding="utf-8"))

def save_config(project_dir: Path, cfg: ProjectConfig) -> None:
    paths = project_paths(project_dir)
    paths["root"].mkdir(parents=True, exist_ok=True)
    paths["assets"].mkdir(parents=True, exist_ok=True)
    paths["work"].mkdir(parents=True, exist_ok=True)
    paths["out"].mkdir(parents=True, exist_ok=True)
    paths["config"].write_text(cfg.model_dump_json(indent=2), encoding="utf-8")

def save_script(project_dir: Path, script: ScriptDoc) -> Path:
    p = project_paths(project_dir)["script"]
    p.write_text(script.model_dump_json(indent=2), encoding="utf-8")
    return p

def save_plan(project_dir: Path, plan: ScenePlan) -> Path:
    p = project_paths(project_dir)["plan"]
    p.write_text(plan.model_dump_json(indent=2), encoding="utf-8")
    return p

def load_script(project_dir: Path) -> ScriptDoc:
    p = project_paths(project_dir)["script"]
    return ScriptDoc.model_validate_json(p.read_text(encoding="utf-8"))

def load_plan(project_dir: Path) -> ScenePlan:
    p = project_paths(project_dir)["plan"]
    return ScenePlan.model_validate_json(p.read_text(encoding="utf-8"))

def write_approval(project_dir: Path, note: str, preview_video: Path | None = None) -> Path:
    p = project_paths(project_dir)["approval"]
    payload = {"approved": True, "note": note, "approved_at": __import__("datetime").datetime.utcnow().isoformat()}
    if preview_video is not None and preview_video.exists():
        payload["preview_video"] = str(preview_video)
        payload["preview_sha256"] = _sha256(preview_video)
    p.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return p

def read_approval(project_dir: Path) -> dict:
    p = project_paths(project_dir)["approval"]
    if not p.exists():
        return {}
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return {}

def is_approved(project_dir: Path) -> bool:
    p = project_paths(project_dir)["approval"]
    if not p.exists():
        return False
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        return bool(data.get("approved"))
    except Exception:
        return False
