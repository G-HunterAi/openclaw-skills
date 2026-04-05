# Changelog

All notable changes to the email-automation skill are documented in this file.

## [1.0.0] — 2025-03-21

### Initial Release

#### Features
- **Email Sending**
  - Single and batch email sending
  - HTML and plain text support
  - Attachments up to 25 MB
  - Personalization with variables
  - CC/BCC recipient support
  - Draft preview with user confirmation

- **Email Reading**
  - Fetch messages from inbox and folders
  - Filter by sender, subject, date, read/unread status
  - Full body or snippet retrieval
  - Unread message summaries
  - Label/folder support (Gmail, Outlook)

- **Email Search**
  - Keyword search across inbox
  - Advanced filters (from, to, subject, date range)
  - IMAP search syntax support
  - Configurable result limits
  - Sorted by date (newest first)

- **Email Management**
  - Mark as read/unread
  - Add/remove labels (Gmail)
  - Move to folders (Outlook, generic IMAP)
  - Permanent deletion
  - Archive/spam options

#### Provider Support
- **Gmail** — App Password and OAuth 2.0 authentication
- **Outlook** — Microsoft Graph API with OAuth 2.0
- **Generic SMTP/IMAP** — Any provider (Yahoo, ProtonMail, iCloud, Zoho, custom domains)

#### Documentation
- Comprehensive SKILL.md (under 500 lines)
- Provider-specific setup guides:
  - `references/gmail-setup.md` — Gmail authentication
  - `references/outlook-setup.md` — Outlook/Microsoft 365 setup
  - `references/smtp-setup.md` — Generic SMTP/IMAP configuration
- `references/templates.md` — 5 pre-built email templates:
  - Follow-up email
  - Research digest/newsletter
  - Cold outreach introduction
  - System notification/alert
  - Meeting confirmation

#### Safety Features
- **Mandatory confirmation** before sending any email
- **Draft preview** showing recipient, subject, and body
- **Rate limiting** — max 10 emails per batch without re-confirmation
- **Recipient validation** — prevents sending to untrusted addresses
- **Sensitive data protection** — warnings for API keys or passwords in drafts
- **Context awareness** — integrates with people-memories for safe personalization

#### Error Handling
- Connection timeout recovery
- Authentication failure guidance
- Rate limit warnings
- Invalid email format detection
- Attachment size validation
- Server status checks

#### Integration Points
- Works with `people-memories` for personalized follow-ups
- Compatible with `hubspot` for contact synchronization
- Supports `workflow-orchestrator` for event-triggered emails
- Integrates with `slack-discord` for email summaries
- Partners with `news-aggregator-skill` for digest distribution
- Supports `in-depth-research` for attaching findings

#### Configuration
- Environment variable-based setup
- Multi-provider support without code changes
- Support for `.env` files
- Credential storage best practices

### Documentation Structure
- **SKILL.md** — Main documentation (480+ lines)
  - When to use/not use
  - Three authentication methods
  - Quick start guide
  - 6 usage examples
  - Safety rules (critical)
  - Error handling table
  - Verification steps
- **README.md** — Quick reference and overview
- **LICENSE** — MIT license
- **CHANGELOG.md** — This file
- **references/** — Detailed provider-specific guides (3 files)
- **references/templates.md** — Email template library

### Performance
- Async email sending available
- Batch operation support
- Efficient IMAP search
- Connection pooling for multiple operations
- Rate limiting to prevent throttling

### Verified Providers
- ✅ Gmail (Gmail, Google Workspace)
- ✅ Outlook (Outlook.com, Microsoft 365)
- ✅ Yahoo Mail
- ✅ ProtonMail
- ✅ Apple iCloud Mail
- ✅ Zoho Mail
- ✅ Generic SMTP/IMAP servers

### Known Limitations
- IMAP-only providers may have limited folder support
- Some providers limit email history to last 30 days
- Attachment file names must be ASCII-compatible
- HTML emails may render differently across clients
- Scheduled send not supported on all providers

### Future Roadmap
- Template variables and conditional logic
- Email scheduling (future send date)
- Signature management
- Email forwarding automation
- Rule-based auto-response
- Calendar integration for meeting emails
- SMS fallback option
- Webhook support for incoming emails
- Email analytics (open tracking, click tracking)
- Multi-account support

---

## Version Format

Follows Semantic Versioning (MAJOR.MINOR.PATCH):
- **MAJOR** — Breaking changes
- **MINOR** — New features (backward compatible)
- **PATCH** — Bug fixes

## Support

For issues or feature requests, refer to the documentation in SKILL.md or contact the skill author.

---

**Current Version**: 1.0.0
**Release Date**: March 21, 2025
**Status**: Stable
