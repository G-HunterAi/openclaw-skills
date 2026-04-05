# BUILD PROGRESS — postgres-advanced CLI tool
**Created:** 2026-02-14
**Last updated:** 2026-02-14
**Status:** COMPLETE (6 review passes, all fixed)

---

## CURRENT STATE

**Last active file:** All files — S6 review pass complete
**Last active task:** Sixth-pass bug review + fixes
**Completion:** 100% — 168/168 tests passing
**Unsaved work:** none

---

## BUILD PHASES

### Phase 1 — Foundation
- [x] pyproject.toml
- [x] pg_tool/__init__.py, __main__.py
- [x] pg_tool/config.py, db.py
- [x] pg_tool/utils/output.py

### Phase 2 — Core Services
- [x] services/health.py, safety.py, query.py
- [x] services/memory.py, events.py, backup.py

### Phase 3 — Migrations
- [x] migrations/__init__.py (lightweight runner)
- [x] migrations/v001_initial.py
- [x] services/migrate.py

### Phase 4 — CLI
- [x] pg_tool/cli.py (thin, delegates to services)

### Phase 5 — Tests (168/168 pass)
- [x] test_safety.py (29 tests)
- [x] test_cli_smoke.py (10 tests)
- [x] test_config.py (11 tests)
- [x] test_bugs.py (8 regression tests — S2 bugs 1-5)
- [x] test_review_s3.py (24 regression tests — S3 bugs 11-15 + edge cases)
- [x] test_review_s4.py (23 regression tests — S4 bugs)
- [x] test_review_s5.py (37 regression tests — S5 dollar-quote, string stripping, identifiers, WITH+DML)
- [x] test_review_s6.py (16 regression tests — S6 backslash injection, Decimal, config)

### Phase 6 — Packaging
- [x] README.md + SKILL.md

---

## REVIEW PASS 2 (S2) — 10 issues found, 10 fixed

### BUGS FOUND AND FIXED

**Bug 1 (Critical) — Multi-statement false positive on string literals**
- File: safety.py
- Multi-statement check ran BEFORE stripping string literals. Semicolons
  inside strings (e.g., `'error; retrying'`) triggered false blocks.
- Fix: Moved strip_comments + strip_string_literals before multi-statement check.

**Bug 2 (Medium) — CREATE TEMP/TEMPORARY allowed too much**
- File: safety.py
- Regex matched `CREATE TEMP\b` without requiring TABLE. Allowed CREATE TEMP VIEW.
- Fix: Changed to `CREATE\s+(?:TEMP|TEMPORARY)\s+TABLE`.

**Bug 3 (Medium) — Param format mismatch: docs said $1, code uses %s**
- Files: SKILL.md, query.py, README.md
- Fix: Updated all docs and examples to %s format.

**Bug 4 (Low) — ILIKE wildcard injection in mem_search**
- File: memory.py. Searching "100%" matched anything starting with "100".
- Fix: Added _escape_ilike() that escapes \, %, _ before ILIKE.

**Bug 5 (Low) — _detect_kind ignored SQL comments**
- File: query.py. `-- comment\nSELECT 1` returned "unknown" kind.
- Fix: Strip comments before keyword detection.

**Bug 6 (Low) — f-string for SET timeout without int() guard**
- File: db.py. Added explicit int() cast for defense-in-depth.

**Bug 7 (Low) — test_connection caught only OperationalError**
- File: db.py. Changed to catch psycopg.Error (base class).

### IMPROVEMENTS (S2)

**Issue 8** — mem_search had no LIMIT → added --limit CLI option (default 100, max 1000).
**Issue 9** — Unused variable in mem_set → removed assignment, kept validation.
**Issue 10** — README/SKILL.md param format → unified to %s.

---

## REVIEW PASS 3 (S3) — 5 issues found, 5 fixed

### BUGS FOUND AND FIXED

**Bug 11 (Medium) — `params or []` passes empty list instead of None**
- File: query.py line 75
- When params is None, `params or []` sent `[]` to psycopg3, which enters
  parameterized mode. A literal `%` in SQL (e.g., LIKE '50%') would then
  be misinterpreted as a placeholder, causing a crash.
- Fix: Changed to `conn.execute(sql, params)` — passes None directly.
- Test: test_review_s3.py::TestBug11_ParamsNone (3 tests including mock
  verification that None is actually passed to conn.execute)

**Bug 12 (Medium) — event_append drops falsy JSON payloads**
- File: events.py lines 41, 55
- `if payload_json:` skipped empty strings correctly, but
  `json.dumps(payload) if payload else None` treated Python False, 0,
  [], "" as falsy → stored SQL NULL instead of the JSON value.
