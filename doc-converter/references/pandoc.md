# Pandoc Options and Template Usage

Deep dive into Pandoc configuration, command-line options, and custom templates.

## Basic Pandoc Commands

### Simple Conversion
```bash
# Markdown to HTML
pandoc input.md -o output.html

# Markdown to PDF
pandoc input.md -o output.pdf

# Auto-detect input format from extension
pandoc document.md -o document.pdf

# Specify input and output formats explicitly
pandoc -f markdown -t html input.md
```

## Common Options

### Output Options
```bash
# Standalone document (includes HTML structure)
pandoc input.md -s -o output.html

# Use a custom template
pandoc input.md --template=custom.html -o output.html

# Add CSS stylesheet
pandoc input.md -c style.css -o output.html

# Include metadata
pandoc input.md -M author="John Doe" -M date="2026-03-21" -o output.html
```

### PDF-Specific Options
```bash
# Specify PDF engine
pandoc input.md --pdf-engine=wkhtmltopdf -o output.pdf
pandoc input.md --pdf-engine=weasyprint -o output.pdf

# Set margins
pandoc input.md --margin-top=1in --margin-bottom=1in \
  --margin-left=0.75in --margin-right=0.75in -o output.pdf

# Page size
pandoc input.md --variable=papersize:A4 -o output.pdf

# Line spacing
pandoc input.md --variable=linestretch:1.5 -o output.pdf

# Print background colors
pandoc input.md --pdf-engine=wkhtmltopdf --print-background -o output.pdf
```

### Table of Contents
```bash
# Include TOC
pandoc input.md --toc -o output.html

# Specify TOC depth
pandoc input.md --toc --toc-depth=2 -o output.html

# Number sections automatically
pandoc input.md --number-sections -o output.html

# TOC with different title
pandoc input.md --toc --toc-title="Contents" -o output.html
```

### Markdown Processing Options
```bash
# Markdown flavor/extensions
pandoc -f markdown+strikethrough input.md -o output.html

# Preserve tabs
pandoc --preserve-tabs input.md -o output.html

# Tab width
pandoc --tab-width=4 input.md -o output.html

# Smart typography
pandoc --smart input.md -o output.html

# Enable math rendering
pandoc --mathjax input.md -o output.html
```

### HTML-Specific Options
```bash
# Standalone HTML with all resources embedded
pandoc input.md -s --embed-resources --standalone -o output.html

# HTML5 output
pandoc input.md -t html5 -o output.html

# Self-contained HTML (embed CSS, images)
pandoc input.md -s --self-contained -o output.html

# HTML with syntax highlighting for code
pandoc input.md --highlight-style=kate -o output.html
```

## Template Variables

Variables can be set and used in templates:

```bash
# Set single variable
pandoc -M author="John Doe" input.md -o output.html

# Set multiple variables
pandoc -M author="John Doe" -M date="2026-03-21" -M lang="en" \
  input.md -o output.html

# From YAML metadata in document
pandoc input.md -o output.html
```

## Templates

### Default Template Locations
```bash
# Find default templates
pandoc -D html5 > default.html
pandoc -D latex > default.latex
pandoc -D docx > reference.docx

# Get PDF template
pandoc -D latex > template.latex
```

### Custom HTML Template
```html
<!DOCTYPE html>
<html lang="$lang$">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width">
  <title>$title$</title>
  <style>
    body {
      font-family: Georgia, serif;
      max-width: 800px;
      margin: 0 auto;
      padding: 20px;
      line-height: 1.6;
    }
    h1, h2, h3 { color: #333; }
    code { background: #f4f4f4; padding: 2px 4px; }
  </style>
</head>
<body>
  <header>
    <h1>$title$</h1>
    $if(author)$<p class="author">By $author$</p>$endif$
    $if(date)$<p class="date">$date$</p>$endif$
  </header>

  $if(toc)$
  <nav>
    <h2>Contents</h2>
    $toc$
  </nav>
  $endif$

  <main>
    $body$
  </main>

  $if(include-after)$
  <footer>$include-after$</footer>
  $endif$
</body>
</html>
```

**Usage**:
```bash
pandoc input.md --template=custom.html \
  -M title="My Document" \
  -M author="Jane Smith" \
  -M date="2026-03-21" \
  -o output.html
```

### Custom LaTeX Template for PDF
```latex
\documentclass$if(fontsize)$[$fontsize$]$endif${book}

\usepackage[utf8]{inputenc}
\usepackage{geometry}
\geometry{margin=1in}

\usepackage{fancyhdr}
\pagestyle{fancy}
\lhead{$title$}
\rhead{\thepage}

\title{$title$}
\author{$author$}
\date{$date$}

\begin{document}

$if(title)$\maketitle$endif$

$if(toc)${
\tableofcontents
\newpage
}$endif$

$body$

\end{document}
```

