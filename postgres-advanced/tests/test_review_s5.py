"""Fifth-pass review — tests for S5 bugs and improvements.

Each test targets a specific issue discovered during S5 analysis.
Security-critical tests are grouped first.
"""

import io
import json
import re
import sys

import pytest

from pg_tool.services.safety import scan, _strip_string_literals, _strip_comments


# ── S5-1 (Security): Dollar-quoted comment injection bypass ─────────

class TestS5_1_DollarQuoteCommentBypass:
    """The -- inside $$...$$ is treated as a line comment, consuming
    everything after it. This allows dangerous SQL to pass the scanner.

    Root cause: _strip_comments runs BEFORE _strip_string_literals.
    The -- inside the dollar-quoted string is treated as a real comment.
    """

    def test_dollar_quote_with_comment_chars_and_drop(self):
        """$$--$$; DROP TABLE events — the core exploit."""
        r = scan("SELECT $$--$$; DROP TABLE events")
        assert r.safe is False, \
            "SECURITY: $$--$$; DROP TABLE bypasses scanner"

    def test_dollar_quote_with_comment_chars_and_semicolon(self):
        """$$--$$ followed by multi-statement should be caught."""
        r = scan("SELECT $$--$$; SELECT pg_sleep(999)")
        assert r.safe is False, \
            "SECURITY: $$--$$ hides multi-statement"

    def test_tagged_dollar_with_comment_and_drop(self):
        """$x$--$x$; DROP TABLE events — tagged variant."""
        r = scan("SELECT $x$--$x$; DROP TABLE events")
        assert r.safe is False, \
            "SECURITY: tagged dollar-quote comment bypass"

    def test_dollar_quote_with_block_comment_open(self):
        """$$/*$$ should not break block comment detection."""
        r = scan("SELECT $$/*$$; DROP TABLE events")
        assert r.safe is False, \
            "SECURITY: $$/*$$ hides dangerous SQL"

    def test_safe_dollar_quote_with_dashes_still_allowed(self):
        """$$--$$ alone (no dangerous payload) should be safe."""
        r = scan("SELECT $$--$$")
        assert r.safe is True, \
            f"False positive on safe dollar-quote: {r.reason}"

    def test_safe_dollar_quote_with_dashes_in_where(self):
        """Using $$--$$ in a WHERE clause is safe."""
        r = scan("SELECT * FROM t WHERE comment = $$-- this is a comment$$")
        assert r.safe is True, \
            f"False positive on dollar-quote in WHERE: {r.reason}"


# ── S5-2: Single-pass string stripping (fixes cross-type interference) ──

class TestS5_2_StringStrippingCrossType:
    """Single-quote regex must not consume dollar-quote delimiters,
    and vice versa. A single-pass combined regex prevents this.
    """

    def test_single_quote_inside_dollar_quote(self):
        """$$ ' $$ || 'DROP' — DROP is inside a regular string, safe."""
        r = scan("SELECT $$ ' $$ || 'DROP'")
        assert r.safe is True, \
            f"False positive: DROP is inside string literal: {r.reason}"

    def test_dollar_sign_inside_single_quote(self):
        """'$$DROP$$' — $$ inside single-quoted string is literal text."""
        r = scan("SELECT 'test$$DROP$$' FROM t")
        assert r.safe is True, \
            f"False positive: $$ inside single-quote: {r.reason}"

    def test_strip_preserves_dollar_delimiters_with_inner_quotes(self):
        """The strip function should handle $$ containing ' correctly."""
        result = _strip_string_literals("$$ ' $$ || 'DROP'")
        assert "DROP" not in result, \
            f"DROP not stripped — cross-type interference: {result}"

    def test_strip_handles_single_quote_with_inner_dollars(self):
        """The strip function should handle '..$$...' correctly."""
        result = _strip_string_literals("'contains $$not$$ a dollar quote'")
        assert "$$" not in result or "not" not in result, \
            f"Content inside single-quote not fully stripped: {result}"


# ── S5-3: Double-quoted identifiers cause false positives ───────────

class TestS5_3_DoubleQuotedIdentifiers:
    """Postgres double-quoted identifiers like "DROP" are names, not
    keywords. The scanner should strip them to avoid false positives.
    """

    def test_double_quoted_drop_column_name(self):
        """SELECT "DROP" FROM t — 'DROP' is a column name, not DDL."""
        r = scan('SELECT "DROP" FROM t')
        assert r.safe is True, \
            f"False positive: double-quoted identifier 'DROP' blocked: {r.reason}"

    def test_double_quoted_grant_column_name(self):
        """SELECT "GRANT" FROM permissions — identifier, not DDL."""
        r = scan('SELECT "GRANT" FROM permissions')
        assert r.safe is True, \
            f"False positive: double-quoted identifier 'GRANT' blocked: {r.reason}"

    def test_real_drop_not_in_quotes_still_blocked(self):
        """DROP TABLE events — not quoted, should still be blocked."""
        r = scan("DROP TABLE events")
        assert r.safe is False

    def test_double_quoted_table_name_with_keyword(self):
        """SELECT * FROM "VACUUM" — table named VACUUM, should be safe."""
        r = scan('SELECT * FROM "VACUUM"')
        assert r.safe is True, \
            f"False positive: table named 'VACUUM' blocked: {r.reason}"

    def test_strip_double_quoted_identifiers(self):
        """_strip_string_literals should handle double-quoted identifiers."""
        result = _strip_string_literals('"DROP" FROM t')
        assert "DROP" not in result, \
            f"Double-quoted identifier not stripped: {result}"


