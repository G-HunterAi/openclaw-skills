# Google Drive Reference

Complete API reference for file and folder management.

## Authentication

All Drive operations require prior authentication via `authenticate_google_workspace()`.

## Core Functions

### create_drive_file()

Create a new file or folder.

```python
create_drive_file(
    name: str,
    file_type: str,
    parent_folder_id: str = "root",
    content: bytes = None,
    mime_type: str = None
)
```

**Parameters:**
- `name`: File or folder name (required)
- `file_type`: One of "folder", "doc", "sheet", "slide", "file" (required)
- `parent_folder_id`: Parent directory ID (default: root)
- `content`: Binary file content (for "file" type)
- `mime_type`: MIME type for binary files (e.g., "application/pdf")

**Returns:**
```python
{
    "id": "1a2b3c4d5e6f",
    "name": "Q1 Planning",
    "type": "folder",
    "url": "https://drive.google.com/drive/folders/1a2b3c4d5e6f"
}
```

### list_drive_files()

List files in a directory.

```python
list_drive_files(
    parent_folder_id: str = "root",
    name_contains: str = "",
    file_type: str = None,
    max_results: int = 100
)
```

**Example:**
```python
files = list_drive_files(
    parent_folder_id="root",
    name_contains="Q1",
    file_type="sheet"
)
```

### share_drive_file()

Grant access to a file or folder.

```python
share_drive_file(
    file_id: str,
    email: str,
    role: str = "reader",
    send_notification: bool = True
)
```

**Parameters:**
- `role`: "reader", "commenter", or "editor"
- `send_notification`: Email invitation to recipient

**Example:**
```python
share_drive_file(
    file_id="1a2b3c4d5e6f",
    email="team@company.com",
    role="editor",
    send_notification=True
)
```

### move_drive_file()

Move a file to a different folder.

```python
move_drive_file(file_id: str, new_parent_id: str)
```

### copy_drive_file()

Create a copy of a file.

```python
copy_drive_file(file_id: str, name: str = None)
```

### delete_drive_file()

Move a file to trash.

```python
delete_drive_file(file_id: str)
```

### get_drive_file_info()

Retrieve file metadata.

```python
get_drive_file_info(file_id: str)
```

**Returns:**
```python
{
    "id": "1a2b3c4d5e6f",
    "name": "Q1 Planning",
    "type": "folder",
    "size_bytes": 0,
    "created_time": "2026-03-20T10:30:00Z",
    "modified_time": "2026-03-21T15:45:00Z",
    "owner": "alice@company.com",
    "shared_with": ["bob@company.com", "team@company.com"]
}
```

## File Type MIME Types

When uploading binary files, use appropriate MIME types:

- PDF: `application/pdf`
- Word: `application/vnd.openxmlformats-officedocument.wordprocessingml.document`
- Excel: `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`
- PowerPoint: `application/vnd.openxmlformats-officedocument.presentationml.presentation`
- Image (JPEG): `image/jpeg`
- Image (PNG): `image/png`
- Text: `text/plain`
- CSV: `text/csv`

## Folder Organization

```python
# Create a project structure
project_folder = create_drive_file("Client Project", "folder")
project_id = project_folder["id"]

docs_folder = create_drive_file("Documents", "folder", parent_folder_id=project_id)
assets_folder = create_drive_file("Assets", "folder", parent_folder_id=project_id)

# Create a document inside
doc = create_drive_file("Proposal", "doc", parent_folder_id=docs_folder["id"])
```

## Batch Sharing

Share multiple files with a team:

```python
team_email = "team@company.com"
file_ids = ["1a2b", "2c3d", "4e5f"]

for file_id in file_ids:
    share_drive_file(file_id, team_email, role="editor")
```

## Finding Files

```python
# Search for all Q1 spreadsheets
q1_sheets = list_drive_files(
    name_contains="Q1",
    file_type="sheet"
)

for sheet in q1_sheets:
    print(f"{sheet['name']}: {sheet['url']}")
```

## Permissions

Supported roles:
- `owner` - Full control (cannot be assigned)
- `editor` - Edit and modify files
- `commenter` - View and comment, cannot edit
- `reader` - View only

## Large File Uploads

For files > 5MB, use resumable upload:

```python
with open("large_file.zip", "rb") as f:
    content = f.read()

create_drive_file(
    name="large_file.zip",
    file_type="file",
    content=content,
    mime_type="application/zip"
)
```

The skill automatically handles chunked uploads for efficiency.

## Errors

### FileNotFoundError

File ID doesn't exist.

### PermissionDeniedError

User lacks permissions for the operation.

### QuotaExceededError

Storage quota full or API limit reached.

## Rate Limits

Google Drive API limits:
- 2,000 requests per second
- 1,000,000 quota units per day

The skill includes automatic throttling.

## Tips

1. **Root Folder:** Use `"root"` as parent_folder_id for files in your root Drive
2. **Shared Drives:** Specify `"root"` in a shared drive context (team folders)
3. **Caching:** Store `file_id` values locally to avoid repeated searches
4. **Cleanup:** Periodically check shared files and adjust permissions
5. **Archiving:** Move old files to an archive folder instead of deleting
