"""Tests for the SQL safety scanner.

These are pure logic tests — no DB or mocking needed.
"""

import pytest

from pg_tool.services.safety import ScanResult, scan


class TestAllowedStatements:
    """Statements the scanner MUST allow."""

    def test_simple_select(self):
        r = scan("SELECT * FROM users")
        assert r.safe is True

    def test_select_with_where(self):
        r = scan("SELECT id, name FROM users WHERE active = true")
        assert r.safe is True

    def test_select_with_join(self):
        r = scan("SELECT u.name, o.total FROM users u JOIN orders o ON u.id = o.user_id")
        assert r.safe is True

    def test_with_cte(self):
        r = scan("WITH recent AS (SELECT * FROM events WHERE ts > now() - interval '1 day') SELECT * FROM recent")
        assert r.safe is True

    def test_insert(self):
        r = scan("INSERT INTO agent_memory (namespace, key, value) VALUES ('ns', 'k', '{}')")
        assert r.safe is True

    def test_update(self):
        r = scan("UPDATE agent_memory SET value = '{}' WHERE namespace = 'ns' AND key = 'k'")
        assert r.safe is True

    def test_delete(self):
        r = scan("DELETE FROM agent_memory WHERE namespace = 'ns' AND key = 'k'")
        assert r.safe is True

    def test_create_table(self):
        r = scan("CREATE TABLE test_skill_table (id SERIAL PRIMARY KEY, name TEXT)")
        assert r.safe is True

    def test_create_index(self):
        r = scan("CREATE INDEX idx_test ON test_table (name)")
        assert r.safe is True

    def test_create_unique_index(self):
        r = scan("CREATE UNIQUE INDEX idx_uniq ON test_table (email)")
        assert r.safe is True

    def test_create_temp_table(self):
        r = scan("CREATE TEMP TABLE tmp_results AS SELECT 1")
        assert r.safe is True

    def test_create_temporary_table(self):
        r = scan("CREATE TEMPORARY TABLE tmp_results (id INT)")
        assert r.safe is True

    def test_leading_whitespace(self):
        r = scan("   SELECT 1")
        assert r.safe is True

    def test_sql_comments_ignored(self):
        r = scan("-- This is a comment\nSELECT 1")
        assert r.safe is True

    def test_block_comment_ignored(self):
        r = scan("/* comment */ SELECT 1")
        assert r.safe is True

    def test_keyword_in_string_literal_not_blocked(self):
        """DROP inside a string literal should NOT trigger block."""
        r = scan("SELECT * FROM logs WHERE message = 'DROP TABLE test'")
        assert r.safe is True

    def test_keyword_in_dollar_quoted_literal(self):
        """DROP inside $$...$$ should NOT trigger block."""
        r = scan("SELECT $$DROP TABLE test$$")
        assert r.safe is True


class TestBlockedStatements:
    """Statements the scanner MUST block."""

    def test_drop_table(self):
        r = scan("DROP TABLE events")
        assert r.safe is False
        assert "DROP" in r.reason

    def test_drop_index(self):
        r = scan("DROP INDEX idx_test")
        assert r.safe is False

    def test_alter_table(self):
        r = scan("ALTER TABLE agent_memory ADD COLUMN extra TEXT")
        assert r.safe is False
        assert "ALTER" in r.reason

    def test_truncate(self):
        r = scan("TRUNCATE events")
        assert r.safe is False
        assert "TRUNCATE" in r.reason

    def test_grant(self):
        r = scan("GRANT SELECT ON users TO readonly")
        assert r.safe is False
        assert "GRANT" in r.reason

    def test_revoke(self):
        r = scan("REVOKE ALL ON users FROM public")
        assert r.safe is False
        assert "REVOKE" in r.reason

    def test_create_extension(self):
        r = scan("CREATE EXTENSION pg_trgm")
        assert r.safe is False
        assert "CREATE EXTENSION" in r.reason

    def test_vacuum(self):
        r = scan("VACUUM FULL users")
        assert r.safe is False
        assert "VACUUM" in r.reason

    def test_analyze(self):
        r = scan("ANALYZE users")
        assert r.safe is False
        assert "ANALYZE" in r.reason

    def test_copy_program(self):
        r = scan("COPY users TO PROGRAM 'cat > /tmp/out'")
        assert r.safe is False
        assert "COPY PROGRAM" in r.reason

    def test_multi_statement(self):
        r = scan("SELECT 1; DROP TABLE events")
        assert r.safe is False
        assert "Multi-statement" in r.reason

    def test_empty_sql(self):
        r = scan("")
        assert r.safe is False

    def test_whitespace_only(self):
        r = scan("   \n  ")
        assert r.safe is False

    def test_unknown_statement_type(self):
        """Statements that don't start with allowed prefixes are blocked."""
        r = scan("EXPLAIN SELECT 1")
        assert r.safe is False
        assert "not allowed" in r.reason

    def test_drop_in_comment_still_blocked_if_real_drop_exists(self):
        """Ensure we check the cleaned SQL, not comments."""
        r = scan("-- safe comment\nDROP TABLE events")
        assert r.safe is False


class TestEdgeCases:
    """Edge cases and tricky inputs."""

    def test_case_insensitive_block(self):
        r = scan("drop table events")
        assert r.safe is False

    def test_case_insensitive_allow(self):
        r = scan("select 1")
        assert r.safe is True

    def test_create_table_not_blocked_by_create_extension(self):
        """CREATE TABLE should pass even though CREATE EXTENSION is blocked."""
        r = scan("CREATE TABLE my_table (id INT)")
        assert r.safe is True

    def test_semicolon_at_end_no_content_after(self):
        """Trailing semicolon with nothing after should be OK."""
        r = scan("SELECT 1;")
        assert r.safe is True

    def test_semicolon_with_whitespace_only_after(self):
        """Semicolon followed by only whitespace should be OK."""
        r = scan("SELECT 1;   \n  ")
        assert r.safe is True

    def test_sql_fragment_included_on_block(self):
        """Blocked results should include a sql_fragment for debugging."""
        r = scan("DROP TABLE events")
        assert r.sql_fragment is not None
        assert "DROP" in r.sql_fragment

    def test_long_sql_fragment_truncated(self):
        """Very long SQL should be truncated in fragment."""
        long_sql = "DROP TABLE " + "x" * 200
        r = scan(long_sql)
        assert r.safe is False
        assert len(r.sql_fragment) < len(long_sql)
        assert r.sql_fragment.endswith("...")
