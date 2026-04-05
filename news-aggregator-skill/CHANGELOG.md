# Changelog

## [1.0.0] - 2026-03-21

### Major Changes

- **Language made configurable** — Removed assumption of Simplified Chinese-only output
- **Internationalized** — English-first documentation with Chinese source support
- **Standardized frontmatter** with proper tags and metadata

### Added

- Comprehensive source comparison table with coverage by type
- "When to Use / When NOT to Use" section for clarity
- Prerequisites section covering Python requirements
- Detailed command reference with parameters
- Smart filtering & reporting section explaining:
  - Time window handling
  - GitHub Trending exception rules
  - Semantic filtering strategies
- Concurrent Python scraper highlighted as a core feature
- Deep content extraction explanation
- Advanced features section covering:
  - Concurrent fetching capabilities
  - Deep content extraction
  - Semantic filtering
- Error handling table with troubleshooting
- Output artifacts section with file naming conventions
- Works Well With section linking to related skills
- Multiple workflow examples (tech briefing, GitHub trends, finance watch)
- Links to all news sources

### Changed

- Reorganized documentation for English-first audience
- Expanded command examples with real use cases
- Clarified response guidelines with format templates
- Enhanced error handling explanations
- Added explicit "smart fill" algorithm documentation

### Fixed

- Removed Chinese-only assumptions in output
- Converted example responses to English (with option for Chinese)
- Improved command examples with full parameter usage
- Clarified concurrent Python scraper advantages

### Documentation Improvements

- Created English README (original was Chinese)
- Added "Quick Start" section
- Included "Common Workflows" examples
- Better command-line documentation
- Clearer output format specifications

---

## Feature Highlights

### Concurrent Python Scraper
The skill uses concurrent requests to fetch from multiple sources simultaneously, delivering ~120 items from all 8 sources in just 3-5 seconds while respecting rate limits.

### Deep Content Extraction
With the `--deep` flag, the aggregator downloads full article content, enabling comprehensive analysis beyond headlines and snippets.

### Smart Filtering
Automatic keyword expansion and time-window intelligent filling ensures you get relevant, high-value content even when specific queries would return sparse results.

---

## Future Enhancements

- [ ] API for programmatic access
- [ ] Email newsletter generation
- [ ] Topic classification (auto-tagging)
- [ ] Sentiment analysis
- [ ] Custom source additions
- [ ] Alert system for breaking news
- [ ] Historical trend analysis
