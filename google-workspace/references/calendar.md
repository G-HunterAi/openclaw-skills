# Google Calendar Reference

Complete API reference for calendar operations.

## Authentication

All calendar operations require prior authentication via `authenticate_google_workspace()`.

## Core Functions

### create_calendar_event()

Create a new calendar event.

```python
create_calendar_event(
    title: str,
    start_time: str,
    end_time: str,
    description: str = "",
    attendees: list[str] = [],
    location: str = "",
    reminder_minutes: int = 15,
    calendar_id: str = "primary",
    timezone: str = "America/Los_Angeles"
)
```

**Parameters:**
- `title`: Event name (required)
- `start_time`: ISO 8601 datetime with timezone (required)
- `end_time`: ISO 8601 datetime with timezone (required)
- `description`: Event details (optional)
- `attendees`: List of email addresses to invite (optional)
- `location`: Physical location or Zoom link (optional)
- `reminder_minutes`: Minutes before event to remind (default: 15)
- `timezone`: Event timezone (default: America/Los_Angeles)

**Returns:**
```python
{
    "id": "abc123def456",
    "title": "Team Standup",
    "start_time": "2026-03-25T09:00:00-07:00",
    "end_time": "2026-03-25T09:30:00-07:00",
    "link": "https://www.google.com/calendar/event?eid=abc123"
}
```

**Example:**
```python
event = create_calendar_event(
    title="Client Call",
    start_time="2026-03-25T14:00:00-07:00",
    end_time="2026-03-25T15:00:00-07:00",
    location="Zoom: https://zoom.us/j/123456",
    attendees=["client@acme.com"],
    description="Q1 Strategy Discussion"
)
print(event["link"])  # Share this link with attendees
```

### list_calendar_events()

List upcoming events.

```python
list_calendar_events(
    days_ahead: int = 7,
    calendar_id: str = "primary",
    max_results: int = 25
)
```

**Returns:**
```python
[
    {
        "id": "abc123",
        "title": "Team Standup",
        "start_time": "2026-03-25T09:00:00-07:00",
        "end_time": "2026-03-25T09:30:00-07:00",
        "location": "Conference Room A",
        "attendees": ["alice@company.com", "bob@company.com"]
    },
    ...
]
```

### update_calendar_event()

Modify an existing event.

```python
update_calendar_event(
    event_id: str,
    title: str = None,
    start_time: str = None,
    end_time: str = None,
    description: str = None,
    attendees: list[str] = None,
    location: str = None
)
```

**Example:**
```python
update_calendar_event(
    event_id="abc123def456",
    title="Updated: Client Call",
    end_time="2026-03-25T15:30:00-07:00"
)
```

### delete_calendar_event()

Remove an event from the calendar.

```python
delete_calendar_event(event_id: str)
```

Returns success status.

## Recurring Events

### create_recurring_event()

Create a repeating event.

```python
create_recurring_event(
    title: str,
    start_time: str,
    end_time: str,
    recurrence: str,  # "DAILY", "WEEKLY", "MONTHLY", "YEARLY"
    interval: int = 1,
    end_date: str = None,  # Last occurrence date (ISO 8601)
    description: str = "",
    attendees: list[str] = []
)
```

**Example - Weekly Standup:**
```python
create_recurring_event(
    title="Team Standup",
    start_time="2026-03-25T09:00:00-07:00",
    end_time="2026-03-25T09:30:00-07:00",
    recurrence="WEEKLY",
    end_date="2026-12-31"
)
```

## Time Zones

Calendar events support any IANA timezone. Common examples:

- `America/Los_Angeles` - Pacific Time
- `America/New_York` - Eastern Time
- `Europe/London` - GMT
- `Asia/Tokyo` - Japan Standard Time
- `Australia/Sydney` - Australian Eastern Time

## Errors

### CalendarNotFoundError

Raised when `calendar_id` doesn't exist.

```python
try:
    list_calendar_events(calendar_id="invalid@example.com")
except CalendarNotFoundError:
    print("Calendar not found. Check the calendar ID.")
```

### InvalidTimeError

Raised when `end_time` is before `start_time`.

### AttendeeError

Raised when attendee email is invalid or user lacks permissions.

## Rate Limits

Google Calendar API limits:
- 10,000 requests per day per user
- 1,000 requests per 100 seconds per user

The skill automatically handles rate limiting with exponential backoff.

## Tips

1. **All-Day Events:** Use date-only format: `"2026-03-25"` instead of full timestamp
2. **Reminders:** Set multiple reminders with `create_calendar_event(reminder_minutes=[10, 30, 1440])`
3. **Attendees:** Email addresses are validated before sending invites
4. **Timezones:** Always include timezone offset in timestamps to avoid ambiguity
5. **Video Calls:** Include Zoom/Meet links in the `location` field for easy access
