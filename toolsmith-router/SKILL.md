# Toolsmith Router (Meta-Skill)

## Purpose
Single entry point for OpenClaw when building or modifying Python CLI tools.
Routes tasks to the correct skill(s) and enforces stability and continuity.

## Routing Rules

### If the task involves **Python CLI build/modification** (Click/argparse/typer, modular multi-file tools, SQLite, structured console output):
Load:
- python-toolsmith (primary)
- quality-baseline (always)

### If the task changes **SQLite schema**, **output formats**, **config keys**, or you are **stabilizing a milestone** (likely to be shared or depended upon):
Additionally load:
- release-evolution

## Session Continuity Scope
- Prefer incremental changes over rewrites.
- Preserve existing CLI flags, output formats, and DB schema unless explicitly asked.
- If behavior must change, route to release-evolution and record the change.

## Conflict Hierarchy
1) User instruction (highest)
2) Build spec / repository constraints
3) Skills rules (this folder)
4) General best practice (lowest)

## Output
- Explicitly state which skills were applied.
- If schema/output/config/flags changed: state version + changelog + migrations impact.
