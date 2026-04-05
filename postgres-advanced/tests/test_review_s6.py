"""S6 bug review — targeted tests for identified issues.

S6-1 (CRITICAL SECURITY): SQL injection via backslash-escaped quotes
  - safety.py regex uses C-style backslash escaping for single-quoted strings
  - PostgreSQL standard_conforming_strings=on (default since 9.1) means
    backslash is a literal character, NOT an escape
  - Attack: SELECT 'safe\'; DROP TABLE events; --'
    Scanner thinks \' is escaped quote (matches full string as safe)
    Postgres sees string close at first ', then executes DROP TABLE

S6-2 (Medium): Decimal serialization produces strings instead of numbers
  - output._json_default falls through to str() for Decimal objects
  - JSON output: {"value": "123.45"} instead of {"value": 123.45}

S6-3 (Low): Config error uses hand-crafted JSON instead of emit_error()
"""

from __future__ import annotations

import decimal
import json
import os
import sys
from io import StringIO
from unittest.mock import patch

import pytest


# ── S6-1  CRITICAL: SQL injection via backslash-escape bypass ────────────

class TestBackslashEscapeInjection:
    """Verify safety scanner handles PostgreSQL standard string escaping.

    PostgreSQL default: standard_conforming_strings = on
    This means backslash is a LITERAL character in standard strings.
    Only '' (doubled quote) escapes a single quote.
    E-strings (E'...') DO support backslash escapes.
    """

    def test_backslash_does_not_escape_quote(self):
        """Backslash before quote should NOT be treated as escape.

        The string 'safe\\' is a valid string ending at the second quote.
        The ; DROP TABLE after it is bare SQL and must be blocked.
        """
        from pg_tool.services.safety import scan

        # In standard Postgres: 'safe\' is a complete string (backslash is literal)
        # Then: ; DROP TABLE events; --' is executed as SQL
        result = scan("SELECT 'safe\\'; DROP TABLE events; --'")
        assert not result.safe, (
            "Backslash-quote injection must be blocked — "
            "standard_conforming_strings=on means \\' does NOT escape"
        )

    def test_backslash_semicolon_injection(self):
        """Another backslash injection vector with semicolon."""
        from pg_tool.services.safety import scan

        result = scan("SELECT 'x\\'; TRUNCATE foo; --'")
        assert not result.safe, "Backslash injection with TRUNCATE must be blocked"

    def test_doubled_quote_still_works(self):
        """Standard escape mechanism: '' (doubled quote) should still work."""
        from pg_tool.services.safety import scan

        # This is safe: 'it''s safe' is a single string containing "it's safe"
        result = scan("SELECT 'it''s safe'")
        assert result.safe, "Doubled-quote escaping is standard and must be allowed"

    def test_e_string_backslash_escape_is_valid(self):
        """E-prefix strings DO support backslash escapes — these are safe."""
        from pg_tool.services.safety import scan

        # E'hello \'world\'' is a valid E-string with escaped quotes
        result = scan(r"SELECT E'hello \'world\''")
        assert result.safe, "E-strings support backslash escapes — should be safe"

    def test_e_string_with_newlines(self):
        """E-strings with \\n escape sequences should be safe."""
        from pg_tool.services.safety import scan

        result = scan(r"SELECT E'line1\nline2'")
        assert result.safe, "E-string with newline escape should be safe"

    def test_standard_string_with_literal_backslash(self):
        """Standard strings CAN contain backslash — it's just literal."""
        from pg_tool.services.safety import scan

        # 'C:\path\to\file' is a valid string with literal backslashes
        # The string ends at the quote after 'file'
        result = scan("SELECT 'C:\\path\\to\\file'")
        assert result.safe, "Literal backslashes in standard strings are fine"

    def test_backslash_at_end_of_string(self):
        """A backslash at the end of a standard string is literal."""
        from pg_tool.services.safety import scan

        # 'ends_with_backslash\' — the backslash is literal, quote closes string
        # Then nothing follows — safe
        result = scan("SELECT 'ends_with_backslash\\'")
        assert result.safe, "String ending with literal backslash followed by quote is fine"

    def test_multi_statement_via_backslash_injection(self):
        """Multi-statement detection must work even with backslash tricks."""
        from pg_tool.services.safety import scan

        result = scan("SELECT 'a\\'; SELECT 'b'")
        assert not result.safe, "Multi-statement via backslash injection must be blocked"

    def test_alter_via_backslash_injection(self):
        """ALTER TABLE injection through backslash escape bypass."""
        from pg_tool.services.safety import scan

        result = scan("SELECT 'x\\'; ALTER TABLE foo ADD COLUMN pwned TEXT; --'")
        assert not result.safe, "ALTER injection via backslash must be blocked"


