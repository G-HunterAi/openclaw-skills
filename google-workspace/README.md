# Google Workspace Skill

Professional integration for Google Calendar, Drive, Docs, and Sheets. A single skill to manage your entire Google Workspace.

## What It Does

- **Calendar:** Create, update, delete, and list events. Set attendees, locations, and reminders.
- **Drive:** Organize files, folders, sharing, and collaborative storage.
- **Docs:** Create documents, insert and format content, collaborate in real-time.
- **Sheets:** Build spreadsheets, query data, add charts and visualizations.

## Installation

1. Copy the skill directory to your skills folder
2. Set `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET` environment variables
3. Run `authenticate_google_workspace()` to authorize

## Common Use Cases

### Schedule a Meeting

```
create_calendar_event(
    title="Product Review",
    start_time="2026-03-26T10:00:00-07:00",
    end_time="2026-03-26T11:00:00-07:00",
    attendees=["team@company.com"],
    location="Room 201"
)
```

### Create a Shared Document

```
doc_id = create_docs_document("Project Proposal")
insert_docs_content(doc_id, "# Project: New Dashboard\n\nScope:\n")
share_drive_file(doc_id, "manager@company.com", role="editor")
```

### Build a Data Table

```
sheet_id = create_sheets_spreadsheet("Sales Pipeline")
write_sheets_data(
    sheet_id,
    "Sheet1!A1:C1",
    [["Prospect", "Amount", "Stage"]]
)
```

## Features

- Single OAuth2 authentication for all services
- Automatic token refresh and error recovery
- Rate limit handling with exponential backoff
- Timezone-aware event scheduling
- Batch operations for efficiency
- File sharing and permissions management

## Support

For issues, see the references directory and check API limits:
- Calendar: 10,000 requests/day
- Drive: 2,000 requests/second
- Docs: 500 requests/100 seconds
- Sheets: 500 requests/100 seconds

## License

MIT License - See LICENSE file
