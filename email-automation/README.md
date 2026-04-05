# Email Automation Skill

A comprehensive AI email agent skill for Claude. Send, read, search, and manage email across Gmail, Outlook, and any SMTP/IMAP provider with safety-first confirmation workflows.

## Features

- **Send emails** — Single or batch with attachments
- **Read inbox** — Fetch, filter, and summarize messages
- **Search emails** — By sender, subject, date, keyword
- **Draft** — Generate personalized messages with context
- **Manage** — Mark as read, label, organize, delete
- **Attach** — PDF, images, documents (up to 25 MB)
- **Multiple providers** — Gmail, Outlook, Yahoo, ProtonMail, custom domains

## Safety First

- **Always confirms** before sending
- **Shows drafts** to user for review
- **Never sends** without explicit approval
- **Protects recipients** — won't send to untrusted addresses
- **Rate limited** — max 10 emails per batch

## Quick Start

1. **Choose provider**: Gmail, Outlook, or generic SMTP/IMAP
2. **Set up credentials** (see SKILL.md for authentication steps)
3. **Set environment variables**:
   ```bash
   export EMAIL_PROVIDER="gmail"
   export EMAIL_ADDRESS="your-email@gmail.com"
   export EMAIL_APP_PASSWORD="app-password-here"
   ```
4. **Test connection** (see SKILL.md verification section)
5. **Use in prompts**: "Send an email to alice@company.com about..."

## Documentation

- **SKILL.md** — Full skill documentation (500 lines)
- **references/gmail-setup.md** — Gmail authentication guide
- **references/outlook-setup.md** — Outlook/Microsoft 365 setup
- **references/smtp-setup.md** — Generic SMTP/IMAP for any provider
- **references/templates.md** — 5 pre-built email templates
- **CHANGELOG.md** — Version history

## Usage Examples

### Send Email
```
Send an email to bob@company.com with:
Subject: Project Update
Body: Hi Bob, here's this week's progress on the AI initiative.

[Show draft for approval before sending]
```

### Search Inbox
```
Search my inbox for recent emails from alice@company.com about budgeting.
Show me the last 5 results.
```

### Summarize Unread
```
Read my unread emails and give me a quick summary of each.
Limit to 10 most recent.
```

### Send Digest
```
Send a weekly research digest about AI trends to:
- investor1@vc.com
- investor2@vc.com

Topics: Latest papers, funding rounds, regulatory news.
Use Template 2 (Newsletter).

[Confirm before sending]
```

## File Structure

```
email-automation/
├── SKILL.md                          # Main skill documentation
├── README.md                         # This file
├── LICENSE                          # MIT license
├── CHANGELOG.md                     # Version history
└── references/
    ├── gmail-setup.md               # Gmail authentication guide
    ├── outlook-setup.md             # Outlook/Microsoft 365 setup
    ├── smtp-setup.md                # Generic SMTP/IMAP setup
    └── templates.md                 # Email template library
```

## Requirements

- Python 3.10+ (built-in `smtplib` and `imaplib`)
- For Gmail: Google Account with 2FA
- For Outlook: Microsoft 365 account
- For other providers: SMTP/IMAP credentials

## Configuration

See SKILL.md for complete authentication setup. Quick reference:

**Gmail**:
```bash
export EMAIL_PROVIDER="gmail"
export EMAIL_ADDRESS="user@gmail.com"
export EMAIL_APP_PASSWORD="xxxx xxxx xxxx xxxx"
```

**Outlook**:
```bash
export EMAIL_PROVIDER="outlook"
export AZURE_CLIENT_ID="..."
export AZURE_CLIENT_SECRET="..."
export AZURE_TENANT_ID="..."
```

**Generic SMTP**:
```bash
export EMAIL_PROVIDER="smtp"
export EMAIL_ADDRESS="user@domain.com"
export SMTP_SERVER="smtp.domain.com"
export SMTP_PORT="587"
export IMAP_SERVER="imap.domain.com"
export IMAP_PORT="993"
export EMAIL_APP_PASSWORD="password"
```

## Security

- Never commit credentials to version control
- Use environment variables for all secrets
- Rotate app passwords every 90 days
- Enable 2FA on email accounts
- See SKILL.md "Safety Rules" section for email-specific guidelines

## Common Workflows

### Daily Email Summary
```
Every morning at 9 AM, read unread emails and send me a summary
to my Slack with top action items.

Use skill: email-automation + slack-discord
```

### Research Distribution
```
When a new research paper is found (via news-aggregator-skill),
automatically email it to my research team with a summary.

Use skills: news-aggregator-skill + email-automation
```

### Follow-up Automation
```
After a call with a prospect, draft and send a follow-up email
using context from people-memories skill.

Use skills: people-memories + email-automation
```

### Meeting Confirmation
```
When a meeting is scheduled (from calendar), automatically send
a confirmation email with agenda and Zoom link.

Use skills: workflow-orchestrator + email-automation
```

## Troubleshooting

**Authentication failed**
- Verify app password or OAuth token
- Check credentials in environment variables
- Regenerate tokens in provider settings

**Email not sent**
- Check recipient email format
- Verify rate limits (max 10/batch)
- Look for error in server response

**Can't read inbox**
- Enable IMAP in email provider settings
- Check IMAP server and port are correct
- Verify password or app password

See SKILL.md "Error Handling" table for more troubleshooting.

## Works Well With

- **people-memories** — Personalized follow-ups with context
- **hubspot** — Sync contacts and log email activity
- **in-depth-research** — Attach findings to emails
- **news-aggregator-skill** — Email daily digests
- **workflow-orchestrator** — Trigger email on events
- **slack-discord** — Send email summaries to chat
- **calendar** — Sync meeting confirmations

## License

MIT License — See LICENSE file for details.

## Support

For issues or questions:
1. Check SKILL.md "Troubleshooting" section
2. Review provider-specific setup guides in `references/`
3. Run connection tests (see SKILL.md "Verification")
4. Check error messages in email provider logs

## Version History

See CHANGELOG.md for detailed version history and updates.

---

**Author**: G-HunterAi | **License**: MIT | **Version**: 1.0.0
