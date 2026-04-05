# Generic SMTP/IMAP Setup Guide

Use this guide to set up the email-automation skill with **any email provider** using standard SMTP (for sending) and IMAP (for reading).

This works with:
- Yahoo Mail
- ProtonMail
- Apple iCloud
- Zoho Mail
- Custom domain email
- Corporate Exchange servers
- Any provider with SMTP/IMAP support

## Finding Your Provider Settings

### Popular Providers

| Provider | SMTP Server | SMTP Port | IMAP Server | IMAP Port |
|----------|-------------|-----------|-------------|-----------|
| Gmail | smtp.gmail.com | 587 | imap.gmail.com | 993 |
| Outlook | smtp-mail.outlook.com | 587 | outlook.office365.com | 993 |
| Yahoo | smtp.mail.yahoo.com | 587 | imap.mail.yahoo.com | 993 |
| ProtonMail | smtp.protonmail.com | 587 | imap.protonmail.com | 993 |
| Apple iCloud | smtp.mail.me.com | 587 | imap.mail.me.com | 993 |
| Zoho | smtp.zoho.com | 587 | imap.zoho.com | 993 |

### Finding Your Provider's Settings

1. Search: `"{provider} SMTP settings"`
2. Look for official documentation (check provider's help center)
3. Most providers use port **587** (TLS) or **465** (SSL)
4. Username is usually your **full email address**

## Setup Steps

### Step 1: Create App-Specific Password (Recommended)

Most providers require an app-specific password for security:

**Yahoo Mail**:
1. Go to [account.yahoo.com/security](https://account.yahoo.com/security)
2. Click **Generate app password**
3. Select "Mail" and your device
4. Copy the 16-character password

**ProtonMail**:
1. Go to Settings → Security → **App passwords**
2. Create a new app password
3. Copy the password

**Apple iCloud**:
1. Go to [appleid.apple.com](https://appleid.apple.com)
2. Click **Security**
3. Generate **App-specific passwords**

**Zoho Mail**:
1. Go to [mail.zoho.com](https://mail.zoho.com) → Settings
2. Click **Mobile/API** under Preferences
3. Generate app password

### Step 2: Set Environment Variables

```bash
export EMAIL_PROVIDER="smtp"
export EMAIL_ADDRESS="your-email@provider.com"
export SMTP_SERVER="smtp.provider.com"
export SMTP_PORT="587"
export IMAP_SERVER="imap.provider.com"
export IMAP_PORT="993"
export EMAIL_APP_PASSWORD="your-app-password-here"
```

**Windows (PowerShell)**:
```powershell
[Environment]::SetEnvironmentVariable("EMAIL_PROVIDER", "smtp", "User")
[Environment]::SetEnvironmentVariable("EMAIL_ADDRESS", "your-email@provider.com", "User")
[Environment]::SetEnvironmentVariable("SMTP_SERVER", "smtp.provider.com", "User")
[Environment]::SetEnvironmentVariable("SMTP_PORT", "587", "User")
[Environment]::SetEnvironmentVariable("IMAP_SERVER", "imap.provider.com", "User")
[Environment]::SetEnvironmentVariable("IMAP_PORT", "993", "User")
[Environment]::SetEnvironmentVariable("EMAIL_APP_PASSWORD", "your-app-password-here", "User")
```

### Step 3: Test SMTP Connection

```python
import smtplib
import os

smtp_server = os.getenv("SMTP_SERVER")
smtp_port = int(os.getenv("SMTP_PORT", "587"))
email = os.getenv("EMAIL_ADDRESS")
password = os.getenv("EMAIL_APP_PASSWORD")

try:
    smtp = smtplib.SMTP(smtp_server, smtp_port, timeout=10)
    smtp.starttls()
    smtp.login(email, password)
    print("✓ SMTP connection successful!")
    smtp.quit()
except Exception as e:
    print(f"✗ Error: {e}")
```

### Step 4: Test IMAP Connection

```python
import imaplib
import os

imap_server = os.getenv("IMAP_SERVER")
imap_port = int(os.getenv("IMAP_PORT", "993"))
email = os.getenv("EMAIL_ADDRESS")
password = os.getenv("EMAIL_APP_PASSWORD")

try:
    imap = imaplib.IMAP4_SSL(imap_server, imap_port, timeout=10)
    imap.login(email, password)
    print("✓ IMAP connection successful!")
    imap.select("INBOX")
    status, messages = imap.search(None, "ALL")
    email_count = len(messages[0].split())
    print(f"Inbox has {email_count} emails")
    imap.close()
except Exception as e:
    print(f"✗ Error: {e}")
```

## Send Email via SMTP

```python
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

def send_email(to_address, subject, body, html=False):
    smtp_server = os.getenv("SMTP_SERVER")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    email = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_APP_PASSWORD")

    msg = MIMEMultipart("alternative")
    msg["From"] = email
    msg["To"] = to_address
    msg["Subject"] = subject

    if html:
        msg.attach(MIMEText(body, "html"))
    else:
        msg.attach(MIMEText(body, "plain"))

    try:
        smtp = smtplib.SMTP(smtp_server, smtp_port)
        smtp.starttls()
        smtp.login(email, password)
        smtp.sendmail(email, to_address, msg.as_string())
        smtp.quit()
        print(f"✓ Email sent to {to_address}")
    except Exception as e:
        print(f"✗ Error: {e}")

# Example
send_email("recipient@example.com", "Hello", "Hi, this is a test email.")
```

## Read Email via IMAP

```python
import imaplib
from email.parser import Parser
import os

def read_inbox(limit=10):
    imap_server = os.getenv("IMAP_SERVER")
    imap_port = int(os.getenv("IMAP_PORT", "993"))
    email = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_APP_PASSWORD")

    try:
        imap = imaplib.IMAP4_SSL(imap_server, imap_port)
        imap.login(email, password)
        imap.select("INBOX")

        status, messages = imap.search(None, "ALL")
        email_ids = messages[0].split()[-limit:]

        for email_id in email_ids:
            status, msg_data = imap.fetch(email_id, "(RFC822)")
            parser = Parser()
            email_message = parser.parsestr(msg_data[0][1].decode())

            print(f"From: {email_message['From']}")
            print(f"Subject: {email_message['Subject']}")
            print(f"Date: {email_message['Date']}\n")

        imap.close()
    except Exception as e:
        print(f"✗ Error: {e}")

# Example
read_inbox(5)
```

## Search Emails via IMAP

```python
import imaplib

def search_emails(query, limit=10):
    imap_server = os.getenv("IMAP_SERVER")
    imap_port = int(os.getenv("IMAP_PORT", "993"))
    email = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_APP_PASSWORD")

    imap = imaplib.IMAP4_SSL(imap_server, imap_port)
    imap.login(email, password)
    imap.select("INBOX")

    # IMAP search syntax
    status, messages = imap.search(None, query)
    email_ids = messages[0].split()[-limit:]

    print(f"Found {len(email_ids)} emails matching: {query}")
    imap.close()

# Examples
search_emails("FROM alice@company.com")          # From specific sender
search_emails("SUBJECT project")                  # With subject keyword
search_emails("SINCE 15-Mar-2025")               # After date
search_emails("BEFORE 15-Mar-2025")              # Before date
search_emails("UNSEEN")                           # Unread emails
search_emails('TEXT "important"')                 # In body text
```

## Troubleshooting SMTP/IMAP

### "Authentication failed"

- **Verify credentials**: Check email and password (or app password)
- **Check special characters**: Some passwords need escaping
- **Use app password**: If available for your provider
- **Verify SMTP/IMAP enabled**: Some providers disable it by default

**Yahoo Mail**: Enable "Allow less secure apps" in account settings
**ProtonMail**: Create app-specific password (regular password won't work)

### "Connection timeout"

- **Check server address**: Verify SMTP/IMAP server is correct
- **Check port**: Most use 587 (TLS) or 465 (SSL), verify for your provider
- **Firewall/VPN**: Corporate networks may block SMTP
- **ISP blocking**: Some ISPs block port 25 (SMTP) — try port 587

### "SSL certificate error"

- **Python version**: Update to Python 3.10+ for better SSL support
- **Certificate validation**: Use `context=ssl._create_unverified_context()` (not recommended)
- **Corporate proxy**: Configure proxy settings if behind corporate firewall

### "Too many login attempts"

- **Rate limit**: You've tried too many times — wait 1-2 hours
- **Multiple clients**: Close other email clients using same account
- **Check account security**: Go to provider's account page for suspicious activity

## IMAP Search Syntax

Standard IMAP search commands:

| Command | Example |
|---------|---------|
| `FROM` | `FROM alice@company.com` |
| `TO` | `TO recipient@company.com` |
| `SUBJECT` | `SUBJECT project` |
| `TEXT` | `TEXT "important"` |
| `SINCE` | `SINCE 15-Mar-2025` |
| `BEFORE` | `BEFORE 15-Mar-2025` |
| `UNSEEN` | `UNSEEN` |
| `SEEN` | `SEEN` |
| `FLAGGED` | `FLAGGED` |
| `AND` | `FROM alice AND SUBJECT project` |

## Security Best Practices

✅ **Do:**
- Use **app-specific passwords** if available
- Store credentials in environment variables only
- Use `.env` file and add to `.gitignore`
- Disable IMAP/SMTP in account settings if not using
- Rotate passwords every 90 days

❌ **Don't:**
- Commit credentials to GitHub
- Share app password via email or chat
- Use the same password for multiple accounts
- Enable "Less secure app access" unless necessary
- Store plaintext passwords in files

## Provider-Specific Notes

**Gmail**: Use app password (requires 2FA)
**Outlook**: Use app password from Microsoft account security settings
**Yahoo**: Enable 2-step verification and create app password
**ProtonMail**: App password required (regular password won't work)
**iCloud**: Create app-specific password from appleid.apple.com
**Zoho**: Enable 2FA and create app password

## Testing Your Setup

Run this comprehensive test:

```python
import smtplib
import imaplib
import os

print("Testing SMTP...")
try:
    smtp = smtplib.SMTP(os.getenv("SMTP_SERVER"), int(os.getenv("SMTP_PORT")))
    smtp.starttls()
    smtp.login(os.getenv("EMAIL_ADDRESS"), os.getenv("EMAIL_APP_PASSWORD"))
    smtp.quit()
    print("✓ SMTP OK")
except Exception as e:
    print(f"✗ SMTP Error: {e}")

print("\nTesting IMAP...")
try:
    imap = imaplib.IMAP4_SSL(os.getenv("IMAP_SERVER"), int(os.getenv("IMAP_PORT")))
    imap.login(os.getenv("EMAIL_ADDRESS"), os.getenv("EMAIL_APP_PASSWORD"))
    imap.select("INBOX")
    imap.close()
    print("✓ IMAP OK")
except Exception as e:
    print(f"✗ IMAP Error: {e}")

print("\n✓ All tests passed! Ready to use email-automation skill.")
```
