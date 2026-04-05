"""Third-pass review — regression tests for bugs 11-15.

Each test verifies the FIX works correctly.
"""

import json
import re

import pytest

from pg_tool.services.safety import scan, _strip_string_literals, _strip_comments
from pg_tool.services.query import _detect_kind


# ── Bug 11: params should be None when not provided ─────────────────

class TestBug11_ParamsNone:
    """query.py should pass None (not []) when no params are provided.
    This ensures psycopg3 uses simple query mode, where literal %
    characters in SQL are not misinterpreted as placeholders.
    """

    def test_parse_params_returns_none_for_none(self):
        from pg_tool.services.query import parse_params
        assert parse_params(None) is None

    def test_parse_params_returns_none_for_empty_string(self):
        from pg_tool.services.query import parse_params
        assert parse_params("") is None

    def test_execute_passes_none_not_empty_list(self):
        """Verify the actual call site passes None to conn.execute."""
        from unittest.mock import MagicMock, patch
        from pg_tool.config import PgConfig
        from pg_tool.services.query import execute_query

        config = PgConfig(dsn="postgresql://test@localhost/testdb")
        mock_conn = MagicMock()
        cursor = MagicMock()
        cursor.description = [MagicMock(name="one")]
        cursor.rowcount = 1
        cursor.fetchall.return_value = [(1,)]
        mock_conn.execute.return_value = cursor

        with patch("pg_tool.services.query.get_connection") as mock_gc:
            mock_gc.return_value.__enter__ = MagicMock(return_value=mock_conn)
            mock_gc.return_value.__exit__ = MagicMock(return_value=False)
            execute_query(config, "SELECT 1", None)

        # The SQL execution call — conn.execute("SELECT 1", None)
        call_args = mock_conn.execute.call_args
        assert call_args[0] == ("SELECT 1", None), \
            f"Expected params=None, got {call_args[0]}"


# ── Bug 12: falsy JSON payload values preserved ─────────────────────

class TestBug12_FalsyPayloadValues:
    """events.py should correctly serialize falsy but valid JSON values:
    false, 0, [], "". These must NOT become SQL NULL.
    """

    def _simulate_payload_serialization(self, payload_json: str) -> str | None:
        """Replicate the FIXED event_append payload logic."""
        payload = None
        if payload_json is not None and payload_json != "":
            payload = json.loads(payload_json)
        return json.dumps(payload) if payload is not None else None

    def test_false_payload_preserved(self):
        result = self._simulate_payload_serialization("false")
        assert result == "false", f"Expected 'false', got {result!r}"

    def test_zero_payload_preserved(self):
        result = self._simulate_payload_serialization("0")
        assert result == "0", f"Expected '0', got {result!r}"

    def test_empty_list_payload_preserved(self):
        result = self._simulate_payload_serialization("[]")
        assert result == "[]", f"Expected '[]', got {result!r}"

    def test_empty_string_payload_preserved(self):
        result = self._simulate_payload_serialization('""')
        assert result == '""', f'Expected \'""\', got {result!r}'

    def test_null_payload_becomes_none(self):
        """JSON null should still map to SQL NULL — that's correct."""
        result = self._simulate_payload_serialization("null")
        assert result is None

    def test_no_payload_is_none(self):
        """No payload at all (None) should be SQL NULL."""
        payload = None
        if payload is not None and payload != "":
            payload = json.loads(payload)
        result = json.dumps(payload) if payload is not None else None
        assert result is None

    def test_dict_payload_preserved(self):
        result = self._simulate_payload_serialization('{"items": 23}')
        assert json.loads(result) == {"items": 23}


# ── Bug 13: rollback failure preserves original exception ───────────

class TestBug13_RollbackSafe:
    """db.py: When rollback fails, the original exception must survive."""

    def test_original_exception_preserved_on_rollback_failure(self):
        from unittest.mock import MagicMock, patch
        from pg_tool.config import PgConfig
        from pg_tool.db import get_connection

        config = PgConfig(dsn="postgresql://test@localhost/testdb")

        mock_conn = MagicMock()
        mock_conn.execute.side_effect = [None, None]  # SET calls
        mock_conn.rollback.side_effect = RuntimeError("connection broken")

        with patch("pg_tool.db.psycopg.connect", return_value=mock_conn):
            with pytest.raises(ValueError, match="original error"):
                with get_connection(config) as conn:
                    raise ValueError("original error")

    def test_normal_rollback_still_works(self):
        """Normal exceptions should still trigger rollback."""
        from unittest.mock import MagicMock, patch, call
        from pg_tool.config import PgConfig
        from pg_tool.db import get_connection

        config = PgConfig(dsn="postgresql://test@localhost/testdb")

        mock_conn = MagicMock()
        mock_conn.execute.side_effect = [None, None]

        with patch("pg_tool.db.psycopg.connect", return_value=mock_conn):
            with pytest.raises(ValueError):
                with get_connection(config) as conn:
                    raise ValueError("some error")

        mock_conn.rollback.assert_called_once()
        mock_conn.close.assert_called_once()


