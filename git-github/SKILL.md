---
name: git-github
version: 1.0.0
description: >
  Complete Git and GitHub workflow automation. Clone repos, manage branches, create commits with conventional messages, open pull requests, manage issues, and publish releases. Use this skill when the user needs to: commit code, open a PR, manage branches, create releases, work with GitHub issues, review code, or any git/GitHub operation. Also trigger for "git", "github", "commit", "pull request", "PR", "branch", "merge", "release", or "repository."
author: G-HunterAi
license: MIT
tags: [git, github, version-control, pr, code-review, releases]
platforms: [all]
category: tooling
metadata:
  clawdbot:
    emoji: "🔀"
    requires:
      bins: [git, gh]
---

# git-github Skill

## Overview

Automate Git and GitHub workflows with safety guardrails. This skill handles version control operations, pull requests, issue tracking, and release publishing. Perfect for: committing code, managing branches, opening PRs, code review, working with issues, and publishing releases.

## When to Use This Skill

**Use git-github when:**
- Cloning or managing repositories
- Creating or switching branches
- Committing code with conventional messages
- Opening, reviewing, or merging pull requests
- Creating or managing GitHub issues
- Publishing releases with semantic versioning
- Working with tags and release notes
- Performing code reviews
- Managing branch protection rules
- Syncing with remote repositories

**Do NOT use for:**
- CI/CD pipeline configuration (use dedicated CI tools: GitHub Actions, GitLab CI, Jenkins)
- Code deployment beyond tagging (use deployment tools: Kubernetes, Terraform, Ansible)
- Project management beyond GitHub issues (use mission-control, Asana, Linear)
- Repository creation from scratch (use web UI for initial setup)

## Prerequisites

1. **Git** 2.30 or newer: `git --version`
2. **GitHub CLI (gh)** 2.0 or newer: `gh --version`
3. **Authenticated GitHub access**: Run `gh auth login` if needed
4. **Git configured**: `git config --global user.name` and `git config --global user.email`

Verify setup:
```bash
git --version && gh --version && gh auth status
```

## Quick Start

### Basic Workflow: Clone → Branch → Commit → Push → PR

```bash
# 1. Clone a repository
gh repo clone owner/repo-name

# 2. Create and checkout a feature branch
git checkout -b feature/my-feature

# 3. Make changes and stage them
git add .

# 4. Commit with conventional message
git commit -m "feat: add new feature"

# 5. Push to remote
git push -u origin feature/my-feature

# 6. Open a pull request
gh pr create --title "Add new feature" --body "Detailed description"

# 7. Wait for review, then merge
gh pr merge <pr-number> --merge
```

## Core Concepts

### Conventional Commits

Follow the Conventional Commits specification for clear, semantic commit messages:

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat:` New feature
- `fix:` Bug fix
- `chore:` Build, dependencies, tooling
- `docs:` Documentation updates
- `refactor:` Code refactoring without feature change
- `test:` Test additions or updates
- `perf:` Performance improvements
- `style:` Code style (formatting, missing semicolons, etc.)
- `ci:` CI/CD configuration
- `revert:` Revert previous commit

**Examples:**
```
feat(auth): add two-factor authentication
fix(api): handle null response in error handler
docs: update README with setup instructions
chore(deps): upgrade typescript to 5.0
```

### Branch Naming Conventions

Organize branches by type and purpose:

- `feature/user-authentication` — New features
- `bugfix/login-validation` — Bug fixes
- `hotfix/critical-security-issue` — Production fixes
- `release/v1.2.0` — Release preparation
- `chore/update-dependencies` — Maintenance

### Pull Request Workflow

1. **Draft** — PR created, work in progress
2. **Review** — Request reviewers, address feedback
3. **Approve** — Reviewers approve changes
4. **Merge** — Merge to main/master
5. **Close** — PR closed after merge

Merge strategies:
- **Merge commit** — Preserves full history
- **Squash merge** — Single commit, clean history
- **Rebase merge** — Linear history

### Semantic Versioning (Releases)

Follow SemVer: `MAJOR.MINOR.PATCH`

- **MAJOR** — Breaking changes
- **MINOR** — Backward-compatible features
- **PATCH** — Bug fixes

Example: `v1.2.3` → `v1.3.0` (new minor feature)

## Core Usage Examples

### Example 1: Create Feature Branch and Commit

```bash
# Switch to main and pull latest
git checkout main
git pull origin main

# Create feature branch
git checkout -b feature/dark-mode

# Make changes
echo "body { theme: dark; }" >> styles.css

# Show diff before committing
git diff

# Stage and commit
git add styles.css
git commit -m "feat(ui): add dark mode toggle"

