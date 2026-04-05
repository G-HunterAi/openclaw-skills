# Changelog

All notable changes to the google-workspace skill are documented here.

## [1.0.0] - 2026-03-21

### Added

- Initial release
- Google Calendar integration: create, list, update, delete events
- Google Drive integration: file and folder management, sharing
- Google Docs integration: document creation, content insertion, formatting
- Google Sheets integration: spreadsheet creation, data operations, querying
- Single OAuth2 authentication flow for all services
- Automatic token refresh and error recovery
- Rate limit handling with exponential backoff
- Timezone-aware event scheduling
- Batch operations support
- Comprehensive reference documentation for each service

### Features

- Calendar reminders and attendee management
- Drive file sharing with granular permissions
- Docs formatting (bold, italic, font size, color)
- Sheets data querying and chart creation
- Error handling with descriptive exceptions
- Integration points with apple-calendar, email-automation, data-analysis

### Known Limitations

- Calendar API limited to primary (personal) calendar
- Documents limited to 50MB
- Sheets API quota: 500 requests per 100 seconds per user
- Folders with large file counts may require pagination

### Notes

This is the initial stable release. All core Google Workspace services are fully functional and tested.
