# Research Output Formats

Templates for delivering research results. Match format to audience and purpose.

## Executive Summary

For decision-makers with limited time. Maximum 1 page.

### Template

```markdown
🔬 RESEARCH: [Topic]

⚡ BOTTOM LINE
[1-2 sentences: the direct answer to the question]

📊 CONFIDENCE: [High/Medium/Low]
[One sentence: why this confidence level]

KEY FINDINGS
• [Finding 1 with business implication]
• [Finding 2 with business implication]
• [Finding 3 with business implication]

⚠️ MAIN CAVEAT
[Single most important limitation or uncertainty]

🎯 RECOMMENDATION
[What to do with this information]
```

### Use When
- Time-constrained stakeholders
- Decision is urgent
- Detail will be provided separately
- Executive needs to act quickly

### Example

```markdown
🔬 RESEARCH: Should we adopt Kubernetes?

⚡ BOTTOM LINE
Kubernetes is industry standard for container orchestration with strong ecosystem, but has significant operational complexity. Adoption is increasing but requires dedicated DevOps expertise.

📊 CONFIDENCE: High
Based on multiple analyst reports, GitHub metrics, job market data, and case studies showing consistent findings.

KEY FINDINGS
• 68% of enterprises now use Kubernetes (2025 survey)
• DevOps hiring for K8s up 45% YoY
• Learning curve 3-6 months for team
• Cost: $150-500K first year for mid-sized company

⚠️ MAIN CAVEAT
Our team lacks existing container/DevOps expertise; adoption timeline would be longer than industry average.

🎯 RECOMMENDATION
Adopt incrementally: start with managed K8s service (EKS/GKE) and hire 1-2 experienced DevOps engineers.
```

---

## Standard Report

For most research requests. 2-5 pages. Balanced depth.

### Template

```markdown
🔬 DEEP RESEARCH: [Topic]

## Question
[Specific question being answered]

## Answer
[Direct answer — 2-3 sentences]

## Confidence: [Level]
[Why this confidence level; what would change it]

## Key Findings

### [Theme 1]
[Detailed findings with source attribution]
- Finding A — [Source, Tier X]
- Finding B — [Source, Tier X]

### [Theme 2]
[Detailed findings with source attribution]

## Contradictions & Uncertainties
[Where sources disagreed, what remains unclear, how disagreements were resolved]

## Gaps
[What couldn't be determined; what further research would reveal]

## Sources
[Numbered list with brief credibility notes]

## Methodology Note
[What was searched, date range, how sources were evaluated]
```

### Use When
- Standard depth needed
- Mixed audience (some technical, some not)
- Balanced between detail and accessibility
- Will be shared and discussed

### Example

```markdown
🔬 DEEP RESEARCH: React vs Vue for New Startup

## Question
Which front-end framework should we choose for a new startup: React or Vue?

## Answer
React is preferred for large teams/projects due to ecosystem maturity and hiring pool, while Vue offers faster learning curve for small teams. Choice depends on team size, hiring market, and project complexity.

## Confidence: High
Multiple sources (GitHub metrics, job market, surveys, developer opinions) point to consistent tradeoffs.

## Key Findings

### Ecosystem & Community
- React: 200K+ GitHub stars, 10+ major UI libraries, extensive tooling
- Vue: 200K+ GitHub stars, more unified ecosystem, fewer options
- React community larger but more fragmented

### Learning Curve
- Vue: Generally considered faster to learn (2-4 weeks to productive)
- React: Steeper learning curve (4-8 weeks), especially JSX and state management
- Both well-documented

### Job Market
- React: 3.5x more jobs than Vue (LinkedIn, Glassdoor data)
- React salary ~3% higher on average
- Vue skills harder to find in most markets

### Performance
- Comparable performance for most applications
- React slightly better for very large applications (1000+ components)
- Vue better for small-to-medium applications

## Contradictions & Uncertainties
All sources agree on tradeoffs; disagree on which matters more. Developer preference surveys show ~60% prefer Vue for ease, but job market favors React.

## Gaps
- Limited data on long-term maintenance costs between frameworks
- Startup success rates by framework choice (confounded by team quality)

## Sources
1. GitHub trends (official data, Tier 1)
2. Stack Overflow 2025 survey (Tier 2)
3. State of JS 2025 (community survey, Tier 3)
4. LinkedIn job trends (official data, Tier 1)
5. Various blog posts (Tier 3-4, consensus findings)

## Methodology Note
Searched GitHub trends, Stack Overflow surveys, job boards, developer blogs. Weighted GitHub/survey data (Tier 1-2) heavier than blog opinions (Tier 3-4).
```

