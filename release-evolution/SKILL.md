# Release Evolution (Lightweight Versioning + Change Traceability)

## Purpose
Prevent silent breakage by tracing changes to:
- CLI flags and behavior
- output formats (JSON/text)
- config keys
- DB schema

## Agent Contract (OpenClaw)
**Trigger**
- Any change to output format, schema, config keys, or CLI flags
- Any milestone stabilization intended to be reused

**Required Outputs**
- Version bump (major/minor/patch as appropriate)
- CHANGELOG entry (prepend newest)
- Migration added if schema changed
- Short compatibility note if behavior changed

## Internal-Friendly Versioning

### Version bump script (bump_version.py)
```python
#!/usr/bin/env python3
"""
bump_version.py - Semantic version automation

Usage:
  python bump_version.py patch  # 1.2.3 -> 1.2.4
  python bump_version.py minor  # 1.2.3 -> 1.3.0
  python bump_version.py major  # 1.2.3 -> 2.0.0
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

def read_version(version_file: Path) -> str:
    content = version_file.read_text(encoding="utf-8")
    m = re.search(r'__version__\s*=\s*["\']([^"\']+)["\']', content)
    if not m:
        raise ValueError("Could not find __version__")
    return m.group(1)

def parse_version(v: str) -> tuple[int, int, int]:
    m = re.match(r"(\d+)\.(\d+)\.(\d+)$", v)
    if not m:
        raise ValueError(f"Invalid version: {v}")
    return int(m.group(1)), int(m.group(2)), int(m.group(3))

def bump(v: str, kind: str) -> str:
    major, minor, patch = parse_version(v)
    if kind == "major":
        return f"{major+1}.0.0"
    if kind == "minor":
        return f"{major}.{minor+1}.0"
    if kind == "patch":
        return f"{major}.{minor}.{patch+1}"
    raise ValueError("kind must be major|minor|patch")

def write_version(version_file: Path, new_v: str) -> None:
    content = version_file.read_text(encoding="utf-8")
    content = re.sub(
        r'__version__\s*=\s*["\'][^"\']+["\']',
        f'__version__ = "{new_v}"',
        content,
    )
    version_file.write_text(content, encoding="utf-8")

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in {"major", "minor", "patch"}:
        print(__doc__)
        sys.exit(1)

    version_file = Path("src/your_tool/__version__.py")
    cur = read_version(version_file)
    new = bump(cur, sys.argv[1])
    write_version(version_file, new)
    print(f"Version bumped: {cur} -> {new}")
```

## Minimal CHANGELOG

### Changelog generator (git commits, conventional commit grouping)
```python
#!/usr/bin/env python3
"""
generate_changelog.py - prepend CHANGELOG.md entry from git commits

Conventional commit hints:
- feat: feature
- fix: bugfix
- docs: docs
- refactor: refactor
- BREAKING CHANGE: breaking
"""
from __future__ import annotations

import subprocess
from datetime import date
from pathlib import Path

def run_git(args: list[str]) -> str:
    r = subprocess.run(["git", *args], text=True, capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or "git command failed")
    return r.stdout.strip()

def latest_tag() -> str | None:
    try:
        t = run_git(["describe", "--tags", "--abbrev=0"])
        return t if t else None
    except Exception:
        return None

def commits_since(tag: str | None) -> list[str]:
    rev = f"{tag}..HEAD" if tag else "HEAD"
    out = run_git(["log", rev, "--pretty=format:%s"])
    return [c for c in out.split("\n") if c.strip()]

def group(commits: list[str]) -> dict[str, list[str]]:
    g = {"Features": [], "Bug Fixes": [], "Documentation": [], "Refactoring": [], "Breaking Changes": []}
    for c in commits:
        if "BREAKING CHANGE" in c:
            g["Breaking Changes"].append(c)
        elif c.startswith("feat:"):
            g["Features"].append(c[5:].strip())
        elif c.startswith("fix:"):
            g["Bug Fixes"].append(c[4:].strip())
        elif c.startswith("docs:"):
            g["Documentation"].append(c[5:].strip())
        elif c.startswith("refactor:"):
            g["Refactoring"].append(c[9:].strip())
    return {k: v for k, v in g.items() if v}

def entry(version: str, commits: list[str]) -> str:
    today = date.today().isoformat()
    grouped = group(commits)
    lines = [f"## [{version}] - {today}", ""]
    for k, items in grouped.items():
        lines.append(f"### {k}")
        lines.extend([f"- {i}" for i in items])
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"

if __name__ == "__main__":
    from your_tool.__version__ import __version__

    tag = latest_tag()
    cs = commits_since(tag)
    new_entry = entry(__version__, cs)

    p = Path("CHANGELOG.md")
    old = p.read_text(encoding="utf-8") if p.exists() else ""
    p.write_text(new_entry + "\n" + old, encoding="utf-8")
    print(f"CHANGELOG updated for {__version__}")
```

## Schema Evolution Notes

### Simple migration manager (schema_migrations table)
```python
from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Callable, List, Tuple

Migration = Tuple[int, Callable[[sqlite3.Connection], None]]

class MigrationManager:
    def __init__(self, db_path: Path):
        self.db_path = Path(db_path)
        self.conn = sqlite3.connect(self.db_path)
        self._ensure_table()

    def _ensure_table(self) -> None:
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS schema_migrations (
                version INTEGER PRIMARY KEY,
                applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """
        )
        self.conn.commit()

    def current_version(self) -> int:
        row = self.conn.execute("SELECT MAX(version) FROM schema_migrations").fetchone()
        return int(row[0]) if row and row[0] is not None else 0

    def apply(self, version: int, fn: Callable[[sqlite3.Connection], None]) -> None:
        if version <= self.current_version():
            return
        try:
            fn(self.conn)
            self.conn.execute("INSERT INTO schema_migrations (version) VALUES (?)", (version,))
            self.conn.commit()
        except Exception:
            self.conn.rollback()
            raise

    def migrate(self, migrations: List[Migration]) -> None:
        for v, fn in sorted(migrations, key=lambda x: x[0]):
            self.apply(v, fn)

# Example migrations
def migration_001(conn: sqlite3.Connection) -> None:
    conn.execute("ALTER TABLE items ADD COLUMN status TEXT DEFAULT 'active'")

def migration_002(conn: sqlite3.Connection) -> None:
    conn.execute("CREATE INDEX IF NOT EXISTS idx_items_created_at ON items(created_at)")

MIGRATIONS: List[Migration] = [
    (1, migration_001),
    (2, migration_002),
]

if __name__ == "__main__":
    mgr = MigrationManager(Path("data.db"))
    mgr.migrate(MIGRATIONS)
```

## Output Format Stability
- Treat output keys/JSON shape as a contract once any consumer depends on it.
- Breaking output changes require major bump + changelog note.

## Milestone Checkpoint (Internal)
- Tag repo or record milestone state.
- Ensure version + changelog reflect what shipped.

## Checklist
- Version bumped appropriately
- CHANGELOG updated (new entry prepended)
- Migrations added and applied if schema changed
- Compatibility note included if behavior changed
