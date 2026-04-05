"""SQL safety scanner for postgres-advanced.

Blocks destructive DDL and multi-statement SQL before execution.
Allows: SELECT, INSERT, UPDATE, DELETE, WITH, CREATE TABLE/INDEX.
Blocks: DROP, ALTER, TRUNCATE, GRANT, REVOKE, CREATE EXTENSION,
        VACUUM, ANALYZE, COPY ... PROGRAM, multi-statement SQL.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

# Patterns that are always blocked (case-insensitive, word-boundary)
_BLOCKED_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("DROP", re.compile(r"\bDROP\b", re.IGNORECASE)),
    ("ALTER", re.compile(r"\bALTER\b", re.IGNORECASE)),
    ("TRUNCATE", re.compile(r"\bTRUNCATE\b", re.IGNORECASE)),
    ("GRANT", re.compile(r"\bGRANT\b", re.IGNORECASE)),
    ("REVOKE", re.compile(r"\bREVOKE\b", re.IGNORECASE)),
    ("CREATE EXTENSION", re.compile(r"\bCREATE\s+EXTENSION\b", re.IGNORECASE)),
    ("VACUUM", re.compile(r"\bVACUUM\b", re.IGNORECASE)),
    ("ANALYZE", re.compile(r"\bANALYZE\b", re.IGNORECASE)),
    ("COPY PROGRAM", re.compile(r"\bCOPY\b.*\bPROGRAM\b", re.IGNORECASE | re.DOTALL)),
]

# Allowed statement prefixes (after stripping whitespace and comments)
_ALLOWED_PREFIXES = re.compile(
    r"^\s*(?:SELECT|INSERT|UPDATE|DELETE|WITH|CREATE\s+(?:TABLE|INDEX|UNIQUE\s+INDEX|(?:TEMP|TEMPORARY)\s+TABLE))\b",
    re.IGNORECASE,
)

# Detect multiple statements (semicolon followed by non-whitespace content)
_MULTI_STATEMENT = re.compile(r";\s*\S")


def _strip_comments(sql: str) -> str:
    """Remove SQL comments to avoid false positives on keywords in comments."""
    # Remove -- line comments
    sql = re.sub(r"--[^\n]*", " ", sql)
    # Remove /* */ block comments
    sql = re.sub(r"/\*.*?\*/", " ", sql, flags=re.DOTALL)
    return sql


def _strip_string_literals(sql: str) -> str:
    """Replace string literals and quoted identifiers with placeholders.

    Uses a SINGLE-PASS combined regex to prevent cross-type interference
    (e.g., a single-quote inside a dollar-quoted string eating the closing
    delimiter). The regex engine processes left-to-right: whichever literal
    type starts first at a given position gets matched first.

    Handles (in alternation order — longest/most-specific first):
    - Tagged dollar-quotes: $tag$hello$tag$ (tag is an identifier)
    - Untagged dollar-quotes: $$hello$$
    - E-strings: E'hello \\' world' (backslash escapes allowed)
    - Standard strings: 'hello world' (only '' escapes, backslash is literal)
    - Double-quoted identifiers: "column_name" (with "" escape)

    PostgreSQL default: standard_conforming_strings = on (since 9.1).
    In standard strings, backslash is a LITERAL character — only '' escapes
    a single quote.  E-prefix strings (E'...') DO support C-style backslash
    escapes.  Using the wrong escape convention creates SQL injection vectors.
    """
    return _STRING_LITERAL_RE.sub("'_'", sql)


# Combined regex — order matters:
# 1. Dollar-quotes before single-quotes (prevent delimiter consumption)
# 2. E-strings before standard strings (E'...' supports \' escapes)
# 3. Standard strings use '' only (backslash is literal per SQL standard)
# 4. Double-quoted identifiers (prevent false positives on "DROP" etc.)
_STRING_LITERAL_RE = re.compile(
    r"""
      \$([A-Za-z_]\w*)\$.*?\$\1\$   # tagged dollar-quote: $tag$...$tag$
    | \$\$.*?\$\$                     # untagged dollar-quote: $$...$$
    | [eE]'(?:[^'\\]|\\.)*'          # E-string (backslash escapes valid)
    | '(?:[^']|'')*'                  # standard string (only '' escapes)
    | "(?:[^"]|"")*"                  # double-quoted identifier ("" escape)
    """,
    re.VERBOSE | re.DOTALL,
)


@dataclass
class ScanResult:
    """Result of SQL safety scan."""

    safe: bool
    reason: str | None = None
    sql_fragment: str | None = None


def scan(sql: str) -> ScanResult:
    """Scan SQL for safety.

    Returns ScanResult with safe=True if the SQL is allowed,
    or safe=False with a reason if blocked.
    """
    if not sql or not sql.strip():
        return ScanResult(safe=False, reason="Empty SQL")

    # Strip string literals FIRST, then comments.
    # ORDER MATTERS: dollar-quoted strings can contain '--' or '/*' which
    # must NOT be treated as comment delimiters. By stripping strings first,
    # we replace $$--$$ with '_' before the comment stripper sees the '--'.
    cleaned = _strip_comments(_strip_string_literals(sql))

    # Check for multi-statement SQL (on cleaned version — semicolons in strings are gone)
    if _MULTI_STATEMENT.search(cleaned):
        return ScanResult(
            safe=False,
            reason="Multi-statement SQL is blocked. Split into separate pg query calls.",
            sql_fragment=sql[:80] + "..." if len(sql) > 80 else sql,
        )

    # Check blocked patterns
    for name, pattern in _BLOCKED_PATTERNS:
        match = pattern.search(cleaned)
        if match:
            return ScanResult(
                safe=False,
                reason=f"Unsafe SQL detected: {name} not allowed",
                sql_fragment=sql[:80] + "..." if len(sql) > 80 else sql,
            )

    # Verify it starts with an allowed statement type
    if not _ALLOWED_PREFIXES.match(cleaned):
        return ScanResult(
            safe=False,
            reason="Statement type not allowed. Allowed: SELECT, INSERT, UPDATE, DELETE, WITH, CREATE TABLE/INDEX.",
            sql_fragment=sql[:80] + "..." if len(sql) > 80 else sql,
        )

    return ScanResult(safe=True)
