# G-HunterAi Skill Catalog

Quick reference for all available skills. Use this to determine which skills to chain together.

| Skill Name | Category | Input Type | Output Type | Common Chain Position | Purpose |
|---|---|---|---|---|---|
| **web-scraper** | Data Acquisition | URL / Search query | Raw HTML / JSON articles | Start | Fetch web content, articles, and data |
| **news-aggregator** | Data Acquisition | Topic / News query | Curated articles list | Start | Aggregate news from multiple sources |
| **api-fetcher** | Data Acquisition | API endpoint | JSON data | Start | Fetch data from REST APIs |
| **hubspot-connector** | CRM | Segment filter / Contact ID | Lead list / Contact data | Start | Pull leads, contacts, or companies from HubSpot |
| **salesforce-connector** | CRM | SOQL query / Account ID | Record data | Start | Fetch opportunities, accounts, or contacts |
| **people-memories** | Enrichment | Contact list / Company names | Enriched profiles | Middle | Add company data, firmographics, and person data |
| **firmographic-lookup** | Enrichment | Company name | Company data | Middle | Enrich with company size, industry, funding |
| **data-analysis** | Analysis | Dataset / Metrics | Analysis report | Middle | Extract trends, statistics, insights |
| **statistical-analyzer** | Analysis | Numerical data | Statistical summary | Middle | Perform statistical tests and analysis |
| **ml-analyzer** | Analysis | Training data | ML model results | Middle | Predictive modeling and classification |
| **in-depth-research** | Analysis | Topic / Document | Synthesized findings | Middle | Deep research and fact-gathering |
| **trend-analyzer** | Analysis | Market/Topic data | Trend report | Middle | Identify trends and patterns |
| **sentiment-analyzer** | Analysis | Text content | Sentiment scores | Middle | Analyze tone and sentiment |
| **content-generator** | Content Creation | Topic / Template | Draft text | Middle | Generate articles, emails, copy |
| **image-gen** | Content Creation | Description / Prompt | Image file | Middle | Generate images from text prompts |
| **design-template** | Content Creation | Template name | Design layout | Middle | Apply design templates to content |
| **remotion-video-toolkit** | Content Creation | Images / Scenes | Video file | Middle | Programmatic video creation |
| **ffmpeg-video-editor** | Content Creation | Video file | Edited video | Middle | Video editing, transitions, effects |
| **video-compiler** | Content Creation | Video clips | Compiled video | Middle | Combine and compress video segments |
| **blog-publisher** | Publishing | Article text | Published URL | End | Publish to blogs or CMS |
| **social-scheduler** | Publishing | Post content | Schedule confirmation | End | Schedule social media posts |
| **email-automation** | Publishing | Email content / Recipients | Delivery report | End | Send emails at scale |
| **notification-service** | Publishing | Message / Recipients | Send confirmation | End | Send Slack, SMS, or push notifications |
| **webhook-sender** | Publishing | Webhook data | HTTP response | End | Trigger external webhooks/APIs |
| **cloud-upload** | Publishing | File / Platform | Upload URL | End | Upload to cloud storage or platforms |
| **database-modifier** | Publishing | SQL / Data | Query result | End | Insert or update database records |
| **visualization-generator** | Presentation | Data / Chart type | Chart image | Middle/End | Create charts, graphs, dashboards |
| **report-generator** | Presentation | Data + template | PDF/HTML report | Middle/End | Assemble professional reports |
| **file-importer** | Data Processing | File path / URL | Raw data | Start | Load CSV, JSON, or Excel files |
| **data-cleaner** | Data Processing | Raw dataset | Clean dataset | Middle | Normalize, deduplicate, validate data |
| **csv-converter** | Data Processing | Data object | CSV file | Middle | Convert data to CSV format |
| **json-formatter** | Data Processing | Raw data | Formatted JSON | Middle | Restructure and format JSON |
| **mission-control** | Monitoring | Workflow status | Log entry | End | Log workflow progress and results |
| **scheduled-tasks** | Scheduling | Cron expression | Schedule confirmation | Meta | Schedule chains to run on schedule |
| **slack-integration** | Communication | Message | Slack notification | End | Send to Slack channels |
| **microsoft-teams** | Communication | Message | Teams notification | End | Post to Microsoft Teams |

---

## Common Chain Patterns by Skill

### Data Acquisition → Analysis → Report
```
web-scraper → data-analysis → report-generator → email-automation
```

### CRM → Enrichment → Outreach
```
hubspot-connector → people-memories → email-automation → mission-control
```

### Content Creation
```
image-gen → remotion-video-toolkit → ffmpeg-video-editor → cloud-upload
```

### Research & Synthesis
```
web-scraper → in-depth-research → data-analysis → report-generator → email-automation
```

### Social Media Planning
```
trend-analyzer → content-generator → image-gen → social-scheduler
```

### Data Processing Pipeline
```
file-importer → data-cleaner → data-analysis → visualization-generator → report-generator
```

---

## Input/Output Type Compatibility

**Most skills output one of these types:**
- `JSON` — Structured data (lists, objects, metrics)
- `Text` — Strings, articles, summaries
- `CSV` — Tabular data
- `HTML` — Web content
- `File` — Images, videos, PDFs, etc.
- `Confirmation` — Status/success indicator

**Make sure step N's output type matches step N+1's input type:**
- If web-scraper outputs HTML, data-analysis must accept HTML input
- If data-analysis outputs JSON metrics, report-generator must accept JSON
- Use transform steps (json-formatter, csv-converter) if types don't match

---

## Skill Selection Tips

**For research workflows:** Start with web-scraper, news-aggregator, or api-fetcher

**For CRM workflows:** Start with hubspot-connector or salesforce-connector

**For content creation:** Start with image-gen or content-generator

**For publishing:** End with email-automation, social-scheduler, cloud-upload, or blog-publisher

**For monitoring:** End with mission-control to log results

**For transformations:** Use data-cleaner, json-formatter, or csv-converter in the middle

---

## Availability Status

All skills listed are actively maintained and available in the G-HunterAi ecosystem. Use `/install [skill-name]` to add any skill to your account.

For custom chains, check `/orchestrate validate chain: [name]` to ensure all referenced skills are installed before running.
