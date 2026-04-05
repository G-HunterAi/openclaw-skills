# Quality Baseline (Tests + Observability + Security + Performance)

## Purpose
Ensure every CLI tool change is shippable:
- observable
- testable
- safe against common pitfalls
- reasonably performant

## Agent Contract (OpenClaw)
**Always produce**
- ≥1 test per meaningful change
- Health check that fails loudly on critical issues
- Logging with context (no secrets)
- Minimal security guardrails (paths/URLs/SQL)
- Timing hooks for long operations

## Non-Negotiables
- `pytest` must run locally
- Health check must fail when critical systems fail
- Parameterized SQL only
- Validate/normalize user-provided paths before file ops
- No secrets in logs

## Observability

### Health check implementation (config + data dir + DB)
```python
from __future__ import annotations

import click
from pathlib import Path

from your_tool.config import load_config
from your_tool.db import Database

@click.command()
def health() -> None:
    checks = []
    config = None
    data_dir = None

    try:
        config = load_config()
        checks.append(("✓", "Config loaded", str(config.data_dir)))
    except Exception as e:
        checks.append(("✗", "Config load failed", str(e)))

    try:
        if config is None:
            raise RuntimeError("Config unavailable (cannot test data dir).")
        data_dir = Path(config.data_dir)
        data_dir.mkdir(parents=True, exist_ok=True)
        probe = data_dir / ".write_probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        checks.append(("✓", "Data dir writable", str(data_dir)))
    except Exception as e:
        checks.append(("✗", "Data dir not writable", str(e)))

    try:
        if data_dir is None:
            raise RuntimeError("Data dir unavailable (cannot test DB).")
        db_path = data_dir / "data.db"
        with Database(db_path) as db:
            db.execute("SELECT 1")
        checks.append(("✓", "Database connection", str(db_path)))
    except Exception as e:
        checks.append(("✗", "Database connection failed", str(e)))

    ok = True
    for status, label, detail in checks:
        if status == "✗":
            ok = False
        click.echo(f"{status} {label}")
        if detail:
            click.echo(f"  {detail}")

    if not ok:
        raise click.Abort()
```

### Progress bar pattern (rich.progress)
```python
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn

def process_items_with_progress(items, process_item):
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
    ) as progress:
        task = progress.add_task("Processing...", total=len(items))
        for item in items:
            process_item(item)
            progress.update(task, advance=1)
```

### Logging best practices (levels + context)
```python
# DEBUG: diagnostics (paths, timings). Avoid secrets.
logger.debug("Loading config", extra={"path": str(config_path)})
logger.debug("SQL", extra={"query": query, "params": params})

# INFO: milestones, totals.
logger.info("Initialized")
logger.info("Processed items", extra={"count": count, "elapsed_s": elapsed})

# WARNING: recoverable anomalies.
logger.warning("Missing config; using defaults")
logger.warning("Rate limited; backing off", extra={"sleep_s": 60})

# ERROR: failed operation with context.
logger.error("Failed to parse file", extra={"path": str(path), "error": str(e)})

# CRITICAL: unrecoverable; tool exits.
logger.critical("Database corruption suspected; aborting")
```

## Testing (pytest)

### Test template with fixtures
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

@pytest.fixture
def sample_db(temp_dir: Path):
    db_path = temp_dir / "test.db"
    with Database(db_path) as db:
        db.create_schema()
        db.execute("INSERT INTO items (name) VALUES (?)", ("test",))
    return db_path

def test_database_read(sample_db: Path):
    with Database(sample_db) as db:
        items = db.fetchall("SELECT * FROM items")
    assert len(items) == 1
    assert items[0]["name"] == "test"

def test_atomic_write(temp_dir: Path):
    p = temp_dir / "x.txt"
    atomic_write(p, "content")
    assert p.read_text(encoding="utf-8") == "content"
```

### Mocking external calls (requests + subprocess)
```python
from __future__ import annotations

import subprocess

def test_subprocess_mock(monkeypatch):
    def fake_run(*args, **kwargs):
        class R:
            returncode = 0
            stdout = "ok"
            stderr = ""
        return R()

    monkeypatch.setattr(subprocess, "run", fake_run)
    r = subprocess.run(["git", "status"], capture_output=True, text=True)
    assert r.stdout == "ok"


def test_requests_mock(monkeypatch):
    # Only if your tool uses requests. Avoid network in tests.
    import pytest
    requests = pytest.importorskip("requests")
    import types

    fake_response = types.SimpleNamespace(status_code=200, text="hello")

    def fake_get(url, timeout=10):
        return fake_response

    monkeypatch.setattr(requests, "get", fake_get)
    assert requests.get("https://example.com").text == "hello"
```

### Running tests
```text
pytest -q
pytest -q --cov=your_tool --cov-report=term-missing
```

## Security

### URL validation (SSRF prevention)
```python
from __future__ import annotations

import ipaddress
import socket
from urllib.parse import urlparse

PRIVATE_NETS = [
    ipaddress.ip_network("127.0.0.0/8"),
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
    ipaddress.ip_network("169.254.0.0/16"),
    ipaddress.ip_network("::1/128"),
    ipaddress.ip_network("fc00::/7"),
    ipaddress.ip_network("fe80::/10"),
]

def validate_public_http_url(url: str) -> str:
    p = urlparse(url)
    if p.scheme not in ("http", "https"):
        raise ValueError("Only http/https URLs are allowed")
    if not p.hostname:
        raise ValueError("URL must include a hostname")

    infos = socket.getaddrinfo(p.hostname, None)
    for *_rest, sockaddr in infos:
        ip_str = sockaddr[0]
        ip = ipaddress.ip_address(ip_str)
        if any(ip in net for net in PRIVATE_NETS):
            raise ValueError("Blocked URL target (private/loopback/link-local)")

    return url
```

### SQL injection prevention (parameterized queries)
```python
# BAD:
# db.execute(f"SELECT * FROM items WHERE name = '{name}'")

# GOOD:
db.execute("SELECT * FROM items WHERE name = ?", (name,))
```

### Path traversal prevention (safe_user_path usage)
```python
from pathlib import Path
from your_tool.utils import safe_user_path

base = Path("/safe/base")
safe_user_path(base, "outputs/report.txt")  # OK
safe_user_path(base, "../etc/passwd")       # raises ValueError
```

## Performance

### Timing pattern (context manager)
```python
from __future__ import annotations

import time
from contextlib import contextmanager

@contextmanager
def timer(description: str, logger=None):
    start = time.time()
    try:
        yield
    finally:
        elapsed = time.time() - start
        msg = f"{description}: {elapsed:.2f}s"
        if logger:
            logger.info(msg)
        else:
            print(msg)
```

## Quality Gate Checklist
- `pytest -q` passes
- `tool --help`, `tool --version`, `tool health` work
- Logging has context and avoids secrets
- SQL parameterized
- Important writes atomic
- Long operations have timing/progress
