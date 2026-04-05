"""CLI smoke tests for postgres-advanced.

Verify all commands exist and respond to --help.
These don't need a database.
"""

from click.testing import CliRunner

from pg_tool.cli import cli


runner = CliRunner()


class TestCLIStructure:
    """All commands and groups should exist and show help."""

    def test_root_help(self):
        result = runner.invoke(cli, ["--help"])
        assert result.exit_code == 0
        assert "postgres-advanced" in result.output

    def test_health_help(self):
        result = runner.invoke(cli, ["health", "--help"])
        assert result.exit_code == 0

    def test_migrate_group(self):
        result = runner.invoke(cli, ["migrate", "--help"])
        assert result.exit_code == 0
        assert "up" in result.output
        assert "status" in result.output

    def test_query_help(self):
        result = runner.invoke(cli, ["query", "--help"])
        assert result.exit_code == 0
        assert "--sql" in result.output

    def test_mem_group(self):
        result = runner.invoke(cli, ["mem", "--help"])
        assert result.exit_code == 0
        assert "set" in result.output
        assert "get" in result.output
        assert "search" in result.output
        assert "delete" in result.output

    def test_event_group(self):
        result = runner.invoke(cli, ["event", "--help"])
        assert result.exit_code == 0
        assert "append" in result.output
        assert "tail" in result.output

    def test_backup_group(self):
        result = runner.invoke(cli, ["backup", "--help"])
        assert result.exit_code == 0
        assert "create" in result.output


class TestMissingConfig:
    """Commands should fail gracefully without PG_DSN."""

    def test_health_no_dsn(self, monkeypatch):
        monkeypatch.delenv("PG_DSN", raising=False)
        result = runner.invoke(cli, ["health"])
        assert result.exit_code != 0
        assert "PG_DSN" in result.output

    def test_query_no_dsn(self, monkeypatch):
        monkeypatch.delenv("PG_DSN", raising=False)
        result = runner.invoke(cli, ["query", "--sql", "SELECT 1"])
        assert result.exit_code != 0

    def test_mem_set_no_dsn(self, monkeypatch):
        monkeypatch.delenv("PG_DSN", raising=False)
        result = runner.invoke(cli, ["mem", "set", "--namespace", "test", "--key", "k", "--json", '{"v":1}'])
        assert result.exit_code != 0