# ── S5-4: config.py uses hand-crafted JSON ──────────────────────────

class TestS5_4_ConfigUsesEmitError:
    """config.py should use emit_error for consistency and maintenance."""

    def test_missing_dsn_uses_structured_output(self, monkeypatch):
        """Error output should match emit_error format exactly."""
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

        parsed = json.loads(output)
        # Must have ok=False (boolean, not string)
        assert parsed["ok"] is False
        assert isinstance(parsed["ok"], bool), \
            f"ok should be bool, got {type(parsed['ok'])}"
        assert "PG_DSN" in parsed["error"]


# ── S5-5: _detect_kind returns "select" for WITH+DML ──────────────

class TestS5_5_DetectKindWithDML:
    """WITH cte AS (...) INSERT INTO should return 'insert', not 'select'."""

    def test_with_insert(self):
        from pg_tool.services.query import _detect_kind
        kind = _detect_kind("WITH cte AS (SELECT 1) INSERT INTO t VALUES (1)")
        assert kind == "insert", f"WITH+INSERT should be 'insert', got '{kind}'"

    def test_with_update(self):
        from pg_tool.services.query import _detect_kind
        kind = _detect_kind("WITH cte AS (SELECT 1) UPDATE t SET x = 1")
        assert kind == "update", f"WITH+UPDATE should be 'update', got '{kind}'"

    def test_with_delete(self):
        from pg_tool.services.query import _detect_kind
        kind = _detect_kind("WITH cte AS (SELECT 1) DELETE FROM t WHERE x = 1")
        assert kind == "delete", f"WITH+DELETE should be 'delete', got '{kind}'"

    def test_with_select_unchanged(self):
        from pg_tool.services.query import _detect_kind
        kind = _detect_kind("WITH cte AS (SELECT 1) SELECT * FROM cte")
        assert kind == "select"


# ── S5 regression: all previous scanner tests must still pass ───────

class TestS5_Regression:
    """Verify S5 fixes don't break any existing scanner behavior."""

    # String literal keyword handling
    def test_keyword_in_single_quote_still_safe(self):
        r = scan("SELECT * FROM logs WHERE message = 'DROP TABLE test'")
        assert r.safe is True

    def test_keyword_in_dollar_quote_still_safe(self):
        r = scan("SELECT $$DROP TABLE test$$")
        assert r.safe is True

    def test_keyword_in_tagged_dollar_still_safe(self):
        r = scan("SELECT $body$DROP TABLE events$body$")
        assert r.safe is True

    # Comment handling
    def test_line_comment_then_select(self):
        r = scan("-- this is a comment\nSELECT 1")
        assert r.safe is True

    def test_block_comment_then_select(self):
        r = scan("/* comment */ SELECT 1")
        assert r.safe is True

    def test_keyword_in_comment_with_real_drop(self):
        r = scan("-- safe comment\nDROP TABLE events")
        assert r.safe is False

    # Multi-statement
    def test_semicolon_in_string_safe(self):
        r = scan("SELECT * FROM logs WHERE msg = 'error; retrying'")
        assert r.safe is True

    def test_real_multi_statement_blocked(self):
        r = scan("SELECT 1; DROP TABLE events")
        assert r.safe is False

    # Postgres escape: ''
    def test_double_quote_escape(self):
        r = scan("SELECT * FROM t WHERE msg = 'it''s a DROP'")
        assert r.safe is True

    # Basic blocked operations
    def test_drop_still_blocked(self):
        assert scan("DROP TABLE events").safe is False

    def test_alter_still_blocked(self):
        assert scan("ALTER TABLE t ADD COLUMN x TEXT").safe is False

    def test_truncate_still_blocked(self):
        assert scan("TRUNCATE events").safe is False

    def test_vacuum_still_blocked(self):
        assert scan("VACUUM FULL users").safe is False

    # Basic allowed operations
    def test_select_still_allowed(self):
        assert scan("SELECT 1").safe is True

    def test_insert_still_allowed(self):
        assert scan("INSERT INTO t (a) VALUES ('b')").safe is True

    def test_create_table_still_allowed(self):
        assert scan("CREATE TABLE t (id INT)").safe is True

    def test_create_index_still_allowed(self):
        assert scan("CREATE INDEX idx ON t (col)").safe is True
