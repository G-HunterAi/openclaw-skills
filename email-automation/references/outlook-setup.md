# Outlook Setup Guide

This guide walks you through setting up the email-automation skill with **Outlook.com**, **Outlook 365**, or **Microsoft Exchange** using **OAuth 2.0** and the **Microsoft Graph API**.

## Prerequisites

- Microsoft 365 account or Outlook.com account
- Azure subscription (free tier available)

## Quick Setup (OAuth 2.0)

### Step 1: Register Azure Application

1. Go to [portal.azure.com](https://portal.azure.com)
2. Click **Azure Active Directory** (left sidebar)
3. Click **App registrations** → **New registration**
4. Enter:
   - **Name**: "Email Automation"
   - **Supported account types**: "Accounts in any organizational directory (Any Azure AD directory - Multitenant)"
   - **Redirect URI**: `http://localhost:8080` (for local testing)
5. Click **Register**

### Step 2: Create Client Secret

1. Go to **Certificates & secrets** (left sidebar)
2. Click **New client secret**
3. Set expiration (e.g., 12 months)
4. Click **Add**
5. **Copy the secret value** (you'll only see it once)
   - Save this in a secure location

### Step 3: Add API Permissions

1. Go to **API permissions** (left sidebar)
2. Click **Add a permission**
3. Select **Microsoft Graph**
4. Click **Delegated permissions**
5. Search and add:
   - `Mail.Send` — Send emails
   - `Mail.ReadWrite` — Read and manage emails
   - `Mail.ReadWrite.Shared` — Access shared mailboxes
   - `offline_access` — Refresh tokens
6. Click **Grant admin consent** (if available)

### Step 4: Get Application ID

1. Go to **Overview** (left sidebar)
2. Copy **Application (client) ID** and **Directory (tenant) ID**

### Step 5: Set Environment Variables

```bash
export EMAIL_PROVIDER="outlook"
export EMAIL_ADDRESS="your-email@outlook.com"
export AZURE_CLIENT_ID="application-id-here"
export AZURE_CLIENT_SECRET="secret-value-here"
export AZURE_TENANT_ID="tenant-id-here"
```

### Step 6: Get OAuth Token

```python
import requests
import os

client_id = os.getenv("AZURE_CLIENT_ID")
client_secret = os.getenv("AZURE_CLIENT_SECRET")
tenant_id = os.getenv("AZURE_TENANT_ID")

url = f"https://login.microsoftonline.com/{tenant_id}/oauth2/v2.0/token"

data = {
    "client_id": client_id,
    "client_secret": client_secret,
    "scope": "https://graph.microsoft.com/.default",
    "grant_type": "client_credentials"
}

response = requests.post(url, data=data)
token = response.json()["access_token"]
print(f"Access Token: {token}")
```

Store the token in your environment or refresh it periodically.

### Step 7: Test Connection

```python
import requests

token = os.getenv("OUTLOOK_TOKEN")
headers = {"Authorization": f"Bearer {token}"}

response = requests.get(
    "https://graph.microsoft.com/v1.0/me/mailFolders",
    headers=headers
)

if response.status_code == 200:
    print("✓ Connected to Outlook!")
else:
    print(f"✗ Error: {response.json()}")
```

## Send Email via Microsoft Graph

```python
import requests
import json

token = os.getenv("OUTLOOK_TOKEN")
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

email_data = {
    "message": {
        "subject": "Test Email",
        "body": {
            "contentType": "HTML",
            "content": "Hi, this is a test email."
        },
        "toRecipients": [
            {
                "emailAddress": {
                    "address": "recipient@example.com"
                }
            }
        ]
    }
}

response = requests.post(
    "https://graph.microsoft.com/v1.0/me/sendMail",
    headers=headers,
    json=email_data
)

if response.status_code == 202:
    print("✓ Email sent!")
else:
    print(f"✗ Error: {response.json()}")
```

## Read Emails from Outlook

```python
import requests

token = os.getenv("OUTLOOK_TOKEN")
headers = {"Authorization": f"Bearer {token}"}

response = requests.get(
    "https://graph.microsoft.com/v1.0/me/mailFolders/inbox/messages?$top=10",
    headers=headers
)

emails = response.json()["value"]
for email in emails:
    print(f"From: {email['from']['emailAddress']['address']}")
    print(f"Subject: {email['subject']}")
    print(f"Date: {email['receivedDateTime']}\n")
```

## Search Emails

```python
import requests

token = os.getenv("OUTLOOK_TOKEN")
headers = {"Authorization": f"Bearer {token}"}

# Search for emails from a specific sender
query = 'from:alice@company.com subject:project'

response = requests.get(
    f"https://graph.microsoft.com/v1.0/me/messages?$search=\"{query}\"",
    headers=headers
)

results = response.json()["value"]
print(f"Found {len(results)} emails")
```

## Troubleshooting Outlook

### "Invalid credentials" or "Unauthorized"

- **Check token expiration**: Tokens expire after ~1 hour
- **Regenerate token**: Run the OAuth token generation script again
- **Verify permissions**: Go to Azure → API permissions and confirm Mail.Send is enabled

### "The refresh token has expired"

Use `offline_access` scope to get refresh tokens:

```python
data = {
    "scope": "https://graph.microsoft.com/.default offline_access",
    "grant_type": "client_credentials"
}
```

### "Access to OData is disabled"

1. Go to **Azure AD** → **App registrations** → Your app
2. Click **API permissions**
3. Ensure **Microsoft Graph** is in the list
4. Grant admin consent if available

### "Tenant not found"

- Verify `AZURE_TENANT_ID` is correct (copy from Azure portal)
- Use `common` instead if testing across tenants:
  ```
  https://login.microsoftonline.com/common/oauth2/v2.0/token
  ```

## Microsoft Graph API Limits

- **Rate limit**: 10,000 requests per 10 minutes per user
- **Message size**: Max 25 MB (including attachments)
- **Folder limit**: Max 10,000 folders per mailbox

## Security Best Practices

✅ **Do:**
- Store client secret in environment variables, not code
- Use `.env` file and add to `.gitignore`
- Rotate secrets every 90 days
- Enable **Conditional Access** in Azure AD for extra security
- Use **Multi-Factor Authentication** on your account

❌ **Don't:**
- Commit secrets to GitHub
- Share client ID or secret via email
- Use the same application for multiple environments
- Store tokens in plaintext

## Additional Resources

- [Microsoft Graph Mail API Docs](https://learn.microsoft.com/en-us/graph/api/resources/mail-api-overview)
- [Azure App Registration Guide](https://learn.microsoft.com/en-us/azure/active-directory/develop/quickstart-register-app)
- [OAuth 2.0 in Microsoft Identity](https://learn.microsoft.com/en-us/azure/active-directory/develop/v2-oauth2-client-creds-grant-flow)
