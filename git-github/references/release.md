# Release Management Guide

## Overview

Manage releases with semantic versioning, detailed changelogs, and GitHub Release pages. This guide covers version planning, changelog creation, tagging, and publishing.

## Semantic Versioning (SemVer)

Use format: `MAJOR.MINOR.PATCH[-PRERELEASE][+BUILD]`

### Version Increment Rules

| Change | Increment | Example |
|--------|-----------|---------|
| Breaking API changes | MAJOR | 1.0.0 → 2.0.0 |
| New backward-compatible feature | MINOR | 1.0.0 → 1.1.0 |
| Backward-compatible bug fix | PATCH | 1.0.0 → 1.0.1 |
| Pre-release (alpha, beta) | `-alpha`, `-beta` | 1.0.0-alpha.1 |
| Build metadata | `+build` | 1.0.0+20130313144700 |

### Examples

```
v1.0.0           # Initial release
v1.0.1           # Bug fix
v1.1.0           # New feature
v2.0.0           # Breaking changes
v2.0.0-alpha.1   # Alpha pre-release
v2.0.0-beta.2    # Beta release
```

## Release Planning

### Before Creating a Release

1. **Update Version Numbers**

```bash
# In version file (package.json, pyproject.toml, version.txt, etc.)
# Update: major.minor.patch

# Example for Node.js
npm version minor  # Automatically updates package.json and creates tag
```

2. **Update Changelog**

```bash
# Add section for new version at top
# CHANGELOG.md

## [1.1.0] - 2026-03-21

### Added
- Dark mode toggle in settings
- API endpoint for user preferences
- Documentation on theme customization

### Fixed
- Login timeout after 5 failed attempts
- Navigation menu collapse on mobile

### Changed
- Improved performance of list rendering
- Updated dependencies to latest versions

### Security
- Fixed XSS vulnerability in comment field
- Updated authentication to use stronger hashing

### Removed
- Deprecated `/v1/auth/old-endpoint` API
```

3. **Merge to Main**

```bash
# Create release PR
git checkout -b release/v1.1.0
# Update version and CHANGELOG.md
git add version.txt CHANGELOG.md package.json
git commit -m "chore: release version 1.1.0"
git push origin release/v1.1.0

# Open PR and merge
gh pr create --title "Release v1.1.0" --body "Release notes in CHANGELOG.md"
gh pr merge <pr-number> --merge
```

## Creating Releases

### Step 1: Tag the Release

```bash
# Annotated tag (recommended)
git tag -a v1.1.0 -m "Release version 1.1.0"

# Push tag to remote
git push origin v1.1.0

# Or push all tags
git push origin --tags
```

### Step 2: Create GitHub Release

```bash
# Create release from tag
gh release create v1.1.0 \
  --title "Version 1.1.0: Dark Mode & Performance" \
  --notes-file CHANGELOG.md \
  --latest

# With pre-release flag
gh release create v1.1.0-beta.1 \
  --title "Beta 1" \
  --prerelease
```

### Step 3: Publish Release Notes

Create detailed release notes:

```bash
gh release edit v1.1.0 --notes "
# Version 1.1.0 - Dark Mode & Performance

Released on 2026-03-21

## Features

### Dark Mode Support
Users can now choose between light, dark, or system theme. Toggle available in Settings > Appearance > Theme.

### Performance Improvements
- List rendering 40% faster with virtualization
- API response time reduced by 25%
- Bundle size reduced by 15% through code splitting

## Bug Fixes

- Fixed login button unresponsiveness on iOS Safari (#456)
- Resolved navigation collapse issue on mobile (#789)
- Fixed XSS vulnerability in comment field (#234)

## Breaking Changes

The deprecated \`/v1/auth/old-endpoint\` API has been removed. Use \`/v2/auth/token\` instead.

## Migration Guide

If you're upgrading from v1.0.x:
1. Update your app to use new auth endpoint
2. Clear browser cache to load new CSS/JS
3. No database changes required

## Downloads

- [Source code (zip)](https://github.com/org/repo/archive/v1.1.0.zip)
- [Source code (tar.gz)](https://github.com/org/repo/archive/v1.1.0.tar.gz)

## Contributors

Thanks to @alice, @bob, @charlie for contributions to this release.

## Known Issues

- Dark mode toggle may not persist on first refresh in Safari < 14
- See [GitHub Issues](https://github.com/org/repo/issues) for open issues
"
```

## Release Notes Format

### Changelog Structure

