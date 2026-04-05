# Golden Scaffold: Copy-Paste Templates

Use these files verbatim to bootstrap a new Python CLI tool. Replace `your_tool` with your actual package name and `your-tool` with the CLI command name (use kebab-case).

---

## pyproject.toml

```toml
[build-system]
requires = ["setuptools>=68", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "your-tool"
version = "0.1.0"
description = "Production-ready CLI scaffold"
requires-python = ">=3.10"
dependencies = [
  "click>=8.1.7",
  "rich>=13.7.0",
  "pyyaml>=6.0.1",
  "python-dotenv>=1.0.0",
]

[project.optional-dependencies]
embeddings = [
  "sentence-transformers>=2.2.2",
  "numpy>=1.24.0",
]
test = [
  "pytest>=7.4.0",
  "pytest-cov>=4.1.0",
]

[project.scripts]
your-tool = "your_tool.cli:main"

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-q"
```

---

## src/your_tool/__init__.py

```python
__all__ = []
```

---

## src/your_tool/__version__.py

```python
__version__ = "0.1.0"
```

---

## src/your_tool/logging_.py

```python
from __future__ import annotations

import logging
import sys

def setup_logging(debug: bool = False, log_level: str | None = None) -> logging.Logger:
    """
    Avoid duplicate handlers (common in tests/imports).
    """
    level = logging.DEBUG if debug else getattr(logging, (log_level or "INFO").upper(), logging.INFO)

    logger = logging.getLogger("your_tool")
    logger.setLevel(level)
    logger.propagate = False

    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(logging.Formatter("[%(levelname)s] %(message)s"))
        logger.addHandler(handler)

    return logger
```

---

## src/your_tool/errors.py

```python
from __future__ import annotations

import traceback

class ToolError(Exception):
    """Expected, user-actionable error."""
    pass

class ConfigError(ToolError):
    pass

class DataError(ToolError):
    pass

def handle_error(error: Exception, logger, debug: bool = False) -> int:
    """
    Stable exit codes:
    - 1 expected tool error
    - 2 unexpected bug
    - 130 ctrl-c
    """
    if isinstance(error, KeyboardInterrupt):
        logger.info("Interrupted by user")
        return 130

    if isinstance(error, ToolError):
        logger.error(str(error))
        if debug:
            traceback.print_exc()
        return 1

    logger.error(f"Unexpected error: {error}")
    traceback.print_exc()
    return 2
```

---

## src/your_tool/utils.py

```python
from __future__ import annotations

import os
import tempfile
from pathlib import Path

def atomic_write(path: Path, content: str) -> None:
    """
    Atomic write:
    - temp file in same directory (same filesystem)
    - flush + fsync reduces loss on crash
    - os.replace atomic swap
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    tmp_path = Path(tmp)

    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, path)
    except Exception:
        try:
            tmp_path.unlink(missing_ok=True)
        except Exception:
            pass
        raise

def safe_user_path(base_dir: Path, user_path: str) -> Path:
    """
    Path traversal prevention:
    - resolve under base_dir
    - reject escaping paths
    """
    base_dir = base_dir.resolve()
    candidate = (base_dir / user_path).resolve()
    if base_dir not in candidate.parents and candidate != base_dir:
        raise ValueError("Invalid path: attempted path traversal")
    return candidate
```

---

## src/your_tool/config.py

```python
from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional

@dataclass(frozen=True)
class Config:
    data_dir: Path
    log_level: str = "INFO"

def _xdg_config_home() -> Path:
    return Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))

def load_config(explicit_path: Optional[Path] = None) -> Config:
    """
    Fallback chain:
      1) explicit path
      2) ./config.json
      3) $XDG_CONFIG_HOME/your_tool/config.json
      4) defaults
    Env overrides:
      - YOUR_TOOL_DATA_DIR
      - YOUR_TOOL_LOG_LEVEL
    """
    defaults: Dict[str, Any] = {
        "data_dir": str(Path.home() / ".your_tool"),
        "log_level": "INFO",
    }

    search_paths = [
        explicit_path,
        Path.cwd() / "config.json",
        _xdg_config_home() / "your_tool" / "config.json",
    ]

    config_data: Dict[str, Any] = dict(defaults)

    for p in search_paths:
        if p and p.exists():
            with p.open("r", encoding="utf-8") as f:
                config_data.update(json.load(f))
            break

    if os.environ.get("YOUR_TOOL_DATA_DIR"):
        config_data["data_dir"] = os.environ["YOUR_TOOL_DATA_DIR"]
    if os.environ.get("YOUR_TOOL_LOG_LEVEL"):
        config_data["log_level"] = os.environ["YOUR_TOOL_LOG_LEVEL"]

    return Config(
        data_dir=Path(str(config_data["data_dir"])).expanduser(),
        log_level=str(config_data["log_level"]).upper(),
    )
```

---

## src/your_tool/db.py

