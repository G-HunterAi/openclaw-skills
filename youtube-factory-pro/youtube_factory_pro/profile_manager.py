from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .errors import ConfigError, SafetyError
from .safety import safe_slug

DEFAULT_PROFILES_DIRNAME = "profiles"

def _builtin_profiles_dir() -> Path:
    return Path(__file__).resolve().parent / DEFAULT_PROFILES_DIRNAME

def resolve_profiles_dir(project_dir: Path | None = None, explicit: str | None = None) -> Path:
    """Resolve the profiles directory in priority order:
    1) explicit path (--profiles-dir)
    2) project-local ./profiles (if exists)
    3) builtin package profiles
    """
    if explicit:
        p = Path(explicit).expanduser().resolve()
        p.mkdir(parents=True, exist_ok=True)
        return p
    if project_dir is not None:
        candidate = (Path(project_dir).expanduser().resolve() / "profiles")
        if candidate.exists():
            candidate.mkdir(parents=True, exist_ok=True)
            return candidate
    return _builtin_profiles_dir()

def list_profiles(profiles_dir: Path) -> list[str]:
    if not profiles_dir.exists():
        return []
    return sorted([p.stem for p in profiles_dir.glob("*.json") if p.is_file()])

def _read_profile_file(name: str, profiles_dir: Path) -> dict[str, Any]:
    p = profiles_dir / f"{name}.json"
    if not p.exists():
        raise ConfigError(f"Unknown profile: {name}. Expected {p.name} in {profiles_dir}")
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:
        raise ConfigError(f"Profile JSON invalid: {p.name}: {e}") from e

def _deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = dict(base)
    for k, v in override.items():
        if k == "extends":
            continue
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_merge(out[k], v)  # type: ignore[arg-type]
        else:
            out[k] = v
    return out

def load_profile_raw(profile_name: str, profiles_dir: Path) -> dict[str, Any]:
    """Load a single profile file without resolving inheritance."""
    return _read_profile_file(profile_name, profiles_dir)

def load_profile(profile_name: str, profiles_dir: Path, resolved: bool = True) -> dict[str, Any]:
    """Load a profile. If resolved=True (default), resolve inheritance via `extends`."""
    return load_profile_resolved(profile_name, profiles_dir) if resolved else load_profile_raw(profile_name, profiles_dir)

def load_profile_resolved(profile_name: str, profiles_dir: Path, max_depth: int = 10) -> dict[str, Any]:
    """Resolve a profile inheritance chain using `extends` and deep-merge base -> child.

    - Child keys override parent keys.
    - Dict values are deep-merged.
    - Cycles and overly-deep chains are blocked.
    """
    chain: list[str] = []
    seen: set[str] = set()
    current = profile_name
    depth = 0

    while True:
        depth += 1
        if depth > max_depth:
            raise ConfigError(f"Profile inheritance too deep (>{max_depth}). Check extends chain.")
        if current in seen:
            raise ConfigError(f"Cycle detected in profile inheritance: {' -> '.join(chain + [current])}")
        seen.add(current)

        data = _read_profile_file(current, profiles_dir)
        chain.append(current)

        parent = data.get("extends")
        if not parent:
            break
        current = str(parent)

    # chain is [requested, ..., base]; reverse to merge base -> requested
    merged: dict[str, Any] = {}
    for name in reversed(chain):
        d = _read_profile_file(name, profiles_dir)
        merged = _deep_merge(merged, d)
    merged.pop("extends", None)
    return merged

def save_profile(profile_name: str, profile: dict[str, Any], profiles_dir: Path, overwrite: bool = False) -> Path:
    profiles_dir.mkdir(parents=True, exist_ok=True)
    safe_name = safe_slug(profile_name, max_len=64)
    p = profiles_dir / f"{safe_name}.json"
    if p.exists() and not overwrite:
        raise SafetyError(f"Profile already exists: {p}. Use --overwrite to replace.")
    p.write_text(json.dumps(profile, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return p

def delete_profile(profile_name: str, profiles_dir: Path) -> None:
    p = profiles_dir / f"{profile_name}.json"
    if not p.exists():
        raise ConfigError(f"Profile not found: {profile_name}")
    p.unlink()