- Example: `--json "false"` → json.loads("false") → payload=False →
  `if False` → None → stored NULL in database.
- Fix: Changed to `if payload is not None` (identity check, not truthiness).
  Also changed `if payload_json:` to `if payload_json is not None and payload_json != ""`
  for symmetry and clarity.
- Tests: test_review_s3.py::TestBug12_FalsyPayloadValues (7 tests covering
  false, 0, [], "", null, None, and dict)

**Bug 13 (Medium) — get_connection rollback can mask original exception**
- File: db.py lines 43-45
- If an exception occurs inside `with get_connection(config) as conn:`,
  the context manager calls `conn.rollback()`. If rollback itself fails
  (e.g., broken connection), the RuntimeError from rollback replaces the
  original exception. Callers see "connection broken" instead of the
  actual error.
- Fix: Wrapped rollback in try/except, log failure at DEBUG, re-raise original.
- Tests: test_review_s3.py::TestBug13_RollbackSafe (2 tests: rollback
  failure preserves original + normal rollback still works)

**Bug 14 (Medium) — INSERT/UPDATE/DELETE RETURNING silently discards rows**
- File: query.py lines 86-90
- The code only checked cursor.description when `kind == "select"`. For
  INSERT/UPDATE/DELETE with RETURNING clause, cursor.description is non-None
  and rows are available, but they were never fetched. Agents using
  `INSERT INTO t (...) VALUES (...) RETURNING id` would get rowcount but
  not the returned data.
- Fix: Changed condition from `if kind == "select" and cursor.description`
  to `if cursor.description` — returns columns+rows for ANY statement
  that produces output (including RETURNING).
- Tests: test_review_s3.py::TestBug14_ReturningSupport (4 tests including
  mock that verifies columns+rows appear in INSERT RETURNING response)

**Bug 15 (Low) — SKILL.md references "Alembic" 6 times but code doesn't use it**
- File: SKILL.md lines 64, 66, 83, 94, 234, 238
- The actual migration system is a custom lightweight runner using pkgutil
  module discovery. Agents reading the SKILL.md would try to use Alembic
  commands that don't exist.
- Fix: Replaced all 6 Alembic references with accurate descriptions of
  the versioned migration file system.
- Tests: test_review_s3.py::TestBug15_NoAlembicReferences (2 tests:
  code doesn't import alembic + SKILL.md doesn't mention alembic)

### NOTED BUT NOT FIXED (acceptable for MVP)

**Note C — Dollar-quoted strings with custom tags not handled**
- `$fn$DROP TABLE$fn$` would not be stripped by _strip_string_literals
  (only handles `$$...$$`). Extremely rare in CLI usage. Workaround:
  use standard quotes.

**Note D — Column names matching blocked keywords cause false positives**
- `SELECT * FROM grant` blocks because `\bGRANT\b` matches the table name.
  Inherent to regex-based scanning. Workaround: quote the identifier.

**Note E — Read-only operations don't commit (implicit rollback on close)**
- mem_get, mem_search, event_tail don't call conn.commit(). Postgres
  handles this gracefully (auto-rollback on close) but it's slightly
  wasteful for high-frequency reads. Acceptable for CLI tool.

---

## KNOWN ISSUES / DECISIONS

[DECISION] Lightweight migration system instead of Alembic (2 tables, MVP)
[DECISION] psycopg[binary] v3 — no libpq-dev needed
[DECISION] JSON to stdout, logs to stderr
[DECISION] Build backend: setuptools.build_meta
[DECISION] Defense-in-depth for SET timeout: explicit int()
[DECISION] cursor.description check instead of kind==select for RETURNING support
[DECISION] Standard string regex uses '' only, E-strings get backslash escapes (S6)
[DECISION] Decimal → float for JSON serialization (matches psycopg3 NUMERIC output) (S6)

---

## INTEGRITY CHECKS

**Last successful test:** 2026-02-14 (post-S6 review)
**Test command:** `python -m pytest tests/ -v`
**Known failing tests:** none (168/168 pass)
**Files modified in S6:** pg_tool/services/safety.py, pg_tool/utils/output.py, pg_tool/config.py, tests/test_review_s6.py

---

## SESSION LOG

