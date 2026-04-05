# git-github Skill

A comprehensive Git and GitHub workflow automation skill for Claude. Streamline version control, pull requests, issues, and releases with safety-first practices.

## Features

- **Repository Management** — Clone, fetch, pull, push with verification
- **Branch Workflows** — Create, switch, merge, delete with safety guards
- **Conventional Commits** — Standardized commit messages with semantic types
- **Pull Requests** — Create, review, approve, merge with multiple strategies
- **Issue Tracking** — Create, label, assign, organize, and close issues
- **Release Management** — Semantic versioning, changelogs, GitHub Releases
- **Code Review** — Review comments, approvals, merge conflict resolution
- **Safety Guardrails** — No force pushes to main, confirmation for destructive ops

## Quick Start

1. **Prerequisites**
   ```bash
   git --version && gh --version
   gh auth status
   ```

2. **Clone Repository**
   ```bash
   gh repo clone owner/repo-name
   cd repo-name
   ```

3. **Create Feature Branch**
   ```bash
   git checkout -b feature/my-feature
   ```

4. **Commit Changes**
   ```bash
   git add .
   git commit -m "feat: add new capability"
   ```

5. **Open Pull Request**
   ```bash
   git push -u origin feature/my-feature
   gh pr create --title "Add feature" --body "Description"
   ```

6. **Merge When Ready**
   ```bash
   gh pr merge <pr-number> --squash
   ```

## Documentation

- **SKILL.md** — Complete skill guide with examples and safety rules
- **references/pr-workflow.md** — Pull request lifecycle and best practices
- **references/issue-mgmt.md** — Issue templates, labels, and organization
- **references/release.md** — Semantic versioning and release automation

## Key Concepts

### Conventional Commits

Standardize commit messages:
```
feat(scope): description
fix(scope): description
chore: build and dependency updates
docs: documentation changes
refactor: code refactoring
test: test additions
```

### Branch Naming

Organize work:
```
feature/user-authentication
bugfix/login-validation
hotfix/critical-security-issue
release/v1.2.0
```

### Pull Request Strategy

Choose merge approach:
- **Merge** — Preserves full history
- **Squash** — Clean linear history
- **Rebase** — Individual commits on main

### Semantic Versioning

Version format: `MAJOR.MINOR.PATCH`
- Major: Breaking changes
- Minor: New backward-compatible features
- Patch: Bug fixes

## Safety Rules

🛑 **Destructive Operations**

1. No force push to main/master without explicit confirmation
2. Always confirm before deleting branches
3. Create new commits instead of amending on shared branches
4. Always show diffs before committing
5. Pull before pushing to avoid rejections

## Common Tasks

### Create and Push Feature Branch
```bash
git checkout -b feature/new-feature
git commit -m "feat: implement feature"
git push -u origin feature/new-feature
```

### Open Pull Request
```bash
gh pr create --title "Add feature" --body "Description" --draft
gh pr ready <pr-number>
gh pr edit <pr-number> --add-reviewer alice,bob
```

### Manage Issues
```bash
gh issue list --state open
gh issue create --title "Fix bug" --label "bug,high-priority"
gh issue edit <issue-number> --add-assignee @me
```

### Create Release
```bash
git tag -a v1.2.0 -m "Release v1.2.0"
git push origin v1.2.0
gh release create v1.2.0 --notes-file CHANGELOG.md
```

### Merge Pull Request
```bash
gh pr view <pr-number>              # Review
gh pr review <pr-number> --approve  # Approve
gh pr merge <pr-number> --squash    # Merge with squash
```

## Works With

- **python-toolsmith** — Git-tracked Python projects
- **postgres-advanced** — Database migrations via git
- **mission-control** — Link issues to projects
- **workflow-orchestrator** — Automate CI/CD with git

## Prerequisites

- Git 2.30+
- GitHub CLI (gh) 2.0+
- GitHub account with authentication: `gh auth login`

## License

MIT License - See LICENSE file for details

## Contributing

Contributions welcome! This skill is maintained by G-HunterAi and the Claude community.

## Support

- Check SKILL.md for detailed usage
- Review references/ for workflow guides
- Run `gh help` for CLI documentation
- Visit https://docs.github.com for GitHub docs