```python
from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

class Database:
    """
    Explicit transaction semantics:
    - commit on success
    - rollback on exception
    """
    def __init__(self, db_path: Path):
        self.db_path = Path(db_path)
        self.conn: Optional[sqlite3.Connection] = None

    def connect(self) -> None:
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row

        # Pragmas: reduce locking pain, enforce integrity
        self.conn.execute("PRAGMA journal_mode=WAL;")
        self.conn.execute("PRAGMA foreign_keys=ON;")
        self.conn.execute("PRAGMA busy_timeout=5000;")

    def close(self) -> None:
        if self.conn is not None:
            self.conn.close()
            self.conn = None

    def __enter__(self) -> "Database":
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        assert self.conn is not None
        try:
            if exc_type is None:
                self.conn.commit()
            else:
                self.conn.rollback()
        finally:
            self.close()

    def execute(self, query: str, params: Tuple[Any, ...] = ()) -> sqlite3.Cursor:
        assert self.conn is not None
        return self.conn.execute(query, params)

    def fetchone(self, query: str, params: Tuple[Any, ...] = ()) -> Optional[Dict[str, Any]]:
        row = self.execute(query, params).fetchone()
        return dict(row) if row else None

    def fetchall(self, query: str, params: Tuple[Any, ...] = ()) -> List[Dict[str, Any]]:
        return [dict(r) for r in self.execute(query, params).fetchall()]

    def create_schema(self) -> None:
        self.execute(
            """
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """
        )
```

---

## src/your_tool/cli.py

```python
from __future__ import annotations

import sys
import click

from your_tool.__version__ import __version__
from your_tool.config import load_config
from your_tool.db import Database
from your_tool.errors import handle_error
from your_tool.logging_ import setup_logging

@click.group(context_settings={"help_option_names": ["-h", "--help"]})
@click.option("--debug", is_flag=True, help="Enable debug logging")
@click.version_option(__version__, prog_name="your-tool")
@click.pass_context
def cli(ctx: click.Context, debug: bool) -> None:
    """your-tool: production CLI scaffold."""
    ctx.ensure_object(dict)
    config = load_config()
    logger = setup_logging(debug=debug, log_level=config.log_level)

    ctx.obj["debug"] = debug
    ctx.obj["config"] = config
    ctx.obj["logger"] = logger

@cli.command()
@click.pass_context
def init(ctx: click.Context) -> None:
    """Initialize data directory and DB schema."""
    config = ctx.obj["config"]
    logger = ctx.obj["logger"]

    config.data_dir.mkdir(parents=True, exist_ok=True)
    db_path = config.data_dir / "data.db"

    with Database(db_path) as db:
        db.create_schema()

    logger.info(f"Initialized data dir: {config.data_dir}")
    click.echo("Initialized")

@cli.command()
@click.pass_context
def health(ctx: click.Context) -> None:
    """Core health check."""
    config = ctx.obj["config"]
    logger = ctx.obj["logger"]

    config.data_dir.mkdir(parents=True, exist_ok=True)
    probe = config.data_dir / ".write_probe"
    probe.write_text("ok", encoding="utf-8")
    probe.unlink()

    db_path = config.data_dir / "data.db"
    with Database(db_path) as db:
        db.execute("SELECT 1")

    logger.info("Health check OK")
    click.echo("✓ All systems operational")

@cli.command()
@click.argument("name")
@click.pass_context
def add(ctx: click.Context, name: str) -> None:
    """Add an item."""
    config = ctx.obj["config"]
    logger = ctx.obj["logger"]
    db_path = config.data_dir / "data.db"

    with Database(db_path) as db:
        db.execute("INSERT INTO items (name) VALUES (?)", (name,))

    logger.info(f"Added item: {name}")
    click.echo("OK")

@cli.command()
@click.pass_context
def list(ctx: click.Context) -> None:
    """List items."""
    config = ctx.obj["config"]
    db_path = config.data_dir / "data.db"

    with Database(db_path) as db:
        rows = db.fetchall("SELECT id, name, created_at FROM items ORDER BY id DESC")

    for r in rows:
        click.echo(f"{r['id']}: {r['name']} ({r['created_at']})")

def main() -> None:
    try:
        cli(obj={})
    except Exception as e:
        debug = "--debug" in sys.argv
        logger = setup_logging(debug=debug)
        sys.exit(handle_error(e, logger=logger, debug=debug))
```

---

## tests/test_smoke.py

```python
from __future__ import annotations

import shutil
import tempfile
from pathlib import Path
import pytest

from your_tool.db import Database
from your_tool.utils import atomic_write

@pytest.fixture
def temp_dir():
    tmp = Path(tempfile.mkdtemp())
    yield tmp
    shutil.rmtree(tmp)

def test_db_roundtrip(temp_dir: Path):
    db_path = temp_dir / "t.db"
    with Database(db_path) as db:
        db.create_schema()
        db.execute("INSERT INTO items (name) VALUES (?)", ("x",))
        rows = db.fetchall("SELECT name FROM items")
    assert rows[0]["name"] == "x"

def test_atomic_write(temp_dir: Path):
    p = temp_dir / "x.txt"
    atomic_write(p, "content")
    assert p.read_text(encoding="utf-8") == "content"
```

---

## CHANGELOG.md

```markdown
## [0.1.0] - 2026-02-12

### Features
- Initial CLI scaffold (init/health/add/list)
- SQLite wrapper with explicit commit/rollback semantics
- Atomic file write utility
- Basic pytest smoke tests
```
