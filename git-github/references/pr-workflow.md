# Pull Request Workflow Guide

## Overview

A pull request (PR) is a structured way to review code before merging it into the main branch. This guide covers the complete PR lifecycle: creation, review, approval, and merge.

## PR Lifecycle Stages

### 1. Create a PR

After pushing your feature branch, create a pull request:

```bash
gh pr create \
  --title "Brief description of changes" \
  --body "Detailed description with context" \
  --draft
```

**PR Title Guidelines:**
- Keep under 70 characters
- Use imperative mood: "Add feature" not "Added feature"
- Include ticket reference if applicable: "Fix #123: resolve login issue"

**PR Body Template:**
```markdown
## Description
Brief description of what this PR does.

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Related Issue
Closes #123

## How to Test
Steps to verify the changes work correctly.

## Checklist
- [ ] Code follows style guidelines
- [ ] Tests added or updated
- [ ] Documentation updated
- [ ] No new warnings generated
```

### 2. Draft vs. Ready for Review

**Draft PRs** signal work in progress:

```bash
# Create as draft
gh pr create --draft

# Remove draft status when ready
gh pr ready <pr-number>
```

Use drafts to:
- Share work early without requesting review
- Build up changes over time
- Track work without blocking reviewers

### 3. Request Reviewers

Ask specific team members to review:

```bash
# Add reviewers
gh pr edit <pr-number> --add-reviewer alice,bob,charlie

# View current reviewers
gh pr view <pr-number> --json reviewers
```

**Reviewer Selection:**
- Codebase owners (check CODEOWNERS file)
- Domain experts (backend/frontend/infra specialists)
- At least one peer reviewer for safety
- Mix of senior and junior developers when possible

### 4. Address Feedback

When reviewers request changes:

```bash
# View review comments
gh pr view <pr-number> --json reviews

# Make changes locally
git add .
git commit -m "chore: address review feedback"

# Push updates (no force push!)
git push origin feature/branch

# Mark conversations as resolved in GitHub UI
# (or via gh api if scripting)
```

**Best Practices:**
- Push additional commits instead of amending
- Reply to each comment explaining the change
- Re-request review after pushing fixes: `gh pr edit <pr-number> --add-reviewer alice`

### 5. Approval

Once reviewers approve:

```bash
# Check approval status
gh pr view <pr-number> --json reviews,statusCheckRollup

# View approval summary
gh pr view <pr-number>
```

Wait for:
- ✅ All required reviewers approve
- ✅ CI/CD checks pass (GitHub Actions, etc.)
- ✅ Conflicts resolved (if main was updated)

### 6. Merge Strategy

Choose how to integrate changes:

#### Merge Commit (Preserves Full History)
```bash
gh pr merge <pr-number> --merge
```
Result: All commits from branch are preserved
```
* Merge pull request #456 from alice/feature/dark-mode
|\
| * feat(ui): add dark mode toggle
| * chore(ui): update color variables
|/
* main branch continues
```

#### Squash Merge (Clean Linear History)
```bash
gh pr merge <pr-number> --squash
```
Result: All commits become one
```
* feat(ui): add dark mode toggle (squashed from 3 commits)
* main branch continues
```

Use squash for:
- Feature branches with many WIP commits
- Keeping main branch history clean
- Small features with multiple commits

#### Rebase Merge (Linear with Individual Commits)
```bash
gh pr merge <pr-number> --rebase
```
Result: Branch commits replayed on top of main
```
* feat(ui): add dark mode toggle
* chore(ui): update color variables
* main branch continues
```

Use rebase for:
- Maintaining clean linear history
- Preserving individual commits
- Large features needing granular history

### 7. Delete Branch After Merge

Clean up merged branches:

```bash
# GitHub automatically offers to delete branch after merge
# Or delete manually:
gh pr delete <pr-number>

# Or via git:
git push origin --delete feature/dark-mode
git branch -d feature/dark-mode
```

## Common PR Patterns

### Emergency Hotfix PR

For critical production fixes:

```bash
# Branch from main/master (not develop)
git checkout -b hotfix/critical-bug origin/main
git commit -m "fix(api): handle null pointer exception"

# Create PR with urgent label
gh pr create \
  --title "HOTFIX: Critical null pointer in API" \
  --body "Critical production issue affecting all users" \
  --add-label "hotfix,urgent"

# Request expedited review from on-call engineer
gh pr edit <pr-number> --add-reviewer on-call-engineer
```

### Large Feature PR (Split Across Multiple PRs)

Break large features into reviewable chunks:

```bash
# PR 1: Core functionality
git checkout -b feature/auth-refactor-core

# PR 2: Integration tests
git checkout -b feature/auth-refactor-tests

# PR 3: Documentation
git checkout -b feature/auth-refactor-docs
```

Then merge in order: core → tests → docs

### Work-in-Progress PR

For early feedback without formal review:

```bash
# Create PR in draft
gh pr create --draft --title "WIP: Investigating performance issue"

# Get informal feedback via comments
# Publish formal PR when ready
gh pr ready <pr-number>
gh pr edit <pr-number> --add-reviewer team
```

## Code Review Checklist for Reviewers

As a reviewer, check:

- [ ] **Code Quality** — Follows style guide, no obvious bugs
- [ ] **Testing** — Adequate tests added/updated
- [ ] **Documentation** — Code comments and docs updated
- [ ] **Performance** — No obvious performance regressions
- [ ] **Security** — No new security vulnerabilities
- [ ] **Backward Compatibility** — Breaking changes documented
- [ ] **Scope** — Changes match PR description (no scope creep)

**Reviewer Approval Pattern:**
```bash
# View code
gh pr view <pr-number>

# Request changes (blocks merge)
gh pr review <pr-number> --request-changes

# Comment (doesn't block)
gh pr review <pr-number> --comment

# Approve
gh pr review <pr-number> --approve
```

## PR Conflict Resolution

When main branch changes and creates conflicts:

```bash
# Update local main
git checkout main
git pull origin main

# Rebase feature branch
git checkout feature/branch
git rebase main

# Resolve conflicts in editor
git status  # Shows conflicted files

# After resolving:
git add <resolved-file>
git rebase --continue

# Force push (safe with rebase)
git push origin feature/branch --force-with-lease
```

Alternative: Merge approach:

```bash
git checkout feature/branch
git merge main
# Resolve conflicts
git add .
git commit -m "chore: merge main into feature branch"
git push origin feature/branch
```

## Troubleshooting

### PR Shows "Out of Date" Despite Recent Push

```bash
# Force refresh in GitHub
git push origin feature/branch --force-with-lease
```

### Cannot Merge Due to Branch Protection Rules

Check:
```bash
# Verify all checks pass
gh pr view <pr-number> --json statusCheckRollup

# Verify required reviewers approved
gh pr view <pr-number> --json reviews
```

### Accidentally Merged to Wrong Branch

```bash
# Revert the merge commit
git revert -m 1 <merge-commit-sha>
git push origin main

# Cherry-pick to correct branch
git checkout correct-branch
git cherry-pick <original-commit-sha>
```

## Best Practices

1. **Keep PRs Focused** — One feature or fix per PR
2. **Review Your Own Code First** — Check diffs before requesting review
3. **Respond Promptly to Feedback** — Don't leave reviewers hanging
4. **Test Before Opening** — Run tests locally
5. **Use Drafts for Early Feedback** — Don't rush to formal review
6. **Write Descriptive Titles** — Help future maintainers
7. **Link Related Issues** — Use "Closes #123" in PR body
8. **Squash Commits if Needed** — Clean history before merge
