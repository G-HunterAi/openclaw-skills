# Changelog

All notable changes to the PDF Form Filler skill are documented in this file.

## [1.0.0] - 2026-03-21

### Added
- Initial release of PDF Form Filler skill
- Support for text fields, checkboxes, radio buttons, and dropdown fields
- Field discovery API (`list_pdf_fields()`)
- Form filling API (`fill_pdf_form()`)
- Comprehensive examples: basic fill, partial fill, dynamic detection, batch processing, CSV import
- When to Use / When NOT to Use section
- Prerequisites and installation instructions
- Troubleshooting guide covering common issues:
  - Checkboxes not rendering visually
  - Field names not found
  - Text appearing cut off
  - Permission issues
- API reference documentation
- Support for all platforms (macOS, Linux, Windows)
- Pure Python implementation using pdfrw

### Features
- Populate text fields with any string value
- Set checkboxes to checked/unchecked
- Support for radio buttons
- Support for dropdown selections
- Partial form filling (leave some fields blank)
- Batch processing of multiple PDFs
- CSV/database integration examples
- Field name discovery before filling
- Preserves original PDF form structure and editability

### Documentation
- README.md with quick start and examples
- LICENSE file (MIT)
- CHANGELOG.md (this file)

## Future Enhancements

- Support for signature fields
- Dropdown field value validation
- Form validation before filling
- Output format conversion (e.g., filled PDF to HTML)
- Multi-language field name support
- Performance optimization for large batch operations