# Push to remote
git push -u origin feature/dark-mode
```

### Example 2: Open a Pull Request

```bash
# After pushing branch, create PR
gh pr create \
  --title "Add dark mode support" \
  --body "Implements user preference toggle for light/dark theme" \
  --draft

# Remove draft status when ready
gh pr ready <pr-number>

# Request reviewers
gh pr edit <pr-number> --add-reviewer alice,bob

# View PR status
gh pr view <pr-number>
```

### Example 3: List and Manage Issues

```bash
# List all open issues
gh issue list --state open

# List issues assigned to me
gh issue list --assignee @me

# Create an issue
gh issue create \
  --title "Fix navigation menu on mobile" \
  --body "Navigation doesn't collapse on small screens" \
  --label "bug,mobile"

# Add label to existing issue
gh issue edit <issue-number> --add-label "high-priority"

# Close an issue
gh issue close <issue-number>
```

### Example 4: Create GitHub Release with Changelog

```bash
# Tag version
git tag -a v1.2.0 -m "Release version 1.2.0"
git push origin v1.2.0

# Create release
gh release create v1.2.0 \
  --title "Version 1.2.0" \
  --notes "
## Features
- Add dark mode support
- Improve performance

## Bug Fixes
- Fix navigation collapse on mobile

## Breaking Changes
- Remove deprecated API endpoint
"

# List releases
gh release list

# View specific release
gh release view v1.2.0
```

### Example 5: Review and Merge Pull Request

```bash
# Check out PR to review locally
gh pr checkout <pr-number>

# View diff
git diff main

# After approval, merge with squash
gh pr merge <pr-number> --squash

# Alternative: merge commit (preserves history)
gh pr merge <pr-number> --merge

# Delete branch after merge
git push origin --delete feature/branch-name
git branch -d feature/branch-name
```

### Example 6: Squash Merge for Clean History

```bash
# On feature branch, show commits
git log main..HEAD --oneline

# Merge with squash to main
git checkout main
git pull origin main
git merge --squash feature/my-feature
git commit -m "feat: implement complex feature"
git push origin main

# Delete feature branch
git branch -d feature/my-feature
```

## Safety Rules

🛑 **Destructive Operations Require Explicit Confirmation**

1. **Never force push to main/master** without explicit user confirmation
   - `git push --force-with-lease` only after user approval
   - Always warn before rewriting history on shared branches

2. **Always confirm before deleting branches**
   - Show which commits will be lost
   - Verify no unpushed work exists
   - Example: `git branch -d <branch>` (protected by non-force delete)

3. **Create new commits rather than amending**
   - Avoid `git commit --amend` on shared branches
   - Prevents history rewriting issues in collaborative work

4. **Always show diffs before committing**
   - Run `git diff` before `git commit`
   - Review staged changes with `git diff --cached`

5. **Pull before pushing**
   - Always `git pull origin main` before pushing
   - Prevents rejected pushes due to conflicts

6. **Verify branch protection rules**
   - Check if branch requires PR reviews before merge
   - Confirm status checks pass before merging

## Works Well With

- **python-toolsmith** — Git-tracked Python projects
- **postgres-advanced** — Database schema migrations via git
- **mission-control** — Linking issues to projects
- **workflow-orchestrator** — Automating CI/CD with git triggers

## Error Handling

### Merge Conflicts

```bash
# If merge fails due to conflicts:
git status  # See conflicted files
# Edit files manually to resolve
git add <resolved-file>
git commit -m "chore: resolve merge conflict"
git push origin feature/branch
```

### Authentication Failures

```bash
# Re-authenticate
gh auth login

# Or use SSH (recommended)
gh auth login --with-token < ~/.ssh/github_token
git remote set-url origin git@github.com:owner/repo.git
```

### Push Rejected (Branch Out of Date)

```bash
# Pull latest from remote
git pull origin main

# Resolve any conflicts, then push again
git push origin feature/branch
```

### Detached HEAD State

```bash
# You're not on a branch
# Return to a branch
git checkout -b recovery-branch

# Or checkout existing branch
git checkout main
```

### Accidentally Committed to Wrong Branch

```bash
# Undo last commit (keeps changes)
git reset HEAD~1

# Switch branch and reapply
git checkout -b correct-branch
git commit -m "feat: message"
```

## Verification

After operations, verify state:

```bash
# Check git status
git status

# Verify GitHub authentication
gh auth status

# Show current branch and recent commits
git log --oneline -5

# List all branches
git branch -a
```

## References

- **PR Workflow Details** → `references/pr-workflow.md`
- **Issue Management** → `references/issue-mgmt.md`
- **Release Management** → `references/release.md`
- [Git Documentation](https://git-scm.com/doc)
- [GitHub CLI Manual](https://cli.github.com/manual)
- [Conventional Commits](https://www.conventionalcommits.org)
- [Semantic Versioning](https://semver.org)
