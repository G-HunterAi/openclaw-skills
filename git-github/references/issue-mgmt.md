# GitHub Issues Management Guide

## Overview

GitHub Issues track bugs, features, discussions, and tasks. This guide covers creating, labeling, organizing, and closing issues effectively.

## Issue Types and Templates

### Bug Report Template

Create a standardized bug report:

```bash
gh issue create \
  --title "Login button unresponsive on iOS Safari" \
  --body "
## Description
The login button doesn't respond to taps on iOS Safari after 5 failed attempts.

## Steps to Reproduce
1. Open app on iOS Safari
2. Attempt login 5 times with wrong password
3. Try to click login button again
4. Button does not respond to any taps

## Expected Behavior
Login button should remain functional regardless of previous attempts.

## Actual Behavior
Button becomes unresponsive until page is refreshed.

## Environment
- Device: iPhone 14 Pro
- OS: iOS 16.4
- Browser: Safari
- App Version: 2.5.3

## Additional Context
This may be related to rate limiting or error handling logic.
" \
  --label "bug,ios,high-priority"
```

### Feature Request Template

```bash
gh issue create \
  --title "Add dark mode toggle to settings" \
  --body "
## Description
Users should be able to toggle between light and dark color schemes in application settings.

## Motivation
Dark mode reduces eye strain for evening users and is expected in modern applications.

## Proposed Solution
Add a toggle in Settings > Appearance > Theme with options:
- Light (default)
- Dark
- System (follow OS preference)

## Alternatives Considered
- Only dark mode (rejected: some users prefer light)
- Auto-switch by time (rejected: less control for users)

## Acceptance Criteria
- [ ] Toggle visible in Settings > Appearance
- [ ] Preference persists across sessions
- [ ] All UI components support dark mode
- [ ] Works on mobile and desktop
" \
  --label "enhancement,ui"
```

### Documentation Issue Template

```bash
gh issue create \
  --title "Document API authentication flow" \
  --body "
## What's Missing?
The authentication section of the API docs doesn't explain OAuth 2.0 flow for third-party apps.

## Who Needs This?
Developers integrating with our API, especially those building third-party apps.

## Suggested Documentation
- OAuth 2.0 overview and flow diagram
- Authorization code grant example
- Token refresh logic
- Error handling for expired tokens
" \
  --label "documentation"
```

## Issue Labels

Organize issues with consistent labels:

```bash
# View available labels
gh label list

# Create new labels (if needed)
gh label create "bug" --description "Something is broken"
gh label create "enhancement" --description "New feature or request"
gh label create "documentation" --description "Improvements or additions to documentation"
gh label create "good-first-issue" --description "Good for newcomers"
gh label create "help-wanted" --description "Extra attention is needed"
gh label create "high-priority" --description "Must fix soon"
gh label create "wontfix" --description "Will not be implemented"
gh label create "duplicate" --description "Issue already exists"
gh label create "ios" --description "iOS platform"
gh label create "api" --description "Backend/API related"
gh label create "ui" --description "Frontend/UI related"
```

**Label Categories:**

| Category | Labels |
|----------|--------|
| **Type** | bug, enhancement, documentation, question, discussion |
| **Priority** | critical, high-priority, medium, low |
| **Status** | in-progress, blocked, on-hold, ready, verified |
| **Platform** | ios, android, web, desktop |
| **Area** | api, ui, database, infra, auth |
| **Effort** | small, medium, large, epic |
| **Community** | good-first-issue, help-wanted |

## Assigning and Organizing Issues

### Assign to Developers

```bash
# Assign to yourself
gh issue edit <issue-number> --add-assignee @me

# Assign to specific person
gh issue edit <issue-number> --add-assignee alice,bob

# Unassign
gh issue edit <issue-number> --remove-assignee alice
```

### Set Milestones (Releases)

Link issues to specific versions:

```bash
# View milestones
gh api repos/{owner}/{repo}/milestones

# Create milestone
gh api repos/{owner}/{repo}/milestones \
  -f title='v2.0' \
  -f description='Major release with new features' \
  -f due_on='2026-06-30T23:59:59Z'

# Add issue to milestone
gh issue edit <issue-number> --milestone "v2.0"
```

### Project Boards

Organize issues into Kanban boards:

```bash
# View projects
gh project list

# Add issue to project
gh api graphql -f query='
  mutation {
    addProjectV2ItemById(input:{projectId:"$PROJECT_ID",contentId:"$ISSUE_ID"}) {
      item { id }
    }
  }
'
```

## Viewing and Filtering Issues

### List Issues

```bash
# All open issues
gh issue list

# Assigned to you
gh issue list --assignee @me

# Created by you
gh issue list --author @me

# By label
gh issue list --label "bug"

# By state
gh issue list --state open
gh issue list --state closed

# Combine filters
gh issue list --state open --label "bug,high-priority" --assignee @me

# Search by title
gh issue list --search "login button"
```