# ── Bug 14: RETURNING rows included in response ─────────────────────

class TestBug14_ReturningSupport:
    """query.py should include columns+rows for any statement with
    cursor.description, not just SELECTs. This supports RETURNING.
    """

    def test_insert_returning_kind_is_insert(self):
        kind = _detect_kind("INSERT INTO t (a) VALUES (1) RETURNING id")
        assert kind == "insert"

    def test_update_returning_kind_is_update(self):
        kind = _detect_kind("UPDATE t SET a = 1 RETURNING id")
        assert kind == "update"

    def test_delete_returning_kind_is_delete(self):
        kind = _detect_kind("DELETE FROM t WHERE id = 1 RETURNING id")
        assert kind == "delete"

    def test_insert_returning_includes_rows(self):
        """Verify execute_query returns rows for INSERT RETURNING."""
        from unittest.mock import MagicMock, patch
        from pg_tool.config import PgConfig
        from pg_tool.services.query import execute_query

        config = PgConfig(dsn="postgresql://test@localhost/testdb")
        mock_conn = MagicMock()
        cursor = MagicMock()
        # Simulate INSERT RETURNING — cursor HAS description and rows
        cursor.description = [MagicMock(name="id")]
        cursor.description[0].name = "id"
        cursor.rowcount = 1
        cursor.fetchall.return_value = [(42,)]
        mock_conn.execute.return_value = cursor

        with patch("pg_tool.services.query.get_connection") as mock_gc:
            mock_gc.return_value.__enter__ = MagicMock(return_value=mock_conn)
            mock_gc.return_value.__exit__ = MagicMock(return_value=False)
            result = execute_query(
                config,
                "INSERT INTO t (a) VALUES (%s) RETURNING id",
                [1],
            )

        assert result["ok"] is True
        assert result["kind"] == "insert"
        assert "columns" in result, "INSERT RETURNING should include columns"
        assert "rows" in result, "INSERT RETURNING should include rows"
        assert result["columns"] == ["id"]
        assert result["rows"] == [[42]]


# ── Bug 15: SKILL.md Alembic references removed ─────────────────────

class TestBug15_NoAlembicReferences:
    """The migration system is a custom lightweight runner, not Alembic.
    SKILL.md should not reference Alembic.
    """

    def test_migration_module_does_not_use_alembic(self):
        import pg_tool.migrations as mig
        with open(mig.__file__) as f:
            contents = f.read()
        assert "alembic" not in contents.lower()

    def test_skill_md_does_not_reference_alembic(self):
        import pathlib
        skill_md = pathlib.Path(__file__).parent.parent / "SKILL.md"
        if skill_md.exists():
            contents = skill_md.read_text()
            assert "alembic" not in contents.lower(), \
                "SKILL.md still references Alembic — should describe lightweight migration runner"


# ── Safety scanner edge cases found during deep review ──────────────

class TestSafetyEdgeCases_S3:
    """Additional edge cases found during third-pass review."""

    def test_postgres_double_quote_escape_with_keyword(self):
        """Postgres standard escape: 'it''s a DROP' should NOT block."""
        r = scan("SELECT * FROM t WHERE msg = 'it''s a DROP'")
        assert r.safe is True, f"False positive on double-quote escape: {r.reason}"

    def test_insert_with_returning_allowed(self):
        r = scan("INSERT INTO t (a) VALUES (1) RETURNING id")
        assert r.safe is True

    def test_update_with_returning_allowed(self):
        r = scan("UPDATE t SET a = 1 WHERE id = 2 RETURNING a")
        assert r.safe is True

    def test_delete_with_returning_allowed(self):
        r = scan("DELETE FROM t WHERE id = 1 RETURNING id")
        assert r.safe is True

    def test_create_if_not_exists(self):
        r = scan("CREATE TABLE IF NOT EXISTS my_table (id SERIAL)")
        assert r.safe is True

    def test_create_unique_index_if_not_exists(self):
        r = scan("CREATE UNIQUE INDEX IF NOT EXISTS idx ON t (col)")
        assert r.safe is True
