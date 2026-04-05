# Twenty CRM Skill

Interact with self-hosted Twenty CRM instances using REST and GraphQL APIs. Create, read, update, and delete CRM objects with powerful filtering and querying.

## Features

- **REST API** — Full CRUD operations on CRM objects
- **GraphQL** — Flexible querying with filters and aggregations
- **Company management** — Create, find, and update companies
- **Contact management** — Manage contacts and relationships
- **Custom filtering** — Query with complex conditions
- **Bulk operations** — Batch updates and deletes
- **Bearer token auth** — Secure API authentication

## Requirements

- Self-hosted Twenty instance
- API key with appropriate permissions
- Bash shell
- curl or similar HTTP client

## Installation

1. Create `config/twenty.env`:

```bash
TWENTY_BASE_URL=https://crm.example.com
TWENTY_API_KEY=your_api_key_here
```

2. Grant execute permissions to scripts:

```bash
chmod +x scripts/twenty-*.sh
```

## Quick Start

```bash
# List companies
scripts/twenty-rest-get.sh "/companies" "limit=10"

# Create a company
scripts/twenty-rest-post.sh "/companies" '{"name":"Acme Corp","domain":"acme.com"}'

# Update a company
scripts/twenty-rest-patch.sh "/companies/company-id" '{"employees":500}'

# Query with GraphQL
scripts/twenty-graphql.sh 'query { companies(limit: 5) { totalCount name } }'

# Find companies by name
scripts/twenty-find-companies.sh "acme" 10
```

See `SKILL.md` for comprehensive command reference.

## Configuration

Edit `config/twenty.env` to update:
- `TWENTY_BASE_URL` — Your Twenty instance URL
- `TWENTY_API_KEY` — Bearer token for authentication

## License

MIT License — See LICENSE file
