# Error Recovery Strategies

When a step in your chain fails, workflow-orchestrator offers multiple recovery paths. Choose the strategy that fits your use case.

## 1. Retry with Backoff

**When to use:** Temporary failures (network hiccup, skill timeout, API rate limit)

**How it works:**
- Automatically retry the failed step 1-3 times
- Wait longer between each retry (exponential backoff: 5s → 10s → 20s)
- If all retries fail, move to next strategy

**Example:**
```
Chain: robust-research
1. web-scraper → search for "AI trends" → raw_data (retry: 3, backoff: exponential)
2. data-analysis → analyze raw_data → analysis
3. email-automation → send analysis → delivered
```

**Configuration:**
- `retry: N` — Number of retry attempts (1-5, default: 2)
- `backoff: linear|exponential|fixed` — Backoff strategy
- `timeout: Xs` — How long to wait per attempt (default: 30s)

**Pros:** Handles transient failures without manual intervention
**Cons:** May take 1-2 minutes total if retries keep failing

---

## 2. Skip and Continue

**When to use:** Non-critical steps or when downstream steps can work without this data

**How it works:**
- Mark the failed step as "skipped"
- Continue with remaining steps using null/empty output
- Log the skip for audit trail

**Example:**
```
Chain: research-with-fallback
1. premium-research-api → fetch premium data → premium_data (skip_on_error: true)
2. web-scraper → search public sources → public_data
3. data-analysis → combine premium_data and public_data (allow_null: true) → analysis
4. email-automation → send analysis → delivered
```

**Configuration:**
- `skip_on_error: true` — Skip this step if it fails
- `allow_null: true` — Next step accepts null input from failed step

**Pros:** Chain continues even if one step fails; good for best-effort pipelines
**Cons:** Output quality degrades; less data in final report

---

## 3. Substitute Skill

**When to use:** A skill is unavailable, broken, or producing poor results

**How it works:**
- If step fails, use a backup/alternate skill
- Substitute skill must accept same input format
- Resume chain with substitute's output

**Example:**
```
Chain: research-with-backup
1. web-scraper → search "AI funding" → raw_articles
   (on_error: substitute news-aggregator)
2. data-analysis → analyze raw_articles → analysis
3. email-automation → send analysis → delivered
```

**Configuration:**
- `on_error: substitute [backup-skill-name]` — Use this skill if primary fails
- Define multiple substitutes: `[skill-A] or [skill-B] or [skill-C]`

**Backup Skill Mapping:**
| Primary | Backup 1 | Backup 2 |
|---------|----------|----------|
| web-scraper | news-aggregator | api-fetcher |
| data-analysis | statistical-analyzer | ml-analyzer |
| email-automation | notification-service | webhook-sender |
| image-gen | image-library | design-template |
| remotion-video-toolkit | ffmpeg-video-editor | video-compiler |

**Pros:** Pipeline keeps running even if one tool fails
**Cons:** Substitute may produce different quality/format

---

## 4. Rollback Completed Steps

**When to use:** A failed step corrupted state, and you need to undo previous work

**How it works:**
- Revert any changes made by completed steps
- Restore original data
- Allow user to fix the issue and retry the chain

**Example:**
```
Chain: safe-email-campaign
1. hubspot-connector → fetch 100 leads → prospects
2. email-automation → send emails to prospects → delivery_report
   (on_error: rollback)
3. data-analysis → measure engagement → metrics
```

If step 2 sends emails incorrectly, rollback un-sends them or marks campaign as invalid.

**Configuration:**
- `rollback_on_error: true` — Revert completed steps if any step fails
- `rollback_scope: [step_name]` — Rollback only up to this step

**Supported Rollbacks:**
- **email-automation:** Un-send emails (if sent <5 min ago)
- **cloud-upload:** Delete uploaded file
- **database-modifier:** Revert schema changes
- **hubspot-connector:** Undo lead updates
- **social-scheduler:** Cancel scheduled posts

**Pros:** Prevents bad data/actions from reaching production
**Cons:** Not all skills support rollback; adds latency

---

## 5. Human-in-the-Loop Escalation

**When to use:** Critical decision points or when automatic recovery isn't safe

**How it works:**
- Pause the chain when a step fails
- Notify stakeholders (email, Slack, dashboard)
- Wait for human approval/decision
- User can: retry, skip, substitute, or abort
- Resume from that point

**Example:**
```
Chain: high-stakes-campaign
1. hubspot-connector → fetch high-value prospects → vip_prospects
2. email-automation → send executive email → delivery_report
   (on_error: escalate_to: ["marketing@company.com", "ceo@company.com"])
3. data-analysis → track executive engagement → metrics
```

If email fails, marketing and CEO are notified to decide next step.

**Configuration:**
- `escalate_to: [email_list]` — Who to notify
- `escalate_timeout: 1h` — How long to wait for decision
- `escalate_context: full|summary|none` — What info to share

**Notification includes:**
- Error message and logs
- Which step failed
- Suggested recovery options
- Link to approve/retry/skip/abort

**Pros:** Safeguards against critical failures; ensures correct handling of sensitive operations
**Cons:** Slow (waiting for human); requires monitoring

---

## Recovery Strategy Decision Tree

```
┌─ Step fails
│
├─ Is it a transient error? (network, timeout, rate limit)
│  └─ YES → Retry with backoff
│
├─ Is this step critical to final output?
│  ├─ NO → Skip and continue
│  └─ YES → Substitute skill or escalate
│
├─ Can we safely substitute with another skill?
│  ├─ YES → Substitute skill
│  └─ NO → Escalate to human
│
├─ Does the failed step modify state (send email, upload file)?
│  ├─ YES → Check if rollback is safe, then decide
│  └─ NO → Skip and continue
│
└─ For high-stakes operations (payments, compliance, executive comms)
   └─ Always escalate to human
```

---

## Example: Production-Grade Error Handling

```
Chain: customer-outreach-safe
1. hubspot-connector
   → fetch leads from "Enterprise" segment
   → prospects
   (retry: 3, backoff: exponential)

2. people-memories
   → enrich prospects with company data
   → enriched_list
   (skip_on_error: true, allow_null: true)

3. email-automation
   → send personalized email from enriched_list
   → delivery_report
   (on_error: escalate_to: ["marketing@company.com"])
   (retry: 2)
   (rollback_on_error: true)

4. data-analysis
   → measure opens, clicks, conversions from delivery_report
   → metrics
   (skip_on_error: true)

5. mission-control
   → log campaign_status and metrics
   → recorded
```

**What happens at each failure point:**
- Step 1 fails → Retry 3 times with backoff
- Step 2 fails → Skip, continue with null enrichment (best-effort)
- Step 3 fails → Retry 2 times; if still fails, escalate to marketing team for approval
- Step 4 fails → Skip, deliver report without metrics
- Step 5 fails → Chain aborts (can't log, notify team)

---

## Monitoring Failed Chains

Use **mission-control** to track errors:

```
/mission-control view failed-chains
/mission-control view chain-logs (chain: customer-outreach-safe)
/mission-control set-alert (on_error: true, notify: ops@company.com)
```

Logs include:
- Which step failed
- Error message
- Recovery action taken (retry, skip, substitute, escalate)
- Final outcome (success, partial success, failed)

---

## Testing Error Handling

Use dry-run mode to validate error recovery:

```
/orchestrate validate chain: customer-outreach-safe
/orchestrate simulate failure step: email-automation (strategy: escalate)
```

This tests what happens without actually running the chain.
