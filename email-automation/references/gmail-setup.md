# Gmail Setup Guide

This guide walks you through setting up the email-automation skill with Gmail using **App Passwords** (recommended) or **OAuth 2.0** (for advanced use cases).

## Quick Setup (App Passwords - Recommended)

### Step 1: Enable 2-Factor Authentication

1. Go to [myaccount.google.com](https://myaccount.google.com)
2. Click **Security** (left sidebar)
3. Scroll to **How you sign in to Google**
4. Click **2-Step Verification** and follow the prompts
   - You'll be asked for a phone number
   - Google sends a verification code
   - Confirm and complete setup

### Step 2: Generate App Password

1. Return to [myaccount.google.com/security](https://myaccount.google.com/security)
2. Scroll to **App passwords** (appears only after 2FA is enabled)
3. Select:
   - **App**: Mail
   - **Device**: Windows Computer (or your device type)
4. Click **Generate**
5. Google displays a 16-character password (e.g., `abcd efgh ijkl mnop`)
   - **Copy this password exactly** (including spaces)
   - You'll only see it once

### Step 3: Set Environment Variables

```bash
export EMAIL_PROVIDER="gmail"
export EMAIL_ADDRESS="your-email@gmail.com"
export EMAIL_APP_PASSWORD="abcd efgh ijkl mnop"
```

**Windows (PowerShell)**:
```powershell
[Environment]::SetEnvironmentVariable("EMAIL_PROVIDER", "gmail", "User")
[Environment]::SetEnvironmentVariable("EMAIL_ADDRESS", "your-email@gmail.com", "User")
[Environment]::SetEnvironmentVariable("EMAIL_APP_PASSWORD", "abcd efgh ijkl mnop", "User")
```

### Step 4: Test Connection

```python
import smtplib
smtp = smtplib.SMTP("smtp.gmail.com", 587)
smtp.starttls()
smtp.login(os.getenv("EMAIL_ADDRESS"), os.getenv("EMAIL_APP_PASSWORD"))
print("✓ Connected to Gmail!")
smtp.quit()
```

## Advanced Setup (OAuth 2.0)

For applications requiring full Gmail API access (labels, advanced filtering):

### Step 1: Create Google Cloud Project

1. Go to [console.cloud.google.com](https://console.cloud.google.com)
2. Create a **New Project** (top-left dropdown)
3. Name it "Email Automation"
4. Click **Create**

### Step 2: Enable Gmail API

1. Search **Gmail API** in search bar
2. Click **Gmail API** from results
3. Click **Enable**

### Step 3: Create OAuth Credentials

1. Go to **Credentials** (left sidebar)
2. Click **+ Create Credentials**
3. Select **OAuth client ID**
4. Choose **Desktop application**
5. Click **Create**
6. Download the JSON file
7. Save as `credentials.json` in your project folder

### Step 4: Authenticate

First run will open browser for consent:

```python
from google.auth.transport.requests import Request
from google.oauth2.service_account import Credentials

creds = Credentials.from_service_account_file(
    'credentials.json',
    scopes=['https://www.googleapis.com/auth/gmail.modify']
)
```

## Troubleshooting Gmail

### "Invalid credentials" or "Authentication failed"

- **Verify app password**: Copy-paste it from Google again (don't retype)
- **Check 2FA is enabled**: Go to myaccount.google.com/security
- **Regenerate app password**: Delete the old one and create a new one
- **Whitelist IP** (if on corporate network): Gmail may block unusual locations

### "Less secure app access"

- You're not using App Passwords
- App Passwords require 2FA enabled
- Regenerate credentials following steps above

### "IMAP access denied"

By default, Gmail limits IMAP to recent emails. Enable full access:

1. Go to [myaccount.google.com/security](https://myaccount.google.com/security)
2. Scroll to **Less secure app access** (if visible)
3. Or use **App Passwords** (recommended)

### OAuth Token Expired

Tokens expire after ~1 hour. Refresh:

```python
if creds.expired:
    creds.refresh(Request())
```

## Security Best Practices

✅ **Do:**
- Use **App Passwords** instead of your main password
- Enable **2-Factor Authentication**
- Store credentials in environment variables, not code
- Use `.env` file (add to `.gitignore`)
- Rotate app passwords quarterly

❌ **Don't:**
- Commit credentials to GitHub
- Share app password via email or chat
- Use your main Google password in code
- Store plaintext passwords in files

## Useful Gmail Labels & Filters

Use IMAP labels to organize automated emails:

```python
# Fetch emails with label "AutoReply"
imap.select('"[Gmail]/AutoReply"')

# Custom labels appear as folders in IMAP
imap.select('Budget')  # If you created a "Budget" label
```

Create labels in Gmail settings to organize incoming automated emails.
