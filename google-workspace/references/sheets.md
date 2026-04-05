# Google Sheets Reference

Complete API reference for spreadsheet operations.

## Authentication

All Sheets operations require prior authentication via `authenticate_google_workspace()`.

## Core Functions

### create_sheets_spreadsheet()

Create a new spreadsheet.

```python
create_sheets_spreadsheet(
    title: str,
    folder_id: str = "root"
)
```

**Returns:**
```python
{
    "id": "1a2b3c4d5e6f",
    "title": "Q1 Sales Pipeline",
    "url": "https://docs.google.com/spreadsheets/d/1a2b3c4d5e6f/edit"
}
```

### write_sheets_data()

Write data to cells.

```python
write_sheets_data(
    sheet_id: str,
    range_name: str,  # "Sheet1!A1:C5" or "A1:C5"
    values: list[list],
    mode: str = "OVERWRITE"  # "OVERWRITE" or "APPEND"
)
```

**Example:**
```python
sheet = create_sheets_spreadsheet("Sales Pipeline")
write_sheets_data(
    sheet["id"],
    "Sheet1!A1:D1",
    [["Date", "Company", "Amount", "Stage"]]
)

write_sheets_data(
    sheet["id"],
    "Sheet1!A2:D4",
    [
        ["2026-03-20", "Acme Corp", "$50,000", "Proposal"],
        ["2026-03-19", "TechCorp", "$120,000", "Negotiation"],
        ["2026-03-18", "Global Ltd", "$75,000", "Discovery"]
    ]
)
```

### read_sheets_data()

Read cell values.

```python
read_sheets_data(
    sheet_id: str,
    range_name: str
)
```

**Returns:**
```python
[
    ["Date", "Company", "Amount", "Stage"],
    ["2026-03-20", "Acme Corp", "$50,000", "Proposal"],
    ["2026-03-19", "TechCorp", "$120,000", "Negotiation"]
]
```

### query_sheets_data()

Advanced filtering and sorting.

```python
query_sheets_data(
    sheet_id: str,
    sheet_name: str,  # "Sheet1"
    where: dict = None,  # {"Stage": "Proposal"}
    order_by: str = None,  # "Amount DESC" or "Date ASC"
    limit: int = None
)
```

**Example:**
```python
# Get all proposals, sorted by amount
proposals = query_sheets_data(
    sheet["id"],
    "Sheet1",
    where={"Stage": "Proposal"},
    order_by="Amount DESC",
    limit=10
)
```

### append_sheets_data()

Add rows to the end of a sheet.

```python
append_sheets_data(
    sheet_id: str,
    range_name: str,
    values: list[list]
)
```

**Example:**
```python
append_sheets_data(
    sheet["id"],
    "Sheet1",
    [["2026-03-21", "NewCorp", "$30,000", "Discovery"]]
)
```

### create_sheets_chart()

Add a chart to the spreadsheet.

```python
create_sheets_chart(
    sheet_id: str,
    title: str,
    data_range: str,  # "Sheet1!A1:B10"
    chart_type: str,  # "LINE", "BAR", "PIE", "AREA", "SCATTER"
    x_axis_label: str = None,
    y_axis_label: str = None
)
```

**Example:**
```python
create_sheets_chart(
    sheet["id"],
    title="Revenue by Month",
    data_range="Sheet1!A1:B13",
    chart_type="LINE",
    x_axis_label="Month",
    y_axis_label="Revenue"
)
```

### add_conditional_formatting()

Apply color coding based on cell values.

```python
add_conditional_formatting(
    sheet_id: str,
    range_name: str,
    rule: dict
)
```

**Example - Color scale for numbers:**
```python
add_conditional_formatting(
    sheet["id"],
    "D2:D100",
    {
        "type": "color_scale",
        "min_color": "#ffffff",
        "mid_color": "#ffff00",
        "max_color": "#ff0000"
    }
)
```

### freeze_rows()

Freeze header rows.

```python
freeze_rows(sheet_id: str, num_rows: int = 1)
```

### set_column_width()

Adjust column width.

```python
set_column_width(
    sheet_id: str,
    column: str,  # "A", "B", etc.
    width: int
)
```

## Data Types

Sheets supports multiple data types:

```python
write_sheets_data(
    sheet["id"],
    "A1:D1",
    [[
        "Text value",
        123,
        45.67,
        True
    ]]
)
```

- **Text:** Strings
- **Numbers:** Integers and floats
- **Dates:** "2026-03-21" (YYYY-MM-DD)
- **Booleans:** True/False
- **Formulas:** "=SUM(A1:A10)"

## Formulas

```python
write_sheets_data(
    sheet["id"],
    "E1:E5",
    [
        ["=SUM(B:B)"],  # Total
        ["=AVERAGE(B:B)"],  # Average
        ["=COUNT(B:B)"],  # Count
        ["=MAX(B:B)"],  # Maximum
        ["=IF(B1>100, \"High\", \"Low\")"]  # Conditional
    ]
)
```

## Sales Pipeline Example

```python
sheet = create_sheets_spreadsheet("2026 Sales Pipeline")
sid = sheet["id"]

# Headers
write_sheets_data(sid, "A1:F1", [[
    "Date", "Company", "Contact", "Amount", "Stage", "Owner"
]])

# Data
write_sheets_data(sid, "A2:F10", [
    ["2026-03-20", "Acme Corp", "alice@acme.com", 50000, "Proposal", "John"],
    ["2026-03-19", "TechCorp", "bob@tech.com", 120000, "Negotiation", "Sarah"],
    ["2026-03-18", "Global Ltd", "charlie@global.com", 75000, "Discovery", "Mike"],
])

# Charts
create_sheets_chart(
    sid,
    "Pipeline by Stage",
    "A1:B10",
    "PIE"
)

# Freeze header
freeze_rows(sid, 1)

# Format Amount column
set_column_width(sid, "D", 100)
```

## Batch Operations

For bulk data, use batch writes for efficiency:

```python
# Prepare large dataset
rows = []
for i in range(1000):
    rows.append([f"Item {i}", i * 100, "Active"])

# Write all at once
write_sheets_data(
    sheet["id"],
    f"A1:C{len(rows)}",
    rows
)
```

## Named Ranges

Create reusable named ranges:

```python
# Create a named range "Amounts" for column D
add_named_range(
    sheet["id"],
    "Amounts",
    "Sheet1!D2:D100"
)

# Use in formulas
write_sheets_data(sheet["id"], "E1", [["=SUM(Amounts)"]])
```

## Errors

### SheetNotFoundError

Sheet ID doesn't exist.

### InvalidRangeError

Range syntax incorrect (use "Sheet1!A1:C5").

### DataValidationError

Data doesn't match column type.

## Rate Limits

Google Sheets API limits:
- 500 requests per 100 seconds per user
- Cell limit: 10 million cells per spreadsheet
- Sheet limit: 200 sheets per spreadsheet

## Tips

1. **Range Format:** Use "Sheet1!A1:C5" or just "A1:C5" if Sheet1 is default
2. **Headers:** Always freeze the first row
3. **Formulas:** Use column letters in formulas (A, B, C not 1, 2, 3)
4. **Dates:** Format as YYYY-MM-DD for consistency
5. **Large Files:** Append data incrementally rather than rewriting entire sheet
6. **Sharing:** Share the spreadsheet URL, not individual cell ranges
7. **Backup:** Automatically versioned in Google Drive
