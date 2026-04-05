"""Fourth-pass review — tests targeting new suspected bugs.

Each test targets a specific suspected issue. Tests that FAIL
confirm the bug exists and needs fixing.
"""

import datetime
import io
import json
import sys

import pytest

from pg_tool.services.safety import scan, _strip_string_literals


# ── Bug S4-1: emit() mutates input dict ──────────────────────────────

class TestBug_EmitMutatesInput:
    """output.emit() adds "ok": True to the dict if missing.
    This mutates the caller's dict, which is unexpected.
    """

    def test_emit_does_not_mutate_input(self):
        from pg_tool.utils.output import emit
        data = {"result": "test"}
        original_keys = set(data.keys())
        
        # Capture stdout
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()
        try:
            emit(data)
        finally:
            sys.stdout = old_stdout
        
        # The dict should NOT have been mutated
        assert set(data.keys()) == original_keys, \
            f"emit() mutated input dict: added keys {set(data.keys()) - original_keys}"

    def test_emit_includes_ok_in_output_without_mutation(self):
        """Even if input lacks "ok", the OUTPUT should have it, but input stays clean."""
        from pg_tool.utils.output import emit
        data = {"result": "test"}
        
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()
        try:
            emit(data)
            output = sys.stdout.getvalue()
        finally:
            sys.stdout = old_stdout
        
        parsed = json.loads(output)
        assert parsed["ok"] is True, "Output should include ok=True"
        assert "ok" not in data or data["ok"] is True  # input either unchanged or correctly set

    def test_emit_preserves_existing_ok_false(self):
        """If ok=False already set, emit should not override it."""
        from pg_tool.utils.output import emit
        data = {"ok": False, "error": "test"}
        
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()
        try:
            emit(data)
            output = sys.stdout.getvalue()
        finally:
            sys.stdout = old_stdout
        
        parsed = json.loads(output)
        assert parsed["ok"] is False


# ── Bug S4-2: datetime serialization is non-ISO ─────────────────────

class TestBug_DatetimeSerialization:
    """json.dump with default=str gives space-separated datetime format
    (e.g. '2026-02-14 12:00:00') instead of ISO 8601 ('2026-02-14T12:00:00').
    """

    def test_datetime_serialized_as_iso(self):
        from pg_tool.utils.output import emit
        dt = datetime.datetime(2026, 2, 14, 12, 30, 0, tzinfo=datetime.timezone.utc)
        data = {"ok": True, "ts": dt}
        
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()
        try:
            emit(data)
            output = sys.stdout.getvalue()
        finally:
            sys.stdout = old_stdout
        
        parsed = json.loads(output)
        # ISO 8601 format has a 'T' separator
        assert "T" in parsed["ts"], \
            f"Expected ISO 8601 format with 'T', got: {parsed['ts']}"

    def test_date_serialized_as_iso(self):
        from pg_tool.utils.output import emit
        d = datetime.date(2026, 2, 14)
        data = {"ok": True, "date": d}
        
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()
        try:
            emit(data)
            output = sys.stdout.getvalue()
        finally:
            sys.stdout = old_stdout
        
        parsed = json.loads(output)
        assert parsed["date"] == "2026-02-14"


# ── Bug S4-3: Tagged dollar-quoting not stripped ─────────────────────

class TestBug_TaggedDollarQuoting:
    """_strip_string_literals handles $$...$$ but not $tag$...$tag$.
    Keywords inside tagged dollar-quotes cause false positives.
    """

    def test_tagged_dollar_quote_with_drop(self):
        """$body$DROP TABLE events$body$ should not block."""
        r = scan("SELECT $body$DROP TABLE events$body$")
        assert r.safe is True, \
            f"Tagged dollar-quoting false positive: {r.reason}"

    def test_tagged_dollar_quote_with_semicolon(self):
        """Semicolons inside tagged dollar-quotes should not block."""
        r = scan("SELECT $fn$SELECT 1; SELECT 2$fn$")
        assert r.safe is True, \
            f"Tagged dollar-quoting semicolon false positive: {r.reason}"

    def test_simple_dollar_quoting_still_works(self):
        """$$...$$ (untagged) should still work."""
        r = scan("SELECT $$DROP TABLE events$$")
        assert r.safe is True

    def test_strip_tagged_dollar_quotes(self):
        """The strip function should handle $tag$...$tag$."""
        result = _strip_string_literals("$body$DROP TABLE events$body$")
        assert "DROP" not in result, \
            f"Tagged dollar-quote content not stripped: {result}"


# ── Bug S4-4: rich is an unused dependency ───────────────────────────