Follow [Keep a Changelog](https://keepachangelog.com/):

```markdown
# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- New features coming in next release

### Changed
- Modifications to existing features

## [1.1.0] - 2026-03-21

### Added
- Dark mode toggle
- API endpoint for preferences

### Fixed
- Login timeout issue
- Mobile navigation collapse

### Changed
- Improved list performance

### Removed
- Deprecated `/v1/auth/old-endpoint`

## [1.0.0] - 2026-01-15

### Added
- Initial release
- Core authentication
- API documentation
```

### Release Notes Sections

- **Added** — New features
- **Changed** — Changes to existing functionality
- **Deprecated** — Features to be removed soon
- **Removed** — Removed features
- **Fixed** — Bug fixes
- **Security** — Security fixes or disclosures

## Release Management Workflows

### Major Release (Breaking Changes)

```bash
# 1. Create release branch
git checkout -b release/v2.0.0

# 2. Update major version
npm version major

# 3. Update CHANGELOG.md with breaking changes clearly noted
# Include migration guide

# 4. Create PR
gh pr create --title "Release v2.0.0" --body "
## Breaking Changes
- Removed deprecated API endpoints
- Changed authentication format
- Updated database schema

## Migration Guide
See MIGRATION.md for upgrade instructions
"

# 5. Merge and tag
gh pr merge <pr-number>
git tag -a v2.0.0 -m "Major release v2.0.0 - Breaking changes"
git push origin v2.0.0

# 6. Create release
gh release create v2.0.0 --notes-file CHANGELOG.md --latest
```

### Minor Release (New Features)

```bash
# 1. Create feature releases on schedule
git checkout -b release/v1.2.0

# 2. Update minor version
npm version minor

# 3. Update CHANGELOG with new features

# 4. Merge and release
gh pr create --title "Release v1.2.0"
gh pr merge <pr-number>
git tag -a v1.2.0 -m "Feature release v1.2.0"
git push origin v1.2.0
gh release create v1.2.0 --notes-file CHANGELOG.md --latest
```

### Patch Release (Bug Fixes)

```bash
# 1. Quick hotfix to main
git checkout main
git pull origin main
git checkout -b hotfix/v1.1.1

# 2. Fix bug and update patch version
npm version patch

# 3. Merge directly (no PR for hotfix)
git push origin hotfix/v1.1.1
git checkout main && git pull
git merge --no-ff hotfix/v1.1.1
git tag -a v1.1.1 -m "Hotfix v1.1.1"
git push origin main v1.1.1

# 4. Create release
gh release create v1.1.1 --notes "
## Hotfix v1.1.1

Quick fix for critical bug in v1.1.0.

### Fixed
- Fixed critical API timeout issue affecting all users
"
```

### Pre-release (Alpha, Beta, RC)

```bash
# Alpha release
npm version prerelease --preid=alpha
git push origin v2.0.0-alpha.1
gh release create v2.0.0-alpha.1 \
  --title "v2.0.0 Alpha 1" \
  --prerelease \
  --notes "Early preview of v2.0.0 with breaking changes"

# Beta release
npm version prerelease --preid=beta
git push origin v2.0.0-beta.1
gh release create v2.0.0-beta.1 \
  --title "v2.0.0 Beta 1" \
  --prerelease

# Release candidate
npm version prerelease --preid=rc
git push origin v2.0.0-rc.1
gh release create v2.0.0-rc.1 \
  --title "v2.0.0 Release Candidate" \
  --prerelease
```

## Release Artifacts

### Attach Binaries or Archives

```bash
# Build artifacts
npm run build
tar -czf my-app-1.1.0.tar.gz dist/

# Upload to release
gh release upload v1.1.0 my-app-1.1.0.tar.gz

# Upload multiple files
gh release upload v1.1.0 \
  my-app-1.1.0.tar.gz \
  my-app-1.1.0.zip \
  checksums.txt
```

### Generate Checksums

```bash
# Create checksums file
sha256sum my-app-1.1.0.tar.gz > checksums.sha256
gpg --detach-sign checksums.sha256

# Upload with release
gh release upload v1.1.0 checksums.sha256
```

## Release Checklist

Before publishing a release:

- [ ] All tests passing (CI/CD green)
- [ ] Code reviewed and merged to main
- [ ] Version number updated
- [ ] CHANGELOG.md updated with all changes
- [ ] Migration guide written (if breaking changes)
- [ ] Documentation updated
- [ ] Release notes written
- [ ] Tag created with semantic version
- [ ] Artifacts built and checksums generated
- [ ] GitHub Release published with notes
- [ ] Announcement posted (Slack, email, blog)
- [ ] Dependencies updated in dependent projects

## Viewing Releases

```bash
# List all releases
gh release list

# View specific release
gh release view v1.1.0

# Download release asset
gh release download v1.1.0 --pattern "*.tar.gz"

# View release in browser
gh release view v1.1.0 --web
```

## Automating Releases

### Automatic Changelog Generation

Tool: [Conventional Commits Changelog](https://github.com/conventional-changelog/conventional-changelog)

```bash
# Install
npm install --save-dev conventional-changelog-cli

# Generate changelog
conventional-changelog -p angular -i CHANGELOG.md -s

# Then review and manually edit CHANGELOG.md
```

### GitHub Actions Release Workflow

File: `.github/workflows/release.yml`

```yaml
name: Release

on:
  push:
    tags:
      - 'v*'

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Create Release Notes
        run: |
          conventional-changelog -p angular -i CHANGELOG.md -s
      - name: Create Release
        run: |
          gh release create ${{ github.ref_name }} \
            --notes-file CHANGELOG.md \
            --latest
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

## Best Practices

1. **Semantic Versioning** — Follow SemVer strictly
2. **Changelog Management** — Keep detailed, up-to-date changelog
3. **Release Notes** — Include migration guides for breaking changes
4. **Testing** — Release from green CI/CD builds only
5. **Documentation** — Update API docs and guides
6. **Timing** — Release on predictable schedule when possible
7. **Communication** — Announce releases to users
8. **Artifact Management** — Sign and checksum binaries
9. **Tags** — Use annotated tags with descriptive messages
10. **Backporting** — Consider supporting multiple versions
