from __future__ import annotations
from typing import Any, Literal
from pydantic import BaseModel, Field

class ProjectConfig(BaseModel):
    project: str
    profile: str
    topic: str
    language: str = "en"
    resolution_preview: str = "1280x720"
    resolution_final: str = "1920x1080"
    fps: int = 30
    require_approval_for_final: bool = True
    broll_provider: str = "none"
    output_dir: str = "out"
    assets_dir: str = "assets"
    work_dir: str = "work"

class ScriptLine(BaseModel):
    idx: int
    text: str
    seconds: float = 4.0

class ScriptDoc(BaseModel):
    title: str
    hook: str
    lines: list[ScriptLine]
    outro: str

class Scene(BaseModel):
    idx: int
    seconds: float
    visual: str
    asset: str | None = None
    caption: str | None = None

class ScenePlan(BaseModel):
    total_seconds: float
    scenes: list[Scene] = Field(default_factory=list)

class RenderResult(BaseModel):
    ok: bool
    kind: Literal["preview","final"]
    video_path: str | None = None
    srt_path: str | None = None
    metadata_path: str | None = None
    error: str | None = None

class SimpleOk(BaseModel):
    ok: bool = True
    message: str | None = None
