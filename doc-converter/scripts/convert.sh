#!/bin/bash
# convert.sh - Universal document converter wrapper script
# Handles multiple file formats and provides convenient conversion options

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# Configuration
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

# Default values
QUALITY="medium"
PRESERVE_FORMATTING=true
INCLUDE_TOC=false
NUMBER_SECTIONS=false
PARALLEL=false
VERBOSE=false

# Help message
show_help() {
    cat << EOF
${BLUE}Universal Document Converter${NC}

${GREEN}Usage:${NC}
  $0 [options] INPUT_FILE OUTPUT_FORMAT [OUTPUT_FILE]

${GREEN}Examples:${NC}
  $0 document.md pdf                    # Converts document.md to document.pdf
  $0 report.md pdf report.pdf           # Explicit output filename
  $0 -q high data.csv json              # High quality CSV to JSON
  $0 -t article.md html article.html    # Generate HTML with TOC

${GREEN}Options:${NC}
  -q, --quality LEVEL       Conversion quality: low, medium (default), high
  -t, --toc                 Include table of contents (for PDF/HTML)
  -n, --number-sections     Number sections (for PDF/HTML)
  -p, --parallel            Enable parallel processing for batch jobs
  -f, --format-only         Show format details and exit
  -v, --verbose             Verbose output
  -h, --help                Show this help message

${GREEN}Supported Input Formats:${NC}
  Document: markdown (.md), html (.html), docx (.docx), odt (.odt),
            pdf (.pdf), rtf (.rtf), tex (.tex), epub (.epub)
  Data:     csv (.csv), json (.json), xml (.xml), yaml (.yml),
            toml (.toml), xlsx (.xlsx)
  Code:     rst (.rst), asciidoc (.asciidoc), org (.org)

${GREEN}Supported Output Formats:${NC}
  Document: html, pdf, docx, markdown, odt, rtf, tex, epub
  Data:     json, csv, xml, yaml, xlsx
  Code:     rst, asciidoc, org

EOF
    exit 0
}

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -h|--help)
            show_help
            ;;
        -q|--quality)
            QUALITY="$2"
            shift 2
            ;;
        -t|--toc)
            INCLUDE_TOC=true
            shift
            ;;
        -n|--number-sections)
            NUMBER_SECTIONS=true
            shift
            ;;
        -p|--parallel)
            PARALLEL=true
            shift
            ;;
        -f|--format-only)
            show_format_details
            exit 0
            ;;
        -v|--verbose)
            VERBOSE=true
            shift
            ;;
        -*)
            echo -e "${RED}Unknown option: $1${NC}"
            show_help
            ;;
        *)
            break
            ;;
    esac
done

# Validate arguments
if [[ $# -lt 2 ]]; then
    echo -e "${RED}Error: Missing required arguments${NC}"
    echo ""
    show_help
fi

INPUT_FILE="$1"
OUTPUT_FORMAT="$2"
OUTPUT_FILE="${3:-}"

# Verify input file exists
if [[ ! -f "$INPUT_FILE" ]]; then
    echo -e "${RED}Error: Input file not found: $INPUT_FILE${NC}"
    exit 1
fi

# Auto-generate output filename if not provided
if [[ -z "$OUTPUT_FILE" ]]; then
    BASENAME="${INPUT_FILE%.*}"
    OUTPUT_FILE="${BASENAME}.${OUTPUT_FORMAT}"
fi

# Get input format from extension
INPUT_EXT="${INPUT_FILE##*.}"
INPUT_FORMAT="$INPUT_EXT"

if [[ "$VERBOSE" == "true" ]]; then
    echo -e "${BLUE}=== Document Conversion ===${NC}"
    echo "Input:  $INPUT_FILE ($INPUT_FORMAT)"
    echo "Output: $OUTPUT_FILE ($OUTPUT_FORMAT)"
    echo "Quality: $QUALITY"
    [[ "$INCLUDE_TOC" == "true" ]] && echo "Options: TOC included"
    [[ "$NUMBER_SECTIONS" == "true" ]] && echo "Options: Sections numbered"
    echo ""
fi

# Normalize format names
normalize_format() {
    local fmt="$1"
    case "$fmt" in
        md|markdown) echo "markdown" ;;
        htm|html) echo "html" ;;
        doc|docx) echo "docx" ;;
        txt|text) echo "plain" ;;
        *) echo "$fmt" ;;
    esac
}

