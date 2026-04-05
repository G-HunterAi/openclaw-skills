# Privacy & Security Reference

Agent memory is designed with privacy-first principles. Your memory stays on your machine unless you explicitly configure otherwise.

---

## Data Residency

### Default Behavior (Local Storage)

By default, agent memory stores all data locally:

**SQLite:** `~/.config/agent-memory/memory.db` (encrypted at rest)
**JSON:** `~/.config/agent-memory/memories.json` (plaintext)

**No external transmission:**
- Memory contents never sent to cloud services
- Queries don't leave your machine
- Embeddings generated locally (if available)
- No telemetry or usage tracking

### PostgreSQL (Remote Storage)

If you configure PostgreSQL:

```bash
export MEMORY_BACKEND="postgresql"
export DATABASE_URL="postgresql://user:pass@host:5432/agent_memory"
```

Then:
- Data transmitted only to your configured database
- Must authenticate with database credentials
- Consider network encryption (use `postgres://` with SSL)
- Database backups follow your backup policy

**Recommendation:** Use private database (VPC, private network) for sensitive memories.

---

## Encryption

### At Rest

**SQLite with encryption (coming in v1.1):**
```bash
export MEMORY_ENCRYPTION_KEY="your-256-bit-key"
export MEMORY_ENCRYPTION_ALGO="AES-256-GCM"
memory init --encrypted
```

Currently: Store encryption key in system keychain or environment variable.

**PostgreSQL:** Configure TLS/SSL on database connection.

```bash
export DATABASE_URL="postgresql://user:pass@host:5432/agent_memory?sslmode=require"
```

### In Transit

If using PostgreSQL:

```bash
# Force SSL/TLS
export DATABASE_URL="postgresql://user:pass@host:5432/agent_memory?sslmode=require&sslcert=/path/to/client-cert.pem"
```

Local SQLite: No transmission, no encryption needed.

### Encryption Best Practices

1. **Never commit encryption keys** to version control
2. **Store keys in system keychain** when possible
3. **Rotate keys annually** for sensitive deployments
4. **Use TLS for all database connections**
5. **Encrypt database backups** using your backup tool

---

## GDPR & Data Deletion

### Explicit Deletion

Remove specific memories:

```bash
# Delete one memory by ID
memory forget --id mem-001

# Delete by query
memory forget --query "Project Phoenix"

# Delete by topic
memory forget --tags "cancelled"

# Delete all memories older than date
memory forget --before 2025-01-01
```

### Complete Data Removal

Delete all memories and reset storage:

```bash
# Backup first
memory export --output backup.json

# Delete everything
memory forget --all

# Or manually remove files
rm -r ~/.config/agent-memory
```

### Audit Trail

Each deletion is logged:

```bash
memory audit --action delete --since 2026-01-01
```

Shows:
- What was deleted
- When it was deleted
- Who requested deletion
- Reason (if provided)

### Right to Be Forgotten

To delete all personal information for a specific person:

```bash
# Find memories mentioning person
memory search --query "Alice" --dump

# Delete all
memory forget --owner "Alice" --cascade
```

---

## What Is Stored

Agent memory stores:

**Always included:**
- Memory content (text)
- Memory type (factual, episodic, procedural, preference)
- Creation timestamp
- Source of memory
- Tags for organization
- Confidence level (0.0–1.0)

**Optional (if provided):**
- Owner/agent identifier
- Metadata (JSON object)
- Context/source reference
- Last reference timestamp
- Decay configuration

