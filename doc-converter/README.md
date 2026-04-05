# Document Converter Skill

Universal document format conversion using pandoc and Python libraries.

## Overview

Convert between 30+ document formats with quality preservation. Perfect for exporting documents, converting file types, batch processing, and format translation. Uses pandoc as the primary engine with Python libraries as intelligent fallbacks.

## Installation

```bash
# Install pandoc (primary engine)
# On macOS
brew install pandoc

# On Ubuntu/Debian
sudo apt-get install pandoc

# On Windows
choco install pandoc
# or download from https://github.com/jgm/pandoc/releases

# Install Python dependencies
pip install python-docx openpyxl weasyprint pillow
```

Verify installation:
```bash
pandoc --version
python3 -c "import docx; print('python-docx OK')"
```

## Quick Examples

### Convert Markdown to HTML
```python
from doc_converter import convert_document

result = convert_document(
    input_file="README.md",
    output_format="html",
    output_file="README.html"
)
print(f"Saved to: {result.output_path}")
```

### Convert Word Document to PDF
```python
result = convert_document(
    input_file="report.docx",
    output_format="pdf",
    output_file="report.pdf",
    preserve_formatting=True
)
```

### Convert CSV to JSON
```python
result = convert_document(
    input_file="data.csv",
    output_format="json",
    output_file="data.json"
)
```

### Batch Convert Multiple Files
```python
from doc_converter import batch_convert

files = ["doc1.md", "doc2.md", "doc3.md"]
results = batch_convert(
    input_files=files,
    output_format="html",
    output_dir="./html_output",
    parallel=True
)

for result in results:
    print(f"✓ {result.output_path}")
```

### Convert with Custom Options
```python
result = convert_document(
    input_file="article.md",
    output_format="pdf",
    options={
        "pdf-engine": "wkhtmltopdf",
        "margin": "1in",
        "font-size": "12pt",
        "include-toc": True,
        "number-sections": True
    }
)
```

## Supported Formats

### Document Formats
- **Markdown** (.md, .markdown)
- **HTML** (.html, .htm)
- **Microsoft Word** (.docx, .doc)
- **OpenDocument** (.odt)
- **PDF** (.pdf)
- **Rich Text Format** (.rtf)
- **LaTeX** (.tex)
- **EPUB** (.epub)

### Data Formats
- **CSV** (.csv)
- **JSON** (.json)
- **XML** (.xml)
- **YAML** (.yml, .yaml)
- **TOML** (.toml)
- **Excel** (.xlsx, .xls)

### Code Formats
- **Markdown with code** (.md)
- **reStructuredText** (.rst)
- **AsciiDoc** (.asciidoc)
- **Org-mode** (.org)

## Common Conversions

### Markdown Conversions
```python
# Markdown → HTML
convert_document("file.md", "html")

# Markdown → PDF (professional documents)
convert_document("file.md", "pdf", options={"include-toc": True})

# Markdown → DOCX (for editing in Word)
convert_document("file.md", "docx")

# Markdown → EPUB (for ereaders)
convert_document("file.md", "epub")
```

### Word Document Conversions
```python
# DOCX → PDF (preserve formatting)
convert_document("doc.docx", "pdf")

# DOCX → HTML (web publishing)
convert_document("doc.docx", "html")

# DOCX → Markdown (simplify)
convert_document("doc.docx", "markdown")
```

### Data Format Conversions
```python
# CSV → JSON (API consumption)
convert_document("data.csv", "json")

# CSV → XLSX (spreadsheet)
convert_document("data.csv", "xlsx")

# JSON → CSV (data export)
convert_document("api_response.json", "csv")

# JSON → XML (legacy system)
convert_document("data.json", "xml")
```

### Web-Related Conversions
```python
# HTML → Markdown (content extraction)
convert_document("webpage.html", "markdown", clean_output=True)

# HTML → PDF (save web pages)
convert_document("page.html", "pdf")

# Markdown → HTML (blog publishing)
convert_document("post.md", "html", template="blog_template.html")
```

## Configuration File

Create `converter_config.yaml`:

