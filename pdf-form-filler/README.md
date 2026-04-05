# PDF Form Filler Skill

Programmatically fill PDF forms with text values and checkboxes using Python. Perfect for automating form population, batch processing, and integrating PDF form filling into workflows.

## Features

- **Text fields**: Populate with any text value
- **Checkboxes**: Set true/false values with proper PDF appearance states
- **Radio buttons**: Select specific options
- **Field discovery**: List all available fields before filling
- **Batch processing**: Fill multiple forms with the same or different data
- **Partial fills**: Fill only specific fields
- **No external binaries**: Pure Python, no Ghostscript or ImageMagick required
- **Preserves editability**: Forms remain editable after filling

## Requirements

- Python 3.8 or higher
- pdfrw package

## Installation

```bash
pip install pdfrw
```

Verify:
```bash
python3 -c "import pdfrw; print('pdfrw installed')"
```

## Quick Start

### List Fields in a PDF
```python
from pdf_form_filler import list_pdf_fields

fields = list_pdf_fields("my_form.pdf")
for name, field_type in fields:
    print(f"{name} ({field_type})")
```

### Fill a Form
```python
from pdf_form_filler import fill_pdf_form

fill_pdf_form(
    input_pdf="application.pdf",
    output_pdf="application_completed.pdf",
    data={
        "Full Name": "Jane Doe",
        "Email": "jane@example.com",
        "Phone": "555-1234",
        "I agree": True,
    }
)
```

### Batch Process Multiple Forms
```python
import os
from pdf_form_filler import fill_pdf_form

data = {"Company": "Acme Corp", "Year": "2026"}

for filename in os.listdir("forms/"):
    if filename.endswith(".pdf"):
        fill_pdf_form(
            f"forms/{filename}",
            f"output/{filename}",
            data
        )
```

## Common Use Cases

| Use Case | Example |
|----------|---------|
| Job applications | Auto-fill name, email, address from user data |
| Government forms | Populate citizen data, dates, checkboxes |
| Surveys | Fill common questions, generate per-respondent PDFs |
| Contracts | Fill agreement template with party names, dates |
| Reports | Generate forms with data from database |

## API Reference

### fill_pdf_form(input_pdf, output_pdf, data)
Fill a PDF form with data dictionary.

**Parameters:**
- `input_pdf`: Path to template PDF
- `output_pdf`: Path for output PDF
- `data`: Dict of field_name → value

### list_pdf_fields(pdf_path)
List all fillable fields in a PDF.

**Returns:** List of (field_name, field_type) tuples

## Troubleshooting

**Checkboxes not rendering**: Try Adobe Reader or Firefox; some viewers don't regenerate appearance immediately.

**Field not found**: Use `list_pdf_fields()` to verify exact field names; some PDFs use non-standard naming.

**Text cut off**: Use shorter values or edit the PDF template to increase field size.

## License

MIT - See LICENSE file for details
