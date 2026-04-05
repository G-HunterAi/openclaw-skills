# Document Format Conversion Matrix

Comprehensive guide to all supported format conversions with quality notes.

## Quick Reference Matrix

| FROM↓ TO→ | HTML | PDF | DOCX | MD | JSON | CSV | XML |
|-----------|------|-----|------|----|----|-----|-----|
| **Markdown** | ★★★★★ | ★★★★★ | ★★★☆☆ | - | ★★☆☆☆ | ★★☆☆☆ | ★★☆☆☆ |
| **HTML** | - | ★★★★☆ | ★★☆☆☆ | ★★★☆☆ | ★★☆☆☆ | ★★☆☆☆ | ★★★☆☆ |
| **DOCX** | ★★★★☆ | ★★★★★ | - | ★★★☆☆ | ★☆☆☆☆ | ★☆☆☆☆ | ★☆☆☆☆ |
| **PDF** | ★★☆☆☆ | - | ★★☆☆☆ | ★★☆☆☆ | ★☆☆☆☆ | ★☆☆☆☆ | ★☆☆☆☆ |
| **CSV** | ★★★☆☆ | ★★★☆☆ | ★★★☆☆ | ★★☆☆☆ | ★★★★★ | - | ★★★☆☆ |
| **JSON** | ★★★☆☆ | ★★★☆☆ | ★★☆☆☆ | ★★☆☆☆ | - | ★★★★☆ | ★★★★☆ |
| **XML** | ★★★☆☆ | ★★★☆☆ | ★★☆☆☆ | ★★☆☆☆ | ★★★★☆ | ★★★☆☆ | - |

★ = Quality rating (★★★★★ = Excellent, ★☆☆☆☆ = Poor)

---

## Document to Document

### Markdown → HTML
**Quality**: ★★★★★ Excellent
**Speed**: <500ms
**Best For**: Web publishing, email, blogs

**Advantages**:
- Perfect preservation of structure
- Code blocks rendered with syntax highlighting
- Tables convert perfectly
- Links maintained

**Command**:
```bash
pandoc input.md -o output.html
```

**Example**:
```markdown
# Heading 1
This is **bold** and *italic*.

- List item 1
- List item 2

[Link](https://example.com)
```
→ Perfect HTML output with proper tags

---

### Markdown → PDF
**Quality**: ★★★★★ Excellent
**Speed**: 1-2 seconds
**Best For**: Reports, documents, ebooks

**Advantages**:
- Professional PDF output
- Automatic table of contents
- Page numbering and styling
- Works with LaTeX templates

**Options**:
```bash
pandoc input.md -o output.pdf \
  --pdf-engine=wkhtmltopdf \
  --toc \
  --number-sections \
  --margin-top=1in
```

---

### Markdown → DOCX
**Quality**: ★★★☆☆ Good
**Speed**: <500ms
**Best For**: Editing in Word, sharing for review

**Limitations**:
- Some Markdown features don't map to Word
- Complex formatting may be simplified
- Images must be referenced

**Options**:
```bash
pandoc input.md -o output.docx \
  --preserve-tabs
```

---

### HTML → PDF
**Quality**: ★★★★☆ Good
**Speed**: 2-5 seconds
**Best For**: Saving web pages, email archives

**Challenges**:
- JavaScript not executed (use static HTML)
- External stylesheets must be available
- Dynamic content won't render

**Options**:
```bash
pandoc input.html -o output.pdf \
  --pdf-engine=wkhtmltopdf \
  --margin-top=1in
```

---

### DOCX → PDF
**Quality**: ★★★★★ Excellent
**Speed**: 1-3 seconds
**Best For**: Finalizing documents, distribution

**Advantages**:
- Perfect formatting preservation
- Images embedded properly
- Headers, footers, page breaks maintained

**Implementation**:
```python
from doc_converter import convert_document
convert_document("document.docx", "pdf")
```

---

### DOCX → HTML
**Quality**: ★★★★☆ Good
**Speed**: <500ms
**Best For**: Web publishing, content migration

**Preserves**:
- Text formatting (bold, italic, underline)
- Lists and numbering
- Tables and images
- Hyperlinks

---

### DOCX → Markdown
**Quality**: ★★★☆☆ Good
**Speed**: <500ms
**Best For**: Version control, simplification

**Trade-offs**:
- Complex formatting lost
- Some styling won't convert
- Text content preserved

---

### PDF → Markdown
**Quality**: ★★☆☆☆ Fair
**Speed**: 3-10 seconds (slower with OCR)
**Best For**: Extracting text, content recovery

**Challenges**:
- Requires OCR if scanned
- Layout information lost
- Images not extracted

**Usage**:
```bash
pdftotext document.pdf document.txt
# Then convert text to markdown
```

---

## Data Format Conversions

### CSV → JSON
**Quality**: ★★★★★ Excellent
**Speed**: <200ms
**Best For**: API data, structured consumption

**Process**:
1. Read CSV with headers
2. Create JSON array of objects
3. Automatic type detection

**Example**:
```csv
name,age,city
John,30,NYC
Jane,28,LA
```
→
```json
[
  {"name": "John", "age": 30, "city": "NYC"},
  {"name": "Jane", "age": 28, "city": "LA"}
]
```

---

