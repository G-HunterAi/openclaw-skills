---
name: workflow-orchestrator
version: 1.0.0
description: >
  Chain multiple AI skills into automated multi-step workflows. Define pipelines that pass outputs between skills — research feeds analysis, analysis feeds reports, reports feed email. Use this skill whenever the user wants to: run a multi-step process, create a pipeline, chain tasks together, automate a sequence of actions, build a workflow, or says "do X then Y then Z." Also trigger when phrases like "pipeline", "workflow", "chain", "sequence", "automate these steps", or "end-to-end" appear.
author: G-HunterAi
license: MIT
tags: [orchestration, workflow, pipeline, automation, chaining]
platforms: [all]
category: infrastructure
metadata:
  clawdbot:
    emoji: "🔗"
---

# Workflow Orchestrator

Chain AI skills into multi-step automated workflows. Define pipelines where one skill's output becomes the next skill's input. Turn "research this, analyze that, email the summary" into a repeatable, saveable workflow.

## When to Use / When NOT to Use

**USE workflow-orchestrator when:**
- The user wants to run a multi-step process (research, then analyze, then report)
- Building a repeatable pipeline or workflow
- Tasks require sequential execution with data handoff between steps
- The user says "do X then Y then Z" or mentions "pipeline", "workflow", "chain", "sequence", or "end-to-end"
- Combining outputs from multiple skills into a single result

**DON'T use workflow-orchestrator when:**
- The task is a single skill invocation (just call the skill directly)
- Real-time streaming or continuous processing is needed
- Every step requires human approval (use mission-control for workflow governance instead)

## Prerequisites

No external dependencies. Works with any installed skills from the G-HunterAi ecosystem or community skill library.

## Quick Start

Define a chain using simple step-by-step syntax:

```
Chain: customer-research
1. web-scraper → fetch "competitor analysis Q1 2026" → raw_data
2. data-analysis → identify top 5 trends from raw_data → findings
3. email-automation → send findings to marketing@company.com → confirmation
```

Run it:
```
/orchestrate chain: customer-research
```

The orchestrator executes each step in order, passing outputs as inputs to the next step.

## Core Concepts

**Steps:** Individual skill invocations. Each step has a name, skill to call, inputs, and output variable.

**Chains:** Ordered sequences of steps that execute in order. Each step waits for the previous step to complete.

**Handoffs:** The output from step N becomes available as input for step N+1. Reference outputs using `$step_name`.

**Error Recovery:** When a step fails, choose: retry the step, skip and continue, substitute a backup skill, or abort the entire chain.

## Chain Syntax

Write chains in human-readable format:

```
Chain: [chain-name]
1. [skill-name] → [action] → [output_variable]
2. [skill-name] → [action using $previous_output] → [new_output]
3. [skill-name] → [action] → [final_result]
```

**Elements:**
- `[chain-name]`: Unique identifier for this workflow
- `[skill-name]`: Installed skill to invoke (e.g., `web-scraper`, `data-analysis`)
- `[action]`: What to ask the skill to do
- `[output_variable]`: Variable name to store the result (use `$variable_name` to reference in later steps)

## Core Usage Examples

### Research Pipeline
Chain user's query through multiple research tools, then email the digest:

```
Chain: research-digest
1. web-scraper → search for "AI governance trends 2026" → raw_articles
2. in-depth-research → synthesize findings from raw_articles → synthesis
3. data-analysis → extract key statistics from synthesis → analysis
4. email-automation → send analysis report to team → delivered
```

Result: A complete research digest synthesized from web sources and delivered automatically.

### Content Creation Pipeline
Generate images, produce videos, edit and polish, then upload:

```
Chain: video-content
1. image-gen → create 5 social media thumbnails for "Tech Talk Ep 42" → thumbnails
2. remotion-video-toolkit → build video intro using thumbnails → video_frames
3. ffmpeg-video-editor → add transitions, music, effects to video_frames → polished_video
4. cloud-upload → upload polished_video to company YouTube → publish_confirmation
```

Result: Fully produced social video ready for posting.

### Business/CRM Pipeline
Pull leads from CRM, enrich data, and launch outreach:

```
Chain: lead-nurture
1. hubspot-connector → fetch new leads from "Enterprise" segment → prospects
2. people-memories → enrich prospects with firmographic data → enriched_list
3. email-automation → personalized outreach to enriched_list → delivery_report
4. data-analysis → measure open rates and engagement → metrics
```

Result: Automated B2B outreach campaign with enriched prospect data.

## Advanced Usage

### Conditional Branching
Execute different steps based on earlier results:

```
Chain: smart-research
1. web-scraper → fetch market data → raw_data
2. data-analysis → identify trend strength → analysis
3. IF analysis.trend_strength > 0.8 THEN
     → deep-research → analyze thoroughly → deep_findings
   ELSE
     → summary-generator → quick overview → deep_findings
4. email-automation → send deep_findings to execs → sent
```

### Parallel Execution
Run multiple research streams simultaneously, then merge:

```
Chain: multi-market-research
1a. web-scraper → research US market → us_data
1b. web-scraper → research EU market → eu_data
2. data-analysis → compare us_data and eu_data → comparison
3. email-automation → send comparison report → delivered
```

### Saved Workflows
Save chains for reuse:

```
/orchestrate save chain: research-digest
/orchestrate run chain: research-digest (with params: query="blockchain regulation")
```

### Scheduled Workflows
Combine with mission-control to run pipelines on a schedule:

```
/orchestrate schedule chain: customer-research (every Monday at 9am)
```

Runs the same workflow automatically every week, tracking results in mission-control.

## Works Well With

- **mission-control**: Track pipeline progress, view execution logs, set up alerts
- **agent-memory**: Store workflow results, build knowledge base from pipeline outputs
- Every other skill in the ecosystem: workflow-orchestrator is the hub that connects all skills

## Error Handling

| Error | Cause | Fix |
|-------|-------|-----|
| Skill not found | Referenced skill is not installed | Install the missing skill via ClawHub or check spelling |
| Chain validation failed | Output type of step N doesn't match input type of step N+1 | Review chain definition; insert a doc-converter step if format mismatch |
| Step timeout | A skill in the chain took too long | Set per-step timeout with `--timeout 120s` or break into smaller steps |
| Partial completion | Chain failed mid-execution | Check `chain.log` for the failing step; use `--resume` to restart from that point |
| Circular dependency | Chain references itself or creates a loop | Review chain definition for self-references |

## Dry-Run Mode

Test a chain without executing it:

```
/orchestrate validate chain: research-digest
```

Validates:
- All referenced skills are installed
- Variable references are correct
- No circular dependencies
- Each step's output type matches the next step's input type

Use dry-run before deploying a chain to production.

## Troubleshooting

**"Skill not found: web-scraper"**
- Install the skill: `/install web-scraper`
- Or substitute with a similar skill: `news-aggregator` instead of `web-scraper`

**"Variable $raw_data not found in step 2"**
- Check the variable name from step 1: did you store it as `raw_data` or something else?
- Use the exact output variable name from the previous step

**"Chain timed out after 30 minutes"**
- The chain took too long. Either:
  - Run fewer steps in parallel
  - Reduce data size or complexity
  - Split into multiple smaller chains
  - Increase timeout: `/orchestrate run chain: research-digest (timeout: 120 minutes)`

**"Step 2 failed with error: incompatible input"**
- Step 1 produced output in JSON; Step 2 expects CSV
- Add a transform step between them, or use a different skill
