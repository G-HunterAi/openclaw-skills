from pathlib import Path
from youtube_factory_pro.profile_manager import save_profile, load_profile, list_profiles

def test_profile_save_load(tmp_path: Path):
    pd = tmp_path / "profiles"
    prof = {"display_name":"Test","voice_hint":"en-US-AriaNeural","intro":"hi","outro":"bye","style":"x"}
    save_profile("my_profile", prof, pd, overwrite=False)
    loaded = load_profile("my_profile", pd)
    assert loaded["display_name"] == "Test"
    assert "my_profile" in list_profiles(pd)

def test_profile_inheritance(tmp_path: Path):
    pd = tmp_path / "profiles"
    base = {"display_name":"Base","voice_hint":"en-US-AriaNeural","intro":"base","outro":"base","style":"base"}
    child = {"extends":"base_prof","intro":"child intro"}
    save_profile("base_prof", base, pd, overwrite=False)
    save_profile("child_prof", child, pd, overwrite=False)
    from youtube_factory_pro.profile_manager import load_profile_resolved
    resolved = load_profile_resolved("child_prof", pd)
    assert resolved["display_name"] == "Base"
    assert resolved["intro"] == "child intro"
