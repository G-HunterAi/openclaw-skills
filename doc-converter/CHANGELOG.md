# Changelog

All notable changes to the Document Converter skill are documented here.

## [1.0.0] - 2026-03-21

### Added
- Initial release of Document Converter skill
- Universal document format conversion:
  - Document formats: Markdown, HTML, DOCX, OASIS, PDF, RTF, LaTeX, EPUB
  - Data formats: CSV, JSON, XML, YAML, TOML, Excel
  - Code formats: RST, AsciiDoc, Org-mode
- Pandoc as primary conversion engine
- Python library fallbacks (python-docx, weasyprint, reportlab)
- Smart format detection from file extensions
- Quality preservation options:
  - Formatting preservation (bold, italics, headers, lists)
  - Image handling and embedding
  - Metadata and properties conservation
  - Layout and style options for PDF
- Batch conversion with parallel processing
- Progress tracking for batch operations
- Custom template support (Pandoc templates, LaTeX)
- Advanced options per format pair
- Quality presets (high, medium, low)
- Table of Contents generation
- Section numbering
- Configuration management via YAML
- Error handling with specific error types
- Caching to avoid re-converting unchanged files
- Support for:
  - PDF generation with multiple engines (wkhtmltopdf, weasyprint)
  - Table of contents and navigation
  - Metadata preservation
  - Style and CSS handling
  - Image embedding and references
- Full documentation with 30+ real examples
- MIT license

### Technical Implementation
- Python-based core
- Pandoc subprocess integration
- Async batch processing
- Intelligent fallback engine selection
- Format compatibility matrix
- Comprehensive error recovery

### Documentation
- SKILL.md with quick start and use cases
- README.md with installation and examples
- references/format-matrix.md for all supported conversions
- references/pandoc.md for pandoc options and templates
- scripts/convert.sh for command-line wrapper

## Planned Features (Future Releases)

### [1.1.0] - Planned
- Web-based converter UI
- Drag-and-drop file upload
- Real-time conversion preview
- Advanced CSS styling for PDF output
- Watermark support

### [1.2.0] - Planned
- API endpoint wrapper (Flask/FastAPI)
- WebAssembly-based conversion (browser)
- Streaming large file conversion
- Resume interrupted conversions
- Conversion history and caching dashboard

### [1.3.0] - Planned
- Cloud storage integration (S3, GCS, Azure)
- Advanced OCR for PDF text extraction
- Batch scheduling and automation
- Performance metrics and analytics
- Custom plugin support

---

## Support

For bug reports and feature requests, please refer to the main project documentation.
