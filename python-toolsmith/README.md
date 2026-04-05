# python-toolsmith

Production-ready patterns for building Python CLI tools with Click, SQLite, and Rich. Golden scaffolds, anti-patterns, and guardrails for durable command-line applications.

## Quick Start

1. **Copy the golden scaffold** from `references/golden-scaffold.md`
2. **Replace `your_tool` with your package name**
3. **Install in editable mode:**
   ```bash
   pip install -e .
   ```
4. **Run the basic commands:**
   ```bash
   my-tool --help
   my-tool --version
   my-tool health
   ```
5. **Add your feature** following the Pre-Delivery Checklist

## Key Principles

- **Click groups & commands** for organized CLI
- **SQLite with explicit transactions** for local persistence
- **Atomic writes** for crash-safe config/state
- **Parameterized SQL only** (no injection vulnerabilities)
- **Safe subprocesses** (list args, no `shell=True`)
- **Input validation** at the Click boundary
- **Stable exit codes** (1 expected error, 2 bug, 130 Ctrl+C)
- **Minimal dependencies** (Click, Rich, stdlib-first)

## When to Use

✓ Python CLI tools, Click-based commands, local SQLite persistence
✗ Web apps (Flask/FastAPI), data scripts (plain Python), ML pipelines

## Core Files

- **SKILL.md** — Complete reference, guardrails, error handling
- **references/golden-scaffold.md** — Copy-paste templates (pyproject.toml, cli.py, db.py, config.py, errors.py, logging_.py, utils.py, tests, CHANGELOG)
- **references/anti-patterns.md** — What NOT to do (shell injection, SQL injection, non-atomic writes, etc.)
- **references/sqlite-patterns.md** — Advanced SQLite techniques (migrations, indexes, transactions, backups)
- **LICENSE** — MIT (2025-2026 G-HunterAi)

## Pre-Delivery Checklist

Before releasing a CLI or feature:

- [ ] `tool --help` shows all commands
- [ ] `tool --version` prints semantic version
- [ ] `tool health` validates readiness
- [ ] Config loads with fallback + env overrides
- [ ] No duplicate log handlers
- [ ] Important writes use `atomic_write()`
- [ ] All SQL parameterized
- [ ] Subprocesses use list args
- [ ] At least one test added/updated
- [ ] `pytest` passes
- [ ] `ruff` linter passes
- [ ] If schema/output/config changed: update version + CHANGELOG

## Works Well With

- **postgres-advanced** — Production DB backend instead of SQLite
- **git-github** — Version control integration
- **workflow-orchestrator** — Tool as reusable pipeline step

## Author

G-HunterAi
