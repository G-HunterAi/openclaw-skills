---
name: twenty-crm
description: >
  Interact with Twenty CRM (self-hosted, open-source) via REST and GraphQL APIs. Manage contacts, companies, deals, and custom objects. Use this skill when the user wants to look up contacts, create deals, query CRM data, or says 'find contact', 'add a deal', 'update company info.' Also trigger for 'twenty', 'CRM', 'self-hosted CRM', 'contact management', or customer relationship tasks.
author: G-HunterAi
license: MIT
version: 1.0.0
tags: [crm, twenty, self-hosted, graphql]
platforms: [macos, linux, windows]
category: integration
emoji: "🏢"
metadata: {"clawdbot":{"emoji":"🏢","os":["darwin","linux"]}}
---

# Twenty CRM

Interact with your self-hosted Twenty instance via REST and GraphQL.

## When to Use

- Creating, reading, updating, or deleting companies and contacts
- Querying CRM data with filters and limits
- Building automated workflows with Twenty
- Syncing data between Twenty and other systems

## When NOT to Use

- Accessing Twenty instances on unsupported versions
- Operating without valid TWENTY_API_KEY
- Accessing instances without network connectivity
- Modifying data in read-only workspaces

## Config

Create `config/twenty.env` (example at `config/twenty.env.example`):

- `TWENTY_BASE_URL` (e.g. `https://crm.example.com` or `http://localhost:3000`)
- `TWENTY_API_KEY` (Bearer token)

Scripts load this file automatically.

## Commands

### Low-level helpers

- REST GET: `skills/twenty-crm/scripts/twenty-rest-get.sh "/companies" 'filter={"name":{"ilike":"%acme%"}}&limit=10'`
- REST POST: `skills/twenty-crm/scripts/twenty-rest-post.sh "/companies" '{"name":"Acme"}'`
- REST PATCH: `skills/twenty-crm/scripts/twenty-rest-patch.sh "/companies/<id>" '{"employees":550}'`
- REST DELETE: `skills/twenty-crm/scripts/twenty-rest-delete.sh "/companies/<id>"`

- GraphQL: `skills/twenty-crm/scripts/twenty-graphql.sh 'query { companies(limit: 5) { totalCount } }'`

### Common objects (examples)

- Create company: `skills/twenty-crm/scripts/twenty-create-company.sh "Acme" "acme.com" 500`
- Find companies by name: `skills/twenty-crm/scripts/twenty-find-companies.sh "acme" 10`

## Error Handling

| Error | Cause | Solution |
|-------|-------|----------|
| `401 Unauthorized` | Invalid or missing API key | Verify TWENTY_API_KEY in config; generate new token in Twenty settings |
| `404 Not Found` | Object doesn't exist or wrong endpoint | Verify ID and endpoint name; check Twenty version for API changes |
| `400 Bad Request` | Malformed request or invalid filter syntax | Check JSON syntax; verify field names match Twenty schema |
| `Connection refused` | TWENTY_BASE_URL is unreachable | Verify URL is correct; check network connectivity and firewall |

## Works Well With

- hubspot — Migrate data from HubSpot to Twenty
- people-memories — Store relationship notes and history
- email-automation — Sync email communications to Twenty records

## Notes

- Twenty supports both REST (`/rest/...`) and GraphQL (`/graphql`)
- Object names/endpoints can differ depending on your workspace metadata and Twenty version
- Auth tokens can be short-lived depending on your setup; refresh if you get `401`
