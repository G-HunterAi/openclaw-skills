# Google Docs Reference

Complete API reference for document creation and editing.

## Authentication

All Docs operations require prior authentication via `authenticate_google_workspace()`.

## Core Functions

### create_docs_document()

Create a new document.

```python
create_docs_document(
    title: str,
    folder_id: str = "root",
    template: str = None
)
```

**Parameters:**
- `title`: Document name (required)
- `folder_id`: Parent folder ID (default: root)
- `template`: Predefined template type

**Returns:**
```python
{
    "id": "1a2b3c4d5e6f",
    "title": "Project Proposal",
    "url": "https://docs.google.com/document/d/1a2b3c4d5e6f/edit"
}
```

**Example:**
```python
doc = create_docs_document("Meeting Notes")
print(doc["url"])  # Share this link
```

### insert_docs_content()

Add text to a document.

```python
insert_docs_content(
    doc_id: str,
    text: str,
    position: int = None,  # Default: append
    index: int = None
)
```

**Example:**
```python
insert_docs_content(
    doc_id,
    "# Meeting: Q1 Planning\n\nDate: March 25, 2026\n\n"
)
insert_docs_content(
    doc_id,
    "Attendees:\n- Alice\n- Bob\n- Charlie\n"
)
```

### format_docs_text()

Apply formatting to text range.

```python
format_docs_text(
    doc_id: str,
    start_index: int,
    end_index: int,
    bold: bool = False,
    italic: bool = False,
    underline: bool = False,
    font_size: int = None,
    color: str = None,  # Hex color: "#FF0000"
    background_color: str = None
)
```

**Example:**
```python
# Make the title bold and larger
format_docs_text(
    doc_id,
    start_index=0,
    end_index=22,
    bold=True,
    font_size=18,
    color="#1a73e8"
)
```

### append_heading()

Add a formatted heading.

```python
append_heading(
    doc_id: str,
    text: str,
    level: int = 1  # 1 (H1) to 3 (H3)
)
```

### append_table()

Insert a table.

```python
append_table(
    doc_id: str,
    rows: int,
    columns: int,
    data: list[list] = None
)
```

**Example:**
```python
append_table(
    doc_id,
    rows=4,
    columns=3,
    data=[
        ["Project", "Status", "Owner"],
        ["Dashboard", "In Progress", "Alice"],
        ["API", "Done", "Bob"],
        ["Mobile App", "Planning", "Charlie"]
    ]
)
```

### append_list()

Insert a bulleted or numbered list.

```python
append_list(
    doc_id: str,
    items: list[str],
    ordered: bool = False
)
```

**Example:**
```python
append_list(
    doc_id,
    items=[
        "Review Q1 results",
        "Plan Q2 initiatives",
        "Assign owners",
        "Schedule check-ins"
    ],
    ordered=True
)
```

### get_docs_content()

Retrieve full document text.

```python
get_docs_content(doc_id: str)
```

**Returns:**
```python
{
    "id": "1a2b3c4d5e6f",
    "title": "Project Proposal",
    "content": "# Project Proposal\n\n...",
    "word_count": 1250,
    "last_modified": "2026-03-21T15:30:00Z"
}
```

### replace_text()

Find and replace text in document.

```python
replace_text(
    doc_id: str,
    find: str,
    replace_with: str,
    all: bool = False
)
```

### add_comment()

Add a comment to specific text.

```python
add_comment(
    doc_id: str,
    start_index: int,
    end_index: int,
    text: str
)
```

## Common Formatting Patterns

### Professional Report

```python
doc = create_docs_document("Q1 Report")

append_heading(doc["id"], "Q1 2026 Performance Report", level=1)
append_heading(doc["id"], "Executive Summary", level=2)
insert_docs_content(doc["id"], "Key achievements and metrics...")

append_heading(doc["id"], "Financial Results", level=2)
append_table(doc["id"], 4, 3, [
    ["Quarter", "Revenue", "Growth"],
    ["Q4 2025", "$5.2M", "+12%"],
    ["Q1 2026", "$5.8M", "+11%"]
])
```

### Meeting Minutes

```python
doc = create_docs_document("Meeting Minutes - 2026-03-21")

append_heading(doc["id"], "Meeting: Product Planning", level=1)
insert_docs_content(doc["id"], "Date: March 21, 2026\nAttendees: Team\n\n")

append_heading(doc["id"], "Agenda Items", level=2)
append_list(doc["id"], [
    "Review user feedback",
    "Prioritize features",
    "Timeline discussion"
], ordered=True)

append_heading(doc["id"], "Action Items", level=2)
append_list(doc["id"], [
    "Alice - Create mockups",
    "Bob - Estimate timeline",
    "Charlie - Prepare demo"
])
```

## Colors

Colors are specified as hex strings: `"#RRGGBB"`

Common colors:
- Blue: `"#1a73e8"`
- Red: `"#d33b27"`
- Green: `"#0b8043"`
- Yellow: `"#f1c232"`
- Purple: `"#674ea7"`
- Gray: `"#666666"`
- Black: `"#000000"`

## Collaboration

After creating a document, share it with collaborators:

```python
doc = create_docs_document("Team Project")
share_drive_file(
    doc["id"],
    "team@company.com",
    role="editor"
)
```

## Errors

### DocumentNotFoundError

Document ID doesn't exist.

### InvalidIndexError

Start or end index out of bounds.

### EditConflictError

Another user edited the document simultaneously. Retry operation.

## Rate Limits

Google Docs API limits:
- 60,000 requests per minute per user
- Document size: 50MB

## Tips

1. **Index Counting:** Indices are 0-based and include newline characters
2. **Batch Edits:** Combine multiple operations before inserting for efficiency
3. **Templates:** Use predefined templates for faster document creation
4. **Real-Time Sync:** Multiple users can edit simultaneously
5. **Revision History:** Google Docs maintains complete version history automatically
6. **Export:** Documents can be downloaded as .docx, .pdf, .txt, or .odt
