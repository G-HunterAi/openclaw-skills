# Workflow Orchestrator

Chain AI skills into automated multi-step pipelines.

## What This Does

Define workflows where one skill's output feeds the next. Research → Analyze → Report → Email, all in one command.

Instead of manually running five separate skills and copying outputs between them, write a simple chain definition. The orchestrator executes each step in sequence, passing data along automatically.

```
Chain: research-digest
1. web-scraper → search "AI trends 2026" → articles
2. in-depth-research → synthesize articles → synthesis
3. data-analysis → extract insights from synthesis → insights
4. email-automation → send insights to team@company.com → sent
```

Run it:
```
/orchestrate run chain: research-digest
```

The orchestrator handles everything: skill execution, data handoff, error recovery, and result logging.

## Use Cases

- **Research pipelines:** Fetch, synthesize, analyze, and email findings automatically
- **Content production:** Generate images → build video → edit → upload
- **CRM campaigns:** Pull leads → enrich data → send personalized emails → track metrics
- **Social media:** Find trends → create posts → schedule across platforms
- **Data processing:** Import raw data → clean → analyze → visualize → report

## Install

Install from ClawHub:
```
/install workflow-orchestrator
```

Or copy the skill directory to your local skills folder.

## Quick Start

### 1. Define a Simple Chain

Create a file `my-chain.yml`:
```yaml
Chain: quick-research
1. web-scraper → search for "renewable energy startups" → articles
2. data-analysis → summarize top 5 trends → summary
3. email-automation → send to me@company.com → delivered
```

### 2. Run It

```
/orchestrate run chain: quick-research
```

### 3. Check Results

```
/mission-control view chain-logs (chain: quick-research)
```

Logs show:
- Execution timeline
- Each step's inputs/outputs
- Any errors and recovery actions
- Final result

## Common Commands

```
# Run a chain
/orchestrate run chain: [name]

# Validate chain before running
/orchestrate validate chain: [name]

# Save a chain for reuse
/orchestrate save chain: [name]

# List all saved chains
/orchestrate list chains

# Run with parameters
/orchestrate run chain: research-digest (topic="AI regulation", recipient="ceo@company.com")

# Schedule a chain to run daily
/orchestrate schedule chain: customer-outreach (every Monday at 9am)

# View execution logs
/mission-control view chain-logs (chain: [name])
```

## Documentation

- **SKILL.md** — Full guide with examples
- **references/chain-patterns.md** — 6 reusable pipeline templates
- **references/error-recovery.md** — Error handling strategies
- **references/skill-catalog.md** — Reference table of all available skills

## Real-World Example: B2B Outreach Campaign

```
Chain: lead-nurture-campaign
1. hubspot-connector
   → fetch new leads from "Enterprise" segment
   → prospects
   (retry: 3)

2. people-memories
   → enrich prospects with company, funding, team data
   → enriched_prospects
   (skip_on_error: true)

3. email-automation
   → send personalized email from "[template-id]" to enriched_prospects
   → delivery_report
   (on_error: escalate_to: ["marketing@company.com"])
   (retry: 2)

4. data-analysis
   → measure open rate, click rate, response rate
   → metrics
   (skip_on_error: true)

5. mission-control
   → log campaign results and metrics
   → recorded
```

This chain:
- Pulls 50 new enterprise leads from HubSpot
- Adds company details and enrichment data
- Sends personalized emails with retry logic
- Measures engagement
- Logs everything for analysis

Result: Fully automated campaign with data enrichment and error recovery. Runs weekly. No manual steps.

## Error Recovery

The orchestrator automatically handles failures. Choose your strategy:

| Strategy | Use Case | Example |
|----------|----------|---------|
| **Retry** | Transient errors (network hiccup) | Retry failed step 3 times |
| **Skip** | Non-critical steps | Skip enrichment if it fails |
| **Substitute** | Alternate skill available | Use news-aggregator if web-scraper fails |
| **Escalate** | Critical operations | Alert team on email failure |
| **Rollback** | Prevent bad state | Un-send emails if analysis fails |

See `references/error-recovery.md` for full strategies.

## Advanced Features

### Conditional Branching
```
Chain: smart-research
1. web-scraper → fetch market data → data
2. data-analysis → identify trend strength → analysis
3. IF analysis.strength > 0.8 THEN
     → deep-research → thorough analysis → findings
   ELSE
     → summary-generator → quick overview → findings
4. email-automation → send findings → delivered
```

### Parallel Execution
```
Chain: multi-market-research
1a. web-scraper → research US market → us_data
1b. web-scraper → research EU market → eu_data
2. data-analysis → compare us_data and eu_data → comparison
3. email-automation → send comparison → delivered
```

### Saved Workflows
Save chains for reuse with parameters:
```
/orchestrate save chain: research-template
/orchestrate run chain: research-template (topic="blockchain regulation")
/orchestrate run chain: research-template (topic="AI governance")
```

### Scheduled Execution
Combine with scheduled-tasks for recurring pipelines:
```
/orchestrate schedule chain: customer-research (every day at 9am)
/orchestrate schedule chain: social-posts (every Monday at 6pm)
/orchestrate schedule chain: data-report (first day of month at 8am)
```

## Monitoring & Logging

All chains log execution to **mission-control**:

```
/mission-control view failed-chains
/mission-control view chain-logs (chain: research-digest)
/mission-control set-alert (on_error: true, notify: ops@company.com)
```

View:
- Execution timeline
- Each step's inputs/outputs
- Errors and recovery actions
- Performance metrics
- Success/failure status

## Performance

- **Typical chain:** 5-30 seconds for 3-4 steps
- **Complex chain:** 1-5 minutes for 5+ steps with parallel execution
- **Timeout default:** 1 hour per chain (configurable)

Optimize by:
- Running non-dependent steps in parallel
- Reducing data size in intermediate steps
- Using faster skills (e.g., api-fetcher instead of web-scraper)

## Support

For issues, questions, or feature requests:
- Check `references/error-recovery.md` for common problems
- Run `/orchestrate validate chain: [name]` to check for errors
- View logs in mission-control to see what went wrong
- Refer to `references/skill-catalog.md` for skill compatibility

## License

MIT — Use freely in commercial or personal projects.

## Version

1.0.0 — Initial public release

---

**Ready to automate?** Start with a simple 2-3 step chain. Once it works, expand to more complex pipelines.