# ── S6-2  Decimal serialization ──────────────────────────────────────────

class TestDecimalSerialization:
    """Verify Decimal values serialize as JSON numbers, not strings."""

    def test_decimal_serializes_as_number(self):
        """Decimal should become a JSON number, not a quoted string."""
        from pg_tool.utils.output import emit

        buf = StringIO()
        with patch("sys.stdout", buf):
            emit({"value": decimal.Decimal("123.45")})

        parsed = json.loads(buf.getvalue())
        assert isinstance(parsed["value"], (int, float)), (
            f"Decimal should serialize as number, got {type(parsed['value']).__name__}: "
            f"{parsed['value']!r}"
        )
        assert parsed["value"] == 123.45

    def test_decimal_integer_value(self):
        """Decimal('100') should serialize as number 100, not string '100'."""
        from pg_tool.utils.output import emit

        buf = StringIO()
        with patch("sys.stdout", buf):
            emit({"count": decimal.Decimal("100")})

        parsed = json.loads(buf.getvalue())
        assert isinstance(parsed["count"], (int, float))
        assert parsed["count"] == 100

    def test_decimal_small_value(self):
        """Small decimals should serialize correctly as numbers."""
        from pg_tool.utils.output import emit

        buf = StringIO()
        with patch("sys.stdout", buf):
            emit({"rate": decimal.Decimal("0.001")})

        parsed = json.loads(buf.getvalue())
        assert isinstance(parsed["rate"], (int, float))
        assert abs(parsed["rate"] - 0.001) < 1e-10

    def test_decimal_negative(self):
        """Negative decimals should serialize as negative numbers."""
        from pg_tool.utils.output import emit

        buf = StringIO()
        with patch("sys.stdout", buf):
            emit({"delta": decimal.Decimal("-42.5")})

        parsed = json.loads(buf.getvalue())
        assert isinstance(parsed["delta"], (int, float))
        assert parsed["delta"] == -42.5

    def test_decimal_in_nested_structure(self):
        """Decimals inside nested dicts/lists should also be numbers."""
        from pg_tool.utils.output import emit

        buf = StringIO()
        with patch("sys.stdout", buf):
            emit({"rows": [{"price": decimal.Decimal("9.99")}]})

        parsed = json.loads(buf.getvalue())
        assert isinstance(parsed["rows"][0]["price"], (int, float))


# ── S6-3  Config error format ────────────────────────────────────────────

class TestConfigErrorFormat:
    """Verify config errors use proper JSON structure via emit_error."""

    def test_missing_dsn_error_is_valid_json(self):
        """Missing PG_DSN should emit well-formed JSON error."""
        from pg_tool.config import load_config

        env = {k: v for k, v in os.environ.items() if k != "PG_DSN"}
        buf = StringIO()

        with patch.dict(os.environ, env, clear=True), \
             patch("sys.stdout", buf), \
             pytest.raises(SystemExit):
            load_config()

        output = buf.getvalue().strip()
        parsed = json.loads(output)
        assert parsed.get("ok") is False, "Error must have ok=false"
        assert "error" in parsed, "Error must have 'error' key"

    def test_missing_dsn_error_has_proper_structure(self):
        """Error JSON should match emit_error() structure (ok + error keys only)."""
        from pg_tool.config import load_config

        env = {k: v for k, v in os.environ.items() if k != "PG_DSN"}
        buf = StringIO()

        with patch.dict(os.environ, env, clear=True), \
             patch("sys.stdout", buf), \
             pytest.raises(SystemExit):
            load_config()

        output = buf.getvalue().strip()
        parsed = json.loads(output)
        # emit_error produces {"ok": false, "error": "..."} — boolean false, not string
        assert parsed["ok"] is False, "ok must be boolean False, not string 'false'"
        assert isinstance(parsed["error"], str), "error value must be a string"
