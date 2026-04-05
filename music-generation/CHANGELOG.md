# Changelog

## [1.0.0] - 2026-03-21

### Major Changes

- **Repositioned as router skill** — Primary purpose is helping users choose the right provider
- **Complete rewrite from scaffolding** — Original was mostly comments and templates
- **Standardized frontmatter** with proper metadata and tags
- **Removed all scaffolding** — No comments like "<!-- Provider: status -->"

### Added

- **Provider Comparison Matrix** — 8 providers with specs (quality, speed, cost, features)
- **Quick Decision Tree** — Flowchart-style guide to choosing a provider
- **Detailed Provider Profiles** for:
  - Suno (full songs with vocals)
  - Udio (high-fidelity arrangements)
  - Stable Audio (instrumentals, API, local open source)
  - MusicGen (local control, open source)
  - Mubert (royalty-free background music)
  - Soundraw (commercial professional music)
  - Replicate (quick testing)
  - Riffusion (image-to-music experimental)
- **Complete workflow examples:**
  - Full song creation with Suno
  - 10-minute video background with Stable Audio
  - Podcast intro with Mubert
  - Local generation with MusicGen
- **Comprehensive prompting guide** covering:
  - Prompt structure and formula
  - Genre keywords by type
  - Mood descriptors
  - Instrument specification tips
  - Tempo/BPM guidelines
  - Reference styles
  - Production qualities
  - Platform-specific tips
  - Common mistakes
  - Iteration strategy
  - Real-world examples by use case
- **Output Formats table** with use cases and specifications
- **Common Use Cases & Recommendations** table
- **Licensing & Commercial Use** detailed breakdown
- **Error Handling** table with troubleshooting
- **Works Well With** section linking related skills
- **Best Practices** (10 actionable tips)
- **Complete resource links** for all major providers

### Changed

- Expanded original 100-line document to comprehensive 800+ line guide
- Reorganized from scaffolding to production-ready documentation
- Added real examples and concrete code samples
- Clarified positioning as "decision router" skill
- Enhanced provider comparisons with actual capabilities

### Fixed

- Removed "Check provider files" comments (integrated content instead)
- Replaced "Current Setup", "Projects", "Preferences" placeholders
- Removed comments like "What they're creating" metadata sections
- Replaced incomplete Rules section with practical guidance

### Architecture Improvements

- Provider reference files (suno.md, udio.md, etc.) integrated into main SKILL.md
- Clear separation between decision-making and implementation
- Actionable workflows for each provider type
- Licensing clarity upfront to prevent compliance issues

---

## Provider Profiles Integrated

The following provider reference files are now integrated into the comprehensive SKILL.md:

- `suno.md` — Full song generation with vocals
- `udio.md` — High-fidelity professional quality
- `stable-audio.md` — Instrumentals and local options
- `musicgen.md` — Open source local generation
- `mubert.md` — Royalty-free background music
- `soundraw.md` — Commercial professional music
- `riffusion.md` — Image-to-music experimental
- `replicate.md` — Quick prototyping via Replicate
- `prompting.md` — Advanced prompting techniques

---

## Future Enhancements

- [ ] Interactive provider selector tool
- [ ] Cost calculator for different use cases
- [ ] Quality benchmark comparisons
- [ ] Voice cloning provider guide
- [ ] Music remixing and stem separation
- [ ] Live performance AI music tools
- [ ] Update pricing as provider models change