**Usage**:
```bash
pandoc input.md --template=custom.latex \
  --pdf-engine=pdflatex \
  -M title="My Book" \
  -M author="Author Name" \
  -o output.pdf
```

## Real-World Examples

### Professional Report
```bash
pandoc report.md \
  --pdf-engine=wkhtmltopdf \
  --template=report-template.latex \
  --margin-top=1in \
  --margin-bottom=1in \
  --margin-left=0.75in \
  --margin-right=0.75in \
  --number-sections \
  --toc \
  --toc-depth=2 \
  -M title="2026 Annual Report" \
  -M author="Finance Department" \
  -M date="March 21, 2026" \
  -o annual_report.pdf
```

### Blog Post to HTML
```bash
pandoc blog-post.md \
  -s \
  --template=blog-template.html \
  -c styles.css \
  --highlight-style=kate \
  -M title="My Blog Post" \
  -M author="Blog Author" \
  -o blog-post.html
```

### Ebook (EPUB)
```bash
pandoc book-chapters/*.md \
  -o book.epub \
  --epub-metadata=metadata.xml \
  --epub-cover-image=cover.png \
  --toc \
  --number-sections
```

### Presentation (Reveal.js)
```bash
pandoc slides.md \
  -t revealjs \
  -s \
  -o slides.html \
  -V theme=black \
  -V transition=slide
```

### Multiple Files
```bash
# Combine multiple markdown files
pandoc chapter1.md chapter2.md chapter3.md \
  --toc \
  --number-sections \
  -o combined.pdf
```

## Metadata Blocks

### YAML Metadata (in document)
```markdown
---
title: My Document
author: John Doe
date: March 21, 2026
lang: en
abstract: |
  This document demonstrates
  YAML metadata.
---

# Heading 1

Content here...
```

### Access in Templates
```
Title: $title$
Author: $author$
Date: $date$
Language: $lang$
```

## Filters and Extensions

### Lua Filters
```bash
pandoc input.md \
  --lua-filter=my-filter.lua \
  -o output.html
```

### Markdown Extensions
```bash
# Enable extensions
pandoc -f markdown+strikethrough+superscript input.md \
  -o output.html

# Disable extensions
pandoc -f markdown-implicit_figures input.md \
  -o output.html
```

Available extensions:
- `+strikethrough` - ~~strikethrough~~
- `+subscript` - H~2~O
- `+superscript` - 2^nd^
- `+task_lists` - [x] Completed
- `+emoji` - :smile: renders as emoji
- `+table_captions` - Table captions
- `+fenced_code_blocks` - Code blocks with ``` ```

## Performance Tips

1. **Use simpler templates** for faster conversion
2. **Avoid embedding large resources** in HTML
3. **Process files in parallel** for batch jobs
4. **Cache templates** to avoid reloading
5. **Use appropriate PDF engine**:
   - wkhtmltopdf: Good for HTML, slower
   - weasyprint: Pure Python, moderate speed
   - pdflatex: Fast, but complex setup

## Troubleshooting

### UTF-8 Issues
```bash
# Ensure UTF-8 encoding
pandoc --from=utf-8 --to=html input.md -o output.html

# Check file encoding
file -i input.md

# Convert to UTF-8
iconv -f ISO-8859-1 -t UTF-8 input.md > input_utf8.md
```

### Missing Images
```bash
# Use absolute paths in templates/documents
# Or embed images as data URIs
pandoc --self-contained input.md -o output.html
```

### Font Issues in PDF
```bash
# List available fonts
fc-list

# Specify font in LaTeX
pandoc input.md \
  --variable=mainfont:"DejaVu Serif" \
  --variable=monofont:"DejaVu Sans Mono" \
  -o output.pdf
```

### Slow PDF Generation
```bash
# Use weasyprint instead of wkhtmltopdf
pandoc input.md --pdf-engine=weasyprint -o output.pdf

# Or pre-generate HTML and convert with wkhtmltopdf
pandoc input.md -o temp.html
wkhtmltopdf temp.html output.pdf
```

## Advanced: Custom Lua Filter

```lua
-- filter.lua - Remove all images
function Image(elem)
  return {}  -- Return empty, effectively removing the image
end

-- Or modify the image path
function Image(elem)
  elem.src = "/images/" .. elem.src
  return elem
end
```

**Usage**:
```bash
pandoc input.md --lua-filter=filter.lua -o output.html
```

## Resources

- [Pandoc Manual](https://pandoc.org/manual.html)
- [Pandoc Templates Documentation](https://pandoc.org/MANUAL.html#templates)
- [Markdown Syntax](https://pandoc.org/MANUAL.html#pandocs-markdown)
- [Default Templates](https://github.com/jgm/pandoc-templates)
