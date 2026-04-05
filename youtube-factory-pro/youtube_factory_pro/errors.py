from __future__ import annotations

class YFPSkillError(Exception):
    """Base exception for youtube-factory-pro."""

class ConfigError(YFPSkillError):
    """Missing or invalid configuration."""

class SafetyError(YFPSkillError):
    """Input or execution failed safety checks."""

class RenderError(YFPSkillError):
    """FFmpeg render failed."""

class NetworkError(YFPSkillError):
    """Network fetch failed or blocked."""
