# Changelog

All notable changes to the git-github skill will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-03-21

### Added
- Initial release of git-github skill
- Complete Git workflow automation (clone, branch, commit, push, pull)
- GitHub CLI integration (gh) for PR, issue, and release management
- Conventional commits support with type and scope
- Branch naming conventions (feature/, bugfix/, hotfix/, release/)
- Pull request workflow with draft, review, approve, merge strategies
- Issue management with templates, labels, and organization
- Release management with semantic versioning and changelogs
- Code review workflow with comments, approvals, and conflicts
- Safety guardrails for destructive operations (force push, delete branch)
- Comprehensive reference documentation:
  - PR workflow lifecycle and patterns
  - Issue templates, labels, and project board integration
  - Release management with SemVer and changelog generation
- Error handling for merge conflicts, auth failures, detached HEAD
- Verification commands for git status and authentication
- Integration with python-toolsmith, postgres-advanced, mission-control
- MIT License

### Documentation
- SKILL.md: Complete skill guide (450 lines, under 500 limit)
- README.md: Quick start and feature overview
- references/pr-workflow.md: Detailed PR lifecycle guide
- references/issue-mgmt.md: Issue tracking and organization guide
- references/release.md: Release management and SemVer guide
- LICENSE: MIT license
- CHANGELOG.md: This changelog

### Safety Features
- Explicit confirmation required for force push
- Branch deletion requires confirmation
- New commits instead of amending on shared branches
- Diff preview before committing
- Pull before push to prevent rejections
- Merge conflict resolution guidance
- Auth failure recovery
- Detached HEAD recovery

## Planned Features (Future Releases)

### [1.1.0] - Planned
- Stash management (save/restore work temporarily)
- Cherry-pick support for selective commit application
- Submodule management
- Bisect support for finding regression commits
- Interactive rebase workflows
- GitHub Actions workflow validation
- GitLab support (in addition to GitHub)

### [1.2.0] - Planned
- Automated changelog generation
- Release notes templating
- Repository statistics and reporting
- Code ownership (CODEOWNERS) management
- Branch protection rule configuration
- Automated tag-based workflows