**Never stored:**
- Passwords or API keys (your responsibility to exclude)
- Personal identification numbers (SSN, passport, driver's license)
- Full credit card numbers
- Medical records
- Biometric data

### What Isn't Stored

Explicitly NOT captured:
- Browser history
- Keyboard input outside of memory commands
- System information
- User's IP address
- Cookies or session tokens
- Email contents (unless you explicitly store them)

---

## What Data Should NOT Be Stored

**Do not store in memories:**

❌ **Passwords:** Use password manager instead
```bash
# WRONG
memory store "Database password is secretpassword123"

# RIGHT
memory store "Database credentials stored in 1Password under 'prod-db'"
```

❌ **API keys:** Use environment variables or secret manager
```bash
# WRONG
memory store "API key is sk_live_abc123..."

# RIGHT
memory store "API key stored in AWS Secrets Manager under 'ai-api-key'"
```

❌ **PII without consent:** Don't store others' personal information without permission
```bash
# AVOID
memory store "Alice's phone number is 555-0123"

# BETTER
memory store "Alice's contact info is in Slack workspace directory"
```

❌ **Medical or financial records:** Use HIPAA/PCI-compliant systems
```bash
# WRONG
memory store "Patient diagnosis: Type 2 diabetes"

# RIGHT
memory store "Patient medical records stored in certified EHR system"
```

---

## Access Control

### Single-User Setup

By default, memories are tied to your local user:
- Stored in your home directory
- Readable only by your user (permissions: `600`)
- No multi-user access

### Multi-Agent Setup (PostgreSQL)

With PostgreSQL, you can set access rules:

```sql
-- Public memory accessible to all agents
UPDATE memories SET is_shared = TRUE WHERE id = 'mem-001';

-- Private memory accessible only to specific agent
UPDATE memories SET agent_id = 'agent-123' WHERE id = 'mem-002';

-- Owner-only access
UPDATE memories SET owner_id = 'user-456' WHERE id = 'mem-003';
```

Check what you can access:
```bash
memory list --scope accessible
```

### Preventing Accidental Sharing

1. **Review before export:**
   ```bash
   memory export --preview --format json
   ```

2. **Filter sensitive data:**
   ```bash
   memory export --exclude-tags "credential,private"
   ```

3. **Set privacy default:**
   ```bash
   memory configure privacy --default private
   ```

---

## Audit Logging

Enable audit logs to track all memory operations:

```bash
export MEMORY_AUDIT_LOG="~/.config/agent-memory/audit.log"
export MEMORY_AUDIT_LEVEL="full"
```

Logs include:
- Who accessed memory (agent ID, user)
- What operation (store, recall, delete)
- When (timestamp)
- What memory (ID, type)
- Result (success, error)

View logs:
```bash
memory audit --since 2026-01-01 --action store
memory audit --since 2026-01-01 --action delete
```

---

## Security Best Practices

1. **Use local SQLite by default** — no remote transmission
2. **Encrypt sensitive memories** — use encryption key for SQLite
3. **Exclude secrets from memories** — use external secret managers
4. **Review before export** — check what you're sharing
5. **Rotate encryption keys** — annually for production
6. **Enable audit logging** — track who accessed what
7. **Backup securely** — encrypt backup files
8. **Update regularly** — keep agent-memory patched

---

## Compliance

### GDPR
- ✅ Right to access: `memory list`, `memory export`
- ✅ Right to deletion: `memory forget`
- ✅ Data portability: `memory export --format json`
- ✅ Audit trail: `memory audit`

### CCPA
- ✅ Right to know: `memory list`
- ✅ Right to delete: `memory forget --all`
- ✅ Right to opt-out: Disable telemetry (disabled by default)

### HIPAA
- ⚠️ Not suitable for medical records without encryption and access controls
- If using: Enable encryption, use dedicated database, enable audit logs

### PCI DSS
- ⚠️ Do not store full credit card numbers
- If storing reference data: Use tokenized/hashed values only

---

## Third-Party Access

Agent memory **never** grants third-party access to:
- Your stored memories
- Your search queries
- Your metadata
- Your credentials

**Vendors can only access:**
- Aggregated, anonymized usage stats (disabled by default)
- Error logs for debugging (disabled by default)

To disable completely:
```bash
memory configure telemetry --disable
memory configure error-reporting --disable
```

---

## Transparency

This skill:
- ✅ Stores data locally by default
- ✅ Doesn't track you
- ✅ Doesn't sell your data
- ✅ Doesn't share with third parties
- ✅ Provides export at any time
- ✅ Provides delete at any time
- ✅ Is open source (references available)

---

## Questions?

For privacy questions or to report security issues:
- Open an issue on GitHub
- Email: security@example.com
