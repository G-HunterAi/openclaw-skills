"""Bug-hunting tests — verify suspected issues.

Each test targets a specific suspected bug. Tests that FAIL
confirm the bug exists. Tests marked with xfail will be
converted to regular tests after fixes are applied.
"""

import pytest

from pg_tool.services.safety import scan


class TestBug1_MultiStatementFalsePositive:
    """Bug: Multi-statement check runs on raw SQL BEFORE string stripping.
    A semicolon inside a string literal should NOT trigger the block.
    """

    def test_semicolon_in_string_literal(self):
        """This should pass — the semicolon is inside a string, not a real multi-statement."""
        r = scan("SELECT * FROM logs WHERE msg = 'error; retrying'")
        assert r.safe is True, f"False positive: semicolon in string literal blocked. Reason: {r.reason}"

    def test_semicolon_in_insert_value(self):
        r = scan("INSERT INTO notes (content) VALUES ('line1; line2; line3')")
        assert r.safe is True, f"False positive: semicolon in INSERT value blocked. Reason: {r.reason}"

    def test_semicolon_in_like_pattern(self):
        r = scan("SELECT * FROM data WHERE col LIKE '%;%'")
        assert r.safe is True, f"False positive: semicolon in LIKE pattern blocked. Reason: {r.reason}"


class TestBug2_CreateTempAllowsTooMuch:
    """Bug: Allowed prefix regex matches CREATE TEMP/TEMPORARY without
    requiring TABLE after it. CREATE TEMP VIEW should be blocked.
    """

    def test_create_temp_view_blocked(self):
        """CREATE TEMP VIEW should NOT be allowed — only TABLE."""
        r = scan("CREATE TEMP VIEW my_view AS SELECT 1")
        assert r.safe is False, "CREATE TEMP VIEW was allowed but should be blocked"

    def test_create_temporary_sequence(self):
        """CREATE TEMPORARY SEQUENCE should NOT be allowed."""
        r = scan("CREATE TEMPORARY SEQUENCE my_seq")
        assert r.safe is False, "CREATE TEMPORARY SEQUENCE was allowed but should be blocked"

    def test_create_temp_table_still_works(self):
        """CREATE TEMP TABLE should still be allowed after fix."""
        r = scan("CREATE TEMP TABLE tmp AS SELECT 1")
        assert r.safe is True


class TestBug4_IlikeWildcardInjection:
    """Bug: ILIKE search terms containing % or _ are treated as SQL wildcards.
    This is in memory.py but we can't test it without a DB.
    Just documenting the issue — fix is to escape wildcards.
    """
    pass  # Requires live DB — documented in build_progress.md


class TestBug5_DetectKindIgnoresComments:
    """Bug: _detect_kind doesn't strip comments, so a comment before
    a SELECT could make it return "unknown".
    """

    def test_commented_select(self):
        from pg_tool.services.query import _detect_kind
        kind = _detect_kind("-- fetch all users\nSELECT * FROM users")
        assert kind == "select", f"Expected 'select', got '{kind}'"

    def test_block_commented_insert(self):
        from pg_tool.services.query import _detect_kind
        kind = _detect_kind("/* batch insert */ INSERT INTO users (name) VALUES ('a')")
        assert kind == "insert", f"Expected 'insert', got '{kind}'"