OUTPUT_FORMAT=$(normalize_format "$OUTPUT_FORMAT")
INPUT_FORMAT=$(normalize_format "$INPUT_FORMAT")

# Build pandoc command
build_pandoc_command() {
    local cmd="pandoc"
    cmd="$cmd -f $INPUT_FORMAT"
    cmd="$cmd -t $OUTPUT_FORMAT"
    cmd="$cmd '$INPUT_FILE'"
    cmd="$cmd -o '$OUTPUT_FILE'"

    # Add options based on output format and quality
    case "$OUTPUT_FORMAT" in
        pdf)
            case "$QUALITY" in
                high)
                    cmd="$cmd --pdf-engine=wkhtmltopdf"
                    cmd="$cmd --margin-top=1in --margin-bottom=1in"
                    cmd="$cmd --margin-left=0.75in --margin-right=0.75in"
                    ;;
                medium)
                    cmd="$cmd --pdf-engine=weasyprint"
                    ;;
                low)
                    cmd="$cmd --pdf-engine=weasyprint"
                    ;;
            esac
            ;;
        html)
            cmd="$cmd -s"  # Standalone HTML
            [[ "$QUALITY" == "high" ]] && cmd="$cmd --highlight-style=kate"
            ;;
    esac

    # Add TOC if requested
    [[ "$INCLUDE_TOC" == "true" ]] && cmd="$cmd --toc"

    # Add section numbering if requested
    [[ "$NUMBER_SECTIONS" == "true" ]] && cmd="$cmd --number-sections"

    echo "$cmd"
}

# Execute conversion
execute_conversion() {
    local pandoc_cmd=$(build_pandoc_command)

    if [[ "$VERBOSE" == "true" ]]; then
        echo -e "${YELLOW}Executing: $pandoc_cmd${NC}"
        echo ""
    fi

    eval "$pandoc_cmd"

    if [[ $? -eq 0 ]]; then
        local file_size=$(du -h "$OUTPUT_FILE" | cut -f1)
        echo -e "${GREEN}✓ Conversion successful!${NC}"
        echo "  Output: $OUTPUT_FILE ($file_size)"
        return 0
    else
        echo -e "${RED}✗ Conversion failed!${NC}"
        return 1
    fi
}

# Format details
show_format_details() {
    cat << EOF
${BLUE}=== Document Conversion Format Matrix ===${NC}

${GREEN}Excellent Conversions (★★★★★):${NC}
  Markdown → HTML, PDF
  CSV → JSON, XLSX
  JSON ↔ XML

${GREEN}Good Conversions (★★★★☆):${NC}
  DOCX ↔ PDF, HTML
  HTML → PDF
  JSON → CSV

${GREEN}Acceptable Conversions (★★★☆☆):${NC}
  Markdown → DOCX
  CSV → XML
  DOCX → Markdown

${GREEN}Fair Conversions (★★☆☆☆):${NC}
  HTML → Markdown
  PDF → Markdown, HTML
  XML → CSV

For detailed conversion quality information, see:
  references/format-matrix.md

EOF
}

# Main execution
main() {
    # Check pandoc installation
    if ! command -v pandoc &> /dev/null; then
        echo -e "${RED}Error: pandoc not found. Please install pandoc.${NC}"
        echo "  macOS: brew install pandoc"
        echo "  Ubuntu: sudo apt-get install pandoc"
        echo "  Windows: choco install pandoc"
        exit 1
    fi

    if [[ "$VERBOSE" == "true" ]]; then
        pandoc_version=$(pandoc --version | head -1)
        echo -e "${BLUE}Using: $pandoc_version${NC}"
        echo ""
    fi

    # Execute conversion
    execute_conversion
}

# Run main function
main
