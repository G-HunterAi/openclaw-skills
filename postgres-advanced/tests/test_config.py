"""Tests for configuration loading and validation."""

import pytest

from pg_tool.config import PgConfig, load_config


class TestConfigDefaults:
    """PgConfig should have sensible defaults."""

    def test_default_app_name(self):
        c = PgConfig(dsn="postgresql://x")
        assert c.app_name == "openclaw-postgres-advanced"

    def test_default_timeout(self):
        c = PgConfig(dsn="postgresql://x")
        assert c.statement_timeout_ms == 15000

    def test_default_connect_timeout(self):
        c = PgConfig(dsn="postgresql://x")
        assert c.connect_timeout_s == 5

    def test_connection_kwargs(self):
        c = PgConfig(dsn="postgresql://test:pass@host/db")
        kwargs = c.connection_kwargs()
        assert kwargs["conninfo"] == "postgresql://test:pass@host/db"
        assert kwargs["application_name"] == "openclaw-postgres-advanced"
        assert kwargs["connect_timeout"] == 5
        assert kwargs["autocommit"] is False

    def test_frozen(self):
        c = PgConfig(dsn="postgresql://x")
        with pytest.raises(AttributeError):
            c.dsn = "something else"


class TestLoadConfig:
    """load_config reads from environment."""

    def test_missing_dsn_exits(self, monkeypatch):
        monkeypatch.delenv("PG_DSN", raising=False)
        with pytest.raises(SystemExit):
            load_config()

    def test_empty_dsn_exits(self, monkeypatch):
        monkeypatch.setenv("PG_DSN", "  ")
        with pytest.raises(SystemExit):
            load_config()

    def test_valid_dsn(self, monkeypatch):
        monkeypatch.setenv("PG_DSN", "postgresql://test@localhost/db")
        c = load_config()
        assert c.dsn == "postgresql://test@localhost/db"

    def test_custom_app_name(self, monkeypatch):
        monkeypatch.setenv("PG_DSN", "postgresql://x")
        monkeypatch.setenv("PG_APP_NAME", "my-agent")
        c = load_config()
        assert c.app_name == "my-agent"

    def test_custom_timeout(self, monkeypatch):
        monkeypatch.setenv("PG_DSN", "postgresql://x")
        monkeypatch.setenv("PG_STATEMENT_TIMEOUT_MS", "30000")
        c = load_config()
        assert c.statement_timeout_ms == 30000

    def test_invalid_timeout_falls_back(self, monkeypatch):
        monkeypatch.setenv("PG_DSN", "postgresql://x")
        monkeypatch.setenv("PG_STATEMENT_TIMEOUT_MS", "not_a_number")
        c = load_config()
        assert c.statement_timeout_ms == 15000  # default