---

## Academic/Comprehensive

For critical decisions or when methodology matters. 10+ pages. Full documentation.

### Template

```markdown
# Research Report: [Topic]

## Abstract
[Full summary of question, method, findings, conclusion — 200 words max]

## Research Question
[Precise formulation; what exactly are we answering?]

## Methodology

### Search Strategy
[Databases searched, queries used, date ranges, filters applied]

### Inclusion/Exclusion Criteria
[What sources were considered; what was explicitly excluded and why]

### Evaluation Framework
[How sources were assessed; credibility criteria used]

## Findings

### [Section by theme]
[Detailed findings with full citations and evidence]

### [Section by theme]
[Detailed findings with full citations and evidence]

## Analysis

### Synthesis
[How findings connect; what patterns emerge]

### Contradictions
[Detailed analysis of disagreements between sources; how resolved]

### Confidence Assessment
[Systematic evaluation of certainty for each finding]

## Limitations
[What this research cannot answer; scope limitations]

## Conclusion
[Final answer with appropriate caveats; implications]

## References
[Full academic citations]

## Appendix
[Search logs, evaluation notes, raw data, additional context]
```

### Use When
- High-stakes decision (financial, hiring, strategic)
- Methodology will be questioned
- Need to publish findings
- Building on this research later
- Regulatory or compliance context

---

## Working Document

For research that continues or will be built upon. Living document format.

### Template

```markdown
# [Topic] — Research Notes

**Status**: [In progress / Complete / Needs more]
**Last updated**: [date]
**Confidence**: [Current level]
**Owner**: [Who's responsible]

## Current Answer
[Best answer so far]

## What We Know
- [Finding] — [source] — [confidence] — [date found]
- [Finding] — [source] — [confidence]

## Open Questions
- [ ] [Question still unanswered]
- [ ] [Thing that needs verification]
- [ ] [Area needing deeper investigation]

## Sources Consulted
| Source | Key Finding | Tier | Credibility | Notes |
|--------|-------------|------|------------|-------|

## Search Log
[Running log of queries, results, what worked, what didn't]

## Next Steps
[What would improve this research; what to investigate next]

## Decisions Made
[Why we went one direction instead of another]
```

### Use When
- Research is ongoing
- Multiple people contributing
- Will be revisited and updated
- Team needs to continue work
- Collaborative research

---

## Quick Answer

For simple factual questions. 3-5 lines. Only for straightforward facts.

### Template

```markdown
**Q**: [Question]
**A**: [Direct answer — 1-2 sentences]

**Source**: [Single best source]
**Confidence**: [High/Medium/Low]
**Date**: [When researched]
```

### Use When
- Simple factual question with clear answer
- No contradictions or nuance needed
- Single reliable source sufficient
- Quick reference needed

### Example

```markdown
**Q**: What Python version should we target?

**A**: Python 3.10+ for new projects; 3.8 minimum for compatibility. Python 3.12 recommended for new projects (stable since Oct 2023).

**Source**: Python.org official docs
**Confidence**: High
**Date**: 2026-03-21
```

---

## Format Selection Guide

| Situation | Format |
|-----------|--------|
| Decision maker needs quick answer | Executive Summary |
| Team making a decision | Standard Report |
| High-stakes decision, will be questioned | Academic/Comprehensive |
| Collaborative, ongoing research | Working Document |
| Simple fact lookup | Quick Answer |
| Publishing research, external audience | Academic/Comprehensive |

## Tips for All Formats

1. **Lead with the answer**, not the methodology
2. **Quantify uncertainty** — ranges, not point estimates
3. **State limitations** — what this analysis can't tell you
4. **Attribute everything** — never unattributed claims
5. **Link to sources** — make it easy to verify
6. **Date your research** — internet changes fast
7. **Recommend next steps** — what would strengthen conclusions