class TestBug_UnusedRichDependency:
    """rich was listed in pyproject.toml dependencies but never imported.
    Verify it has been removed.
    """

    def test_rich_not_imported_in_any_source(self):
        import pathlib
        src_dir = pathlib.Path(__file__).parent.parent / "pg_tool"
        found = []
        for py_file in src_dir.rglob("*.py"):
            content = py_file.read_text()
            if "import rich" in content or "from rich" in content:
                found.append(py_file.name)
        assert found == [], \
            f"rich is imported in: {found}. If unused, remove from dependencies."

    def test_rich_removed_from_dependencies(self):
        import pathlib
        pyproject = pathlib.Path(__file__).parent.parent / "pyproject.toml"
        content = pyproject.read_text()
        assert "rich" not in content, "rich should be removed from pyproject.toml"


# ── Bug S4-5: config error bypasses emit_error() ────────────────────

class TestBug_ConfigErrorFormat:
    """config.py prints a hand-crafted JSON string instead of using
    emit_error(). The output should be valid JSON and consistent.
    """

    def test_missing_dsn_outputs_valid_json(self, monkeypatch):
        monkeypatch.delenv("PG_DSN", raising=False)
        
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()
        try:
            from pg_tool.config import load_config
            with pytest.raises(SystemExit):
                load_config()
            output = sys.stdout.getvalue()
        finally:
            sys.stdout = old_stdout
        
        # Should be parseable JSON
        parsed = json.loads(output)
        assert parsed["ok"] is False
        assert "PG_DSN" in parsed["error"]


# ── S4-6: Missing --version flag ────────────────────────────────────

class TestMissingVersionFlag:
    """CLI should support --version to report the installed version."""

    def test_version_flag_exists(self):
        from click.testing import CliRunner
        from pg_tool.cli import cli
        result = CliRunner().invoke(cli, ["--version"])
        # Click returns exit code 0 for --version if configured
        assert result.exit_code == 0, \
            f"--version not supported. Exit code: {result.exit_code}, output: {result.output}"
        assert "0.2.0" in result.output or "postgres-advanced" in result.output


# ── S4-7: output.emit_error consistency ──────────────────────────────

class TestEmitErrorConsistency:
    """emit_error should produce consistent JSON with ok=False."""

    def test_emit_error_has_ok_false(self):
        from pg_tool.utils.output import emit_error
        
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()
        try:
            emit_error("test error")
            output = sys.stdout.getvalue()
        finally:
            sys.stdout = old_stdout
        
        parsed = json.loads(output)
        assert parsed["ok"] is False
        assert parsed["error"] == "test error"

    def test_emit_error_with_extras(self):
        from pg_tool.utils.output import emit_error
        
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()
        try:
            emit_error("test", sql_fragment="DROP TABLE x")
            output = sys.stdout.getvalue()
        finally:
            sys.stdout = old_stdout
        
        parsed = json.loads(output)
        assert parsed["ok"] is False
        assert parsed["sql_fragment"] == "DROP TABLE x"


# ── S4-8: _escape_ilike edge cases ──────────────────────────────────

class TestEscapeIlikeEdgeCases:
    """Verify _escape_ilike handles all special characters."""

    def test_percent_escaped(self):
        from pg_tool.services.memory import _escape_ilike
        assert _escape_ilike("100%") == "100\\%"

    def test_underscore_escaped(self):
        from pg_tool.services.memory import _escape_ilike
        assert _escape_ilike("a_b") == "a\\_b"

    def test_backslash_escaped(self):
        from pg_tool.services.memory import _escape_ilike
        assert _escape_ilike("a\\b") == "a\\\\b"

    def test_combined_escaping(self):
        from pg_tool.services.memory import _escape_ilike
        assert _escape_ilike("100%_test\\end") == "100\\%\\_test\\\\end"

    def test_normal_string_unchanged(self):
        from pg_tool.services.memory import _escape_ilike
        assert _escape_ilike("hello world") == "hello world"


# ── S4-9: Safety scanner with unquoted column names ─────────────────

class TestSafetyScannerColumnNames:
    """Columns named after blocked keywords (extremely rare but possible)."""

    def test_column_named_vacuum_in_select(self):
        """SELECT vacuum_count FROM metrics — should pass (word boundary)."""
        r = scan("SELECT vacuum_count FROM metrics")
        assert r.safe is True, f"vacuum_count blocked: {r.reason}"

    def test_column_named_analyze_with_underscore(self):
        """analyze_result as column name should pass."""
        r = scan("SELECT analyze_result FROM reports")
        assert r.safe is True, f"analyze_result blocked: {r.reason}"

    def test_table_named_grants(self):
        """Table named 'grants' should pass — GRANT requires word boundary."""
        r = scan("SELECT * FROM grants WHERE id = 1")
        assert r.safe is True, f"Table 'grants' blocked: {r.reason}"
