# Anti-Patterns: What NOT to Do

Avoid these patterns when building CLI tools. They introduce bugs, security issues, or maintenance nightmares.

---

## Shell Injection via subprocess

**WRONG:**
```python
import subprocess
user_input = "file.txt; rm -rf /"
subprocess.run(f"cat {user_input}", shell=True)  # DANGEROUS
```

**RIGHT:**
```python
import subprocess
user_input = "file.txt"
result = subprocess.run(["cat", user_input], text=True, capture_output=True)
```

**Why:** When `shell=True`, shell metacharacters like `;`, `|`, `&&`, `$()` are interpreted. Always use list args.

---

## SQL Injection via String Concatenation

**WRONG:**
```python
import sqlite3
user_input = "'; DROP TABLE items; --"
db.execute(f"SELECT * FROM items WHERE name = '{user_input}'")
```

**RIGHT:**
```python
db.execute("SELECT * FROM items WHERE name = ?", (user_input,))
```

**Why:** Parameterized queries separate query structure from data. User input can never break the SQL syntax.

---

## Writing Without atomic_write

**WRONG:**
```python
config_path = Path("config.json")
with open(config_path, "w") as f:
    json.dump(config, f)
```

If the process crashes mid-write, config.json is corrupted.

**RIGHT:**
```python
from your_tool.utils import atomic_write
atomic_write(config_path, json.dumps(config))
```

**Why:** atomic_write uses temp files + fsync + atomic swap. Crash-safe.

---

## Accepting User Paths Without Validation

**WRONG:**
```python
import shutil
user_path = "../../../etc/passwd"
content = (data_dir / user_path).read_text()  # Path traversal!
```

**RIGHT:**
```python
from your_tool.utils import safe_user_path
safe_path = safe_user_path(data_dir, user_path)
content = safe_path.read_text()  # Raises ValueError if outside data_dir
```

**Why:** safe_user_path resolves the path and checks it stays within base_dir. Prevents "../" escapes.

---

## Duplicate Log Handlers

**WRONG:**
```python
logger = logging.getLogger("myapp")
for i in range(3):
    handler = logging.StreamHandler()
    logger.addHandler(handler)  # BUG: log messages printed 3x
```

**RIGHT:**
```python
logger = logging.getLogger("myapp")
if not logger.handlers:
    handler = logging.StreamHandler()
    logger.addHandler(handler)
```

**Why:** Common in test suites when logger setup runs multiple times. Check `logger.handlers` before adding.

---

## Mixing Implicit and Explicit Transactions

**WRONG:**
```python
conn = sqlite3.connect(":memory:")
conn.execute("INSERT INTO t VALUES (1)")
# Implicit auto-commit, but where? When?
rows = conn.execute("SELECT * FROM t").fetchall()
```

**RIGHT:**
```python
with Database(db_path) as db:
    db.execute("INSERT INTO t VALUES (1)")
    rows = db.fetchall("SELECT * FROM t")
    # Auto-commit on success, rollback on exception
```

**Why:** Explicit with-statement semantics make transaction boundaries clear.

---

## Hardcoding Secrets

**WRONG:**
```python
DB_PASSWORD = "super_secret_123"  # Committed to git, visible to all
```

**RIGHT:**
```python
import os
db_password = os.environ.get("DB_PASSWORD")
if not db_password:
    raise ConfigError("DB_PASSWORD not set")
```

**Why:** Environment variables stay out of version control. Use .env files locally, secrets managers in prod.

---

## Ignoring stdin/stdout Encoding

**WRONG:**
```python
import sys
data = sys.stdin.read()  # Assumes platform encoding, may fail on UTF-8
```

**RIGHT:**
```python
import sys
data = sys.stdin.read()  # Already handled by Click or explicit encoding
click.echo("output")  # Click handles encoding
```

**Why:** Click abstracts encoding pain. If using raw stdin, specify `encoding="utf-8"`.

---

## Unvalidated User Input

**WRONG:**
```python
@click.command()
@click.option("--priority", type=int)  # Allows negative or huge numbers
def command(priority):
    process(priority)
```

**RIGHT:**
```python
def validate_priority(ctx, param, value):
    if value < 1 or value > 3:
        raise click.BadParameter("Priority must be 1-3")
    return value

@click.command()
@click.option("--priority", type=int, callback=validate_priority, default=2)
def command(priority):
    process(priority)
```

**Why:** Validate at the boundary (Click callbacks). Don't trust user input downstream.

---

## Using `==` for Version Constraints

**WRONG:**
```toml
dependencies = [
  "click==8.1.7",  # Blocks all patch updates, even bugfixes
]
```

**RIGHT:**
```toml
dependencies = [
  "click>=8.1.7",  # Allow compatible updates
]
```

**Why:** Use `>=` for flexibility. Use `==` only when you've tested a specific version and need to freeze.

---

## Not Testing

**WRONG:**
```python
# No tests, just hope it works
def my_feature():
    ...
```

**RIGHT:**
```python
def test_my_feature(temp_dir):
    # Test the happy path, edge cases, errors
    ...
```

**Why:** Tests catch bugs early. They document expected behavior. Use pytest.

---

## Summary

| Anti-Pattern | Impact | Fix |
|--------------|--------|-----|
| Shell injection | RCE vulnerability | Use list args, no `shell=True` |
| SQL injection | Data breach | Use parameterized queries |
| Non-atomic writes | Data corruption | Use `atomic_write()` |
| Path traversal | Security bypass | Use `safe_user_path()` |
| Duplicate handlers | Log spam | Check `logger.handlers` |
| Implicit transactions | Subtle bugs | Use explicit context managers |
| Hardcoded secrets | Credential leak | Use env vars / secrets managers |
| Bad encoding | Unicode errors | Use Click, explicit UTF-8 |
| Unvalidated input | Logic errors | Validate at Click boundary |
| Version locking | Stale dependencies | Use `>=` constraints |
| No tests | Regressions | Write pytest smoke tests |