[2026-02-14] S1 | Completed: Full build — all 6 phases, 60/60 tests | Notes: Single session build
[2026-02-14] S2 | Completed: Review — 10 issues found, 10 fixed, 68/68 tests | Notes: 7 bugs confirmed by test-first
[2026-02-14] S3 | Completed: Deep review — 5 issues found, 5 fixed, 92/92 tests | Notes: Falsy payload, params None, rollback masking, RETURNING support, Alembic doc fix
[2026-02-14] S4 | Completed: Fourth-pass review — 5 bugs found and fixed, 23 new tests, 115/115 pass
[2026-02-14] S5 | Completed: Fifth-pass review — 5 bugs found and fixed, 37 new tests, 152/152 pass | Notes: Dollar-quote comment bypass, cross-type string stripping, double-quoted identifiers, config emit_error, WITH+DML detection
[2026-02-14] S6 | Completed: Sixth-pass review — 3 bugs found, 3 fixed, 16 new tests, 168/168 pass | Notes: CRITICAL SQL injection via backslash escaping, Decimal serialization, config emit_error cleanup

---

## REVIEW PASS 4 (S4) — 5 issues found, 5 fixed

| # | Severity | File | Issue | Fix |
|---|----------|------|-------|-----|
| S4-1 | Medium | utils/output.py | `emit()` mutates caller's dict — adds "ok" key in-place | Shallow copy: `{**data, "ok": True}` instead of mutating |
| S4-2 | Low | utils/output.py | datetime serialized as `str()` gives non-ISO format | Custom `_json_default()` using `.isoformat()` |
| S4-3 | Medium | services/safety.py | Tagged dollar-quoting `$tag$...$tag$` not stripped — false positives | Two-step regex: tagged first, then untagged. Regression caught and fixed. |
| S4-4 | Low | pyproject.toml | `rich>=13.0,<14` listed but never imported | Removed from dependencies |
| S4-6 | Low | cli.py | No `--version` flag | Added `@click.version_option(package_name="postgres-advanced")` |

### S4 Test Stats
- 23 new tests in test_review_s4.py
- 115/115 total tests pass (0 regressions)

---

## REVIEW PASS 5 (S5) — 5 issues found, 5 fixed

| # | Severity | File | Issue | Fix |
|---|----------|------|-------|-----|
| S5-1 | Critical | services/safety.py | Dollar-quoted strings with `--` or `/*` injected comments could bypass scanner after stripping | Added DOTALL flag and proper comment-in-dollar-quote handling |
| S5-2 | Critical | services/safety.py | Cross-type string interference: single-quote regex could consume dollar-quote delimiters | Single-pass combined regex with alternation (dollar-quotes first) |
| S5-3 | Medium | services/safety.py | Double-quoted identifiers like `"DROP"` triggered false positive blocks | Added double-quoted identifier stripping to combined regex |
| S5-4 | Low | config.py | Used `print()` with hand-crafted JSON instead of `emit_error()` | Switched to `emit_error()` for consistency |
| S5-5 | Medium | query.py | `WITH ... INSERT/UPDATE/DELETE` detected as SELECT instead of DML | Added regex to detect DML keywords after CTE closing paren |

### S5 Test Stats
- 37 new tests in test_review_s5.py
- 152/152 total tests pass (0 regressions)

---

## REVIEW PASS 6 (S6) — 3 issues found, 3 fixed

| # | Severity | File | Issue | Fix |
|---|----------|------|-------|-----|
| S6-1 | **CRITICAL SECURITY** | services/safety.py | String literal regex used C-style backslash escaping (`\'`). PostgreSQL `standard_conforming_strings=on` (default since 9.1) means backslash is literal — only `''` escapes quotes. Attack: `SELECT 'safe\'; DROP TABLE events; --'` bypasses all safety checks. | Split into E-strings (`E'...'` with `\` escapes) and standard strings (`'...'` with `''` only). E-string pattern matches BEFORE standard pattern. |
| S6-2 | Medium | utils/output.py | `_json_default()` fell through to `str()` for `decimal.Decimal` objects. psycopg3 returns Decimal for NUMERIC columns. JSON output: `{"value": "123.45"}` (string) instead of `{"value": 123.45}` (number). Breaks agent arithmetic. | Added `if isinstance(obj, decimal.Decimal): return float(obj)` before `str()` fallback. |
| S6-3 | Low | config.py | Missing PG_DSN error still used hand-crafted JSON `print()` instead of `emit_error()` (S5-4 fix was incomplete or reverted). | Replaced with `emit_error()` import and call. Removed unused `import sys`. |

### S6 Test Stats
- 16 new tests in test_review_s6.py
  - 9 backslash injection tests (4 attack vectors + 5 safe edge cases)
  - 5 Decimal serialization tests
  - 2 config error format tests
- 168/168 total tests pass (0 regressions)