### CSV → XML
**Quality**: ★★★☆☆ Good
**Speed**: <300ms
**Best For**: Legacy systems, data exchange

**Structure**:
```xml
<root>
  <row>
    <name>John</name>
    <age>30</age>
    <city>NYC</city>
  </row>
</root>
```

---

### CSV → XLSX
**Quality**: ★★★★★ Excellent
**Speed**: <300ms
**Best For**: Spreadsheet editing, Office integration

**Advantages**:
- Full Excel compatibility
- Type preservation
- Formulas supported
- Styling possible

---

### JSON → CSV
**Quality**: ★★★★☆ Good
**Speed**: <200ms
**Best For**: Data export, analysis

**Limitations**:
- Nested objects flattened with dot notation
- Arrays become comma-separated or repeated rows

**Example**:
```json
[
  {"id": 1, "user": {"name": "John"}},
  {"id": 2, "user": {"name": "Jane"}}
]
```
→
```csv
id,user.name
1,John
2,Jane
```

---

### JSON → XML
**Quality**: ★★★★☆ Good
**Speed**: <200ms
**Best For**: System integration, legacy APIs

**Mapping**:
- Objects → XML elements
- Arrays → repeated elements
- Primitives → element text

---

### XML → JSON
**Quality**: ★★★★☆ Good
**Speed**: <200ms
**Best For**: Modern API consumption

**Conversion**:
```xml
<root>
  <person>
    <name>John</name>
    <age>30</age>
  </person>
</root>
```
→
```json
{
  "root": {
    "person": {
      "name": "John",
      "age": "30"
    }
  }
}
```

---

## Format-Specific Notes

### PDF Considerations
**Cannot convert FROM PDF to other formats easily**:
- Requires OCR for scanned documents
- Layout information is lost
- Text extraction may be garbled
- Images are embedded, not referenced

**Solution**: If possible, keep original source format instead of PDF.

---

### Excel Considerations
**XLSX → CSV**:
- Only first sheet converted
- All formatting lost
- Formulas become values
- Merged cells split

**CSV → XLSX**:
- Good type detection
- Headers in first row
- Can apply styling

---

### HTML Considerations
**Best Practices**:
- Use semantic HTML (proper tags)
- Include CSS in `<style>` tag for PDF
- Self-close tags properly
- Avoid inline JavaScript (won't execute)

**Image Handling**:
- Use absolute URLs or embed data URIs
- Relative paths may break in PDF

---

## Quality Ratings Explained

**★★★★★ Excellent**:
- Complete information preservation
- No data loss
- Formatting maintained
- Suitable for archival or final publishing

**★★★★☆ Good**:
- Minor formatting changes
- All content preserved
- Suitable for distribution
- May require minor cleanup

**★★★☆☆ Acceptable**:
- Some formatting lost
- Content structure preserved
- Suitable for intermediate use
- May need manual review

**★★☆☆☆ Fair**:
- Significant formatting loss
- Requires cleanup
- Content may need reorganization
- Use as fallback only

**★☆☆☆☆ Poor**:
- Major data loss possible
- Manual intervention required
- Use only if no alternative
- Not recommended

---

## Conversion Recommendations by Use Case

### Publishing a Blog Post
1. **Source**: Markdown (.md)
2. **Web**: MD → HTML
3. **PDF**: MD → PDF
4. **Email**: MD → HTML (with email-safe CSS)

### Data Analysis Workflow
1. **Input**: CSV or Excel
2. **Analysis**: CSV → JSON (for Python/JavaScript)
3. **Output**: JSON → CSV (results)
4. **Reporting**: CSV → PDF (dashboard export)

### Document Management
1. **Source**: DOCX (editable)
2. **Archive**: DOCX → PDF (unchangeable)
3. **Web**: DOCX → HTML (publication)
4. **Markdown**: DOCX → MD (version control)

### API Integration
1. **External API**: JSON input
2. **Database**: JSON → CSV (import)
3. **Report**: Data → PDF (export)
4. **Legacy System**: JSON → XML (integration)

### ebook Publishing
1. **Source**: Markdown (.md)
2. **EPUB**: MD → EPUB (ereader)
3. **PDF**: MD → PDF (print)
4. **HTML**: MD → HTML (web)

---

## Performance Optimization Tips

1. **Batch similar conversions** (same engine)
2. **Use appropriate format** for your use case
3. **Cache intermediate results** to avoid re-converting
4. **Choose quality level** based on needs:
   - High quality = slower, larger files
   - Low quality = faster, smaller files
5. **Parallel processing** for multiple files
6. **Use native formats** when possible (avoid intermediate conversions)

---

## Troubleshooting Common Issues

### Images Lost in Conversion
- **Cause**: Relative paths not accessible
- **Solution**: Use absolute URLs or embed as data URIs

### Formatting Lost in PDF
- **Cause**: CSS not included or engine limitation
- **Solution**: Use `preserve_formatting=True` or different engine

### Data Type Issues in CSV↔JSON
- **Cause**: CSV is plain text, JSON has types
- **Solution**: Use schema file or `type_detection=True`

### Garbled Characters
- **Cause**: Encoding mismatch
- **Solution**: Ensure UTF-8 encoding on input files

### Very Slow Conversion
- **Cause**: Large file, complex content, or OCR
- **Solution**: Split file, simplify content, or skip OCR if possible