### View Issue Details

```bash
# Full issue view
gh issue view <issue-number>

# With comments
gh issue view <issue-number> --comments

# JSON format for scripting
gh issue view <issue-number> --json title,body,labels,assignees
```

## Issue Workflow States

### Open (Unstarted)

Issue created, waiting for work to begin:

```bash
# Create and immediately add to in-progress
gh issue create --title "Fix bug" --label "bug,in-progress"
gh issue edit <issue-number> --add-assignee @me
```

### In Progress

Work actively underway:

```bash
# Create branch linked to issue
git checkout -b feature/#123-fix-login-bug

# Commit references issue
git commit -m "fix(auth): resolve login button issue #123"

# Push and create PR
gh pr create --head feature/#123-fix-login-bug
```

### In Review

PR submitted, awaiting code review:

```bash
# Reviewers check and approve
gh pr review <pr-number> --approve
```

### Closed (Resolved)

Issue resolved and merged:

```bash
# Close issue via PR merge
gh pr merge <pr-number>

# Or close manually
gh issue close <issue-number>

# Close as duplicate
gh issue close <issue-number> --reason "duplicate"
```

## Linking Issues and PRs

### Reference Issues in Commits

Automatically close issues when merging:

```bash
# Commit message
git commit -m "fix: resolve login timeout issue

Closes #456
Fixes #789"

# When PR is merged, issues #456 and #789 auto-close
```

**Keywords to auto-close:**
- Closes #123
- Fixes #123
- Resolves #123
- Closed #123
- Fixed #123
- Resolved #123

### Link Issue to PR

```bash
# Add issue link to PR body
gh pr edit <pr-number> --body "
Fixes #456

## Changes
- Updated auth logic
- Added tests
"
```

## Issue Templates and Automation

### Create Issue Templates

Store templates in `.github/ISSUE_TEMPLATE/` directory:

**`.github/ISSUE_TEMPLATE/bug_report.md`:**
```markdown
---
name: Bug Report
about: Report a bug to help us improve
labels: bug
---

## Description
...

## Steps to Reproduce
...

## Expected Behavior
...

## Actual Behavior
...
```

**`.github/ISSUE_TEMPLATE/feature_request.md`:**
```markdown
---
name: Feature Request
about: Suggest a new feature
labels: enhancement
---

## Description
...

## Motivation
...

## Proposed Solution
...
```

### Configure CODEOWNERS

File: `.github/CODEOWNERS`

```
# Global owner
* @alice

# Specific paths
/src/api/ @bob @charlie
/src/ui/ @diana
/docs/ @eve

# Database migrations
/migrations/ @postgres-expert
```

Automatically request reviews from code owners when PR touches their areas.

## Issue Lifecycle Automation

### Close Issues by Label

Create a workflow script:

```bash
#!/bin/bash
# Close issues marked as "wontfix" or "duplicate"

gh issue list --state open --label "wontfix" --json number | jq -r '.[] | .number' | while read issue; do
  gh issue close "$issue" --reason "not-planned"
done
```

### Create Weekly Digest

List issues needing attention:

```bash
# High-priority, unassigned issues
gh issue list \
  --state open \
  --label "high-priority" \
  --search "assignee:@me" \
  --json number,title,labels \
  --template '{{range .}}{{.number}}: {{.title}} ({{.labels}}){{"\n"}}{{end}}'
```

## Troubleshooting

### Issue Won't Close with Commit Message

Ensure:
1. Keyword is in commit message: "Closes #123"
2. PR is merged to default branch (usually main)
3. Issue is in the same repository (not cross-repo)

```bash
# Manual close if auto-close fails
gh issue close <issue-number>
```

### Duplicate Issues

When finding duplicates:

```bash
# Link to original
gh issue comment <duplicate-issue> "Duplicate of #456"

# Close as duplicate
gh issue close <duplicate-issue> --reason "duplicate"
```

### Stale Issues

Archive old, unresolved issues:

```bash
# Lock old issue to prevent further comments
gh api repos/{owner}/{repo}/issues/<issue-number>/lock \
  -X PUT \
  -f locked=true \
  -f active_lock_reason=resolved
```

## Best Practices

1. **Clear Titles** — Use descriptive, searchable titles
2. **Detailed Descriptions** — Include context and steps to reproduce
3. **Apply Labels Immediately** — Makes filtering easier
4. **Link Related Issues** — Create context and prevent duplicates
5. **Assign Clearly** — One primary assignee per issue
6. **Update Status** — Keep issue status current
7. **Close Resolved Issues** — Don't leave closed PRs with open issues
8. **Use Milestones** — Organize work into releases
9. **Review Regularly** — Weekly review of open issues
10. **Search Before Creating** — Avoid duplicate issues
