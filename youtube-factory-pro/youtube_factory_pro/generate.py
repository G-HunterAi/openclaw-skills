from __future__ import annotations

from .profile_manager import load_profile
from .schemas import ScriptDoc, ScriptLine, ScenePlan, Scene

def generate_script(topic: str, profile: dict) -> ScriptDoc:
    title = topic.strip().capitalize()
    hook = f"{profile.get('intro','')} {topic.strip().rstrip('.')} — here are the key points."
    bullets = [
        "Point 1: Start with the simplest action you can do today.",
        "Point 2: Track one metric so you can see if it’s working.",
        "Point 3: Avoid overcomplicating—consistency beats intensity.",
        "Point 4: Use a small checklist to stay on plan.",
        "Point 5: Reassess weekly and adjust one variable at a time.",
        "Point 6: Keep it sustainable—your future self should thank you.",
    ]
    lines = [ScriptLine(idx=i+1, text=b, seconds=4.0) for i, b in enumerate(bullets)]
    outro = profile.get("outro", "Thanks for watching.")
    return ScriptDoc(title=title, hook=hook, lines=lines, outro=outro)

def generate_plan(script: ScriptDoc) -> ScenePlan:
    scenes = [Scene(idx=0, seconds=5.0, visual="Hook title card", caption=script.hook)]
    for ln in script.lines:
        scenes.append(Scene(idx=ln.idx, seconds=float(ln.seconds), visual=f"Kinetic text scene {ln.idx}", caption=ln.text))
    scenes.append(Scene(idx=len(script.lines)+1, seconds=4.0, visual="Outro card", caption=script.outro))
    total = sum(s.seconds for s in scenes)
    return ScenePlan(total_seconds=total, scenes=scenes)
