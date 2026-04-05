# QuickBooks Skill

Accounting integration for QuickBooks Online. Manage invoices, payments, customers, and financial reports via the Maton gateway.

## Quick Links

- [QuickBooks API Documentation](https://developer.intuit.com)
- [Maton Gateway](https://maton.ai)
- [Connection Management](https://ctrl.maton.ai)

## Features

- Customer and vendor management (CRUD)
- Invoice creation, tracking, and deletion
- Payment processing and application
- Financial reporting (P&L, balance sheet, cash flow)
- Batch operations for bulk processing
- SQL-like query language for flexible searches
- Automatic SyncToken handling for safe updates

## Architecture

This skill uses the Maton gateway as an OAuth proxy. Benefits:
- No need to manage QuickBooks OAuth directly
- Automatic token refresh
- Simplified authentication
- Rate limiting and load balancing

## Requirements

- Maton API key (from maton.ai)
- QuickBooks Online subscription
- Network access to gateway.maton.ai

## Installation

See SKILL.md for authentication setup.
