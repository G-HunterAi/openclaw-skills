from pathlib import Path
from youtube_factory_pro.schemas import ProjectConfig
from youtube_factory_pro.project import save_config, load_config
from youtube_factory_pro.safety import safe_slug

def test_safe_slug():
    assert safe_slug("Hello, world!") == "Hello_world"

def test_config_roundtrip(tmp_path: Path):
    p = tmp_path / "proj"
    cfg = ProjectConfig(project=str(p), profile="dr_nora_quinn", topic="test topic")
    save_config(p, cfg)
    loaded = load_config(p)
    assert loaded.topic == "test topic"
