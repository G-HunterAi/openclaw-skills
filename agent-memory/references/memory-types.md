# Memory Types Reference

Agent memory classifies information into four types. Each type has different decay properties, retrieval patterns, and use cases.

## Factual Memories

**Definition:** Static knowledge that doesn't change — "X is Y"

**Characteristics:**
- High confidence (typically 0.8–1.0)
- Slow decay (default 180 days)
- Domain-specific facts
- Universal (not person-specific)

**Examples:**
- "The API rate limit is 100 requests/minute"
- "The production database is managed by Cloud SQL"
- "Deploy key for staging is in 1Password under 'Staging Deploy'"
- "The team uses Slack for announcements"
- "JavaScript syntax is case-sensitive"

**Best Practices:**
- Store with high confidence if you're certain
- Include the source: "I learned this from the README"
- Use specific tags: "api, rate-limit, production"
- Update when facts change: "API rate limit increased to 500/minute"

**Typical Decay:** 180 days — refreshed when reinforced

---

## Episodic Memories

**Definition:** Events in time — "We did X on date Y" or "X happened when Y"

**Characteristics:**
- Timestamp required
- Medium decay (default 90 days)
- Concrete, specific events
- Context-rich (who, what, when, where, why)

**Examples:**
- "On March 15, 2026, we deployed v2.3 and caused a 5-minute outage due to missing migration script"
- "We had a team sync on Feb 20 and decided to pause the mobile rewrite"
- "User reported bug #4521 with API timeout on March 10"
- "The database migration took 3 hours and ran successfully at 2am UTC"
- "We reviewed the contract with Acme Corp on Feb 25 and negotiated 90-day payment terms"

**Best Practices:**
- Include date/time information
- Record the why, not just the what
- Name involved parties: "Alice and Bob decided..."
- Note decisions made during events
- Link to related resources (ticket numbers, logs)

**Typical Decay:** 90 days — recent events stay fresh longer

**Recall Pattern:**
```
"What happened on March 15?"
"What did we decide about mobile?"
"When did we last deploy?"
```

---

## Procedural Memories

**Definition:** How-to knowledge — processes, workflows, checklists

**Characteristics:**
- Step-by-step format
- Slow decay (default 180 days)
- Tend to be reused frequently
- Context-dependent

**Examples:**
- "To deploy to staging: (1) run `make build`, (2) run `make deploy-staging`, (3) verify at staging.example.com, (4) Slack the team"
- "Emergency rollback procedure: SSH to prod, run `./rollback.sh`, verify logs, notify incident commander"
- "Monthly backup process: (1) export from prod, (2) encrypt with company key, (3) upload to S3, (4) store key in 1Password"
- "Onboard new team member: (1) create GitHub account, (2) add to Slack, (3) grant AWS access, (4) pair on first PR"
- "How to investigate a timeout: check logs, measure DB query time, profile slow endpoints, check memory usage"

**Best Practices:**
- Number steps clearly
- Include time estimates ("this takes ~30 minutes")
- Note prerequisites ("requires prod access")
- Include rollback/undo steps
- Tag by domain: "devops", "oncall", "databases"

**Typical Decay:** 180 days — procedures stay relevant longer

**Recall Pattern:**
```
"How do we deploy to staging?"
"What's the emergency rollback procedure?"
"Walk me through the onboarding checklist"
```

---

## Preference Memories

**Definition:** Choices and opinions — "User prefers X over Y"

**Characteristics:**
- Person-specific (tied to user or team)
- No decay by default (permanent unless changed)
- Behavioral (style, format, workflow)
- Subjective

**Examples:**
- "User prefers dark mode in all tools"
- "Team prefers bullet points over paragraphs in reports"
- "Alice likes Slack synchronously; Bob prefers async updates"
- "We prefer PostgreSQL over MongoDB for new services"
- "User prefers morning standups over evening"
- "Reports should use tables, not prose"

**Best Practices:**
- Make preferences explicit: "I prefer X" vs "I like X"
- Include reasoning if helpful: "prefer PostgreSQL because of ACID guarantees"
- Store as team or individual: "Team prefers..." vs "Alice prefers..."
- Tag by context: "ui", "communication", "database", "schedule"
- Update when preferences change

**Typical Decay:** None (permanent unless explicitly updated)

**Recall Pattern:**
```
"What's our preference for databases?"
"How does Bob like to receive updates?"
"What format do we use for reports?"
```

---

## Summary Table

| Type | Example | Decay | Confidence | Use When |
|------|---------|-------|-----------|----------|
| **Factual** | "API limit is 100 req/min" | 180d | High (0.8–1.0) | Recording unchanging knowledge |
| **Episodic** | "Deployed v2.3 on March 15" | 90d | Medium (0.6–0.9) | Recording events and decisions |
| **Procedural** | "Deploy: build → test → push" | 180d | High (0.8–1.0) | Recording how-to knowledge |
| **Preference** | "Team prefers PostgreSQL" | None | Medium (0.6–0.9) | Recording choices and opinions |

---

## Mixing Types in One Memory

Sometimes a memory spans multiple types. Store it as the primary type and tag others:

**Example:**
```
Type: Episodic
Content: "On Feb 20, we decided to pause the mobile rewrite"
Tags: "decision, procedural, factual"
```

This captures:
- **Episodic:** When we made the decision
- **Factual:** We paused the mobile rewrite (ongoing fact)
- **Procedural:** Implication for workflows (no mobile work in current sprint)

---

## Choosing Memory Type

Ask yourself:

1. **Is this knowledge that doesn't change?** → Factual
2. **Did this happen at a specific time?** → Episodic
3. **Does this explain how to do something?** → Procedural
4. **Is this what someone prefers?** → Preference

If multiple apply, use the primary one and tag the others.