```yaml
doc_converter:
  # Primary conversion engine
  engine: pandoc

  # Fallback engines in order
  fallback_engines:
    - python-docx
    - weasyprint
    - reportlab

  # Format-specific options
  formats:
    pdf:
      engine: wkhtmltopdf      # or weasyprint
      margin-top: 1cm
      margin-bottom: 1cm
      margin-left: 1cm
      margin-right: 1cm
      font-size: 12pt
      line-height: 1.5

    html:
      standalone: true
      include-in-header: header.html
      css: styles.css
      email-safe: false

    docx:
      preserve-images: true
      preserve-formatting: true
      preserve-hyperlinks: true

    markdown:
      markdown-headings: atx    # or setext
      reference-links: true

    epub:
      epub-metadata: metadata.xml
      epub-stylesheet: style.css

  # Batch processing
  batch:
    parallel: true
    max_workers: 4
    progress_bar: true
    on_error: skip              # skip, stop, or continue

  # Performance
  performance:
    max_file_size: 100MB
    enable_caching: true
    cache_dir: .converter_cache
```

## Advanced Usage

### Custom Templates
```python
# Generate PDF with custom template
result = convert_document(
    input_file="report.md",
    output_format="pdf",
    template="corporate_template.tex",
    options={
        "variable": ["company=Acme Corp", "year=2026"]
    }
)
```

### Include Table of Contents
```python
result = convert_document(
    input_file="book.md",
    output_format="pdf",
    options={
        "toc": True,
        "toc-depth": 2
    }
)
```

### Batch Processing with Progress
```python
from doc_converter import batch_convert

files = ["doc1.md", "doc2.md", "doc3.md", ...]
results = batch_convert(
    input_files=files,
    output_format="pdf",
    output_dir="./pdfs",
    parallel=True,
    progress_callback=lambda done, total: print(f"{done}/{total}")
)
```

### Merge Multiple Documents
```python
from doc_converter import merge_documents

result = merge_documents(
    input_files=["intro.md", "chapter1.md", "chapter2.md"],
    output_file="book.pdf"
)
```

### Extract Text from PDF
```python
from doc_converter import extract_text

text = extract_text("document.pdf")
print(text)
```

## Performance Tips

1. **Use appropriate format**
   - CSV for tabular data (smallest, fastest)
   - JSON for structured data (flexible)
   - PDF for final distribution (no editing)

2. **Batch convert when possible**
   - Parallel processing is faster
   - Better resource utilization

3. **Cache results**
   - Enable caching for repeated conversions
   - Skip re-converting unchanged files

4. **Choose right engine**
   - pandoc: Most formats, excellent quality
   - python-docx: DOCX specific
   - weasyprint: PDF from HTML/CSS

## Error Handling

```python
from doc_converter import (
    ConversionError,
    UnsupportedFormatError,
    FileNotFoundError as DocFileError,
    InvalidOptionError
)

try:
    result = convert_document("input.xyz", "pdf")
except UnsupportedFormatError as e:
    print(f"Format not supported: {e}")
except ConversionError as e:
    print(f"Conversion failed: {e}")
except DocFileError:
    print("Input file not found")
except InvalidOptionError as e:
    print(f"Invalid option: {e}")
```

## Quality Settings

```python
# High quality (slower, larger file)
convert_document(
    "input.md",
    "pdf",
    quality="high",
    options={
        "pdf-engine": "wkhtmltopdf",
        "dpi": 300
    }
)

# Medium quality (balanced)
convert_document("input.md", "pdf", quality="medium")

# Low quality (fast, smaller file)
convert_document("input.md", "pdf", quality="low")
```

## Troubleshooting

**Q: PDF output has missing images**
A: Ensure images are accessible. Use absolute paths or embed images.

**Q: Word document formatting lost in conversion**
A: Some DOCX formatting doesn't convert. Use `preserve_formatting=True` when possible.

**Q: CSV to JSON loses data types**
A: Provide schema or use `type_detection=True` for automatic type inference.

**Q: HTML to Markdown has messy output**
A: Use `clean_output=True` to normalize HTML before conversion.

**Q: Pandoc command not found**
A: Ensure pandoc is installed and in system PATH. Run `pandoc --version` to verify.

## Integration Points

- **pdf-form-filler-skill**: Convert DOCX templates to PDF before filling
- **newsletter-skill**: Convert blog posts to email-safe HTML
- **in-depth-research-skill**: Export research in multiple formats
- **data-analysis-skill**: Export analysis results as JSON, CSV, XML

## References

- `references/format-matrix.md` — Detailed quality notes for each conversion
- `references/pandoc.md` — Pandoc options and templates
- `scripts/convert.sh` — Shell wrapper for command-line usage
- [Pandoc Manual](https://pandoc.org/manual.html)

## License

MIT - See LICENSE file
