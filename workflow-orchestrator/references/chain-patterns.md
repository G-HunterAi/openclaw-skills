# Chain Patterns — Reusable Pipeline Templates

Use these templates as starting points. Customize skill names, queries, and email addresses to fit your needs.

## 1. Research Pipeline

**Use case:** Turn a question into a comprehensive research report delivered to stakeholders.

```
Chain: research-report
1. web-scraper → search for "[TOPIC]" and collect articles → raw_articles
2. in-depth-research → synthesize findings from raw_articles → synthesis
3. data-analysis → extract statistics, trends, and insights from synthesis → analysis
4. email-automation → send analysis report to [EMAIL] with subject "Research: [TOPIC]" → delivered
```

**Customization:**
- Replace `[TOPIC]` with the research question
- Replace `[EMAIL]` with recipient address
- Adjust skill order if you need different data sources (e.g., add `hubspot-connector` before `web-scraper` to research competitors)

**Expected output:** Email with comprehensive research summary.

---

## 2. Content Creation Pipeline

**Use case:** Produce polished social/marketing content from concept to upload.

```
Chain: video-content
1. image-gen → create [COUNT] images for "[CONCEPT]" → images
2. remotion-video-toolkit → assemble images into video for "[TOPIC]" using images → video_raw
3. ffmpeg-video-editor → add transitions, music "[SONG_NAME]", effects to video_raw → video_polished
4. cloud-upload → upload video_polished to [PLATFORM] with description "[DESCRIPTION]" → upload_result
```

**Customization:**
- `[COUNT]`: Number of images (typically 3-10)
- `[CONCEPT]`: Visual concept for image generation
- `[TOPIC]`: Video title
- `[SONG_NAME]`: Background music
- `[PLATFORM]`: YouTube, TikTok, Instagram, etc.
- `[DESCRIPTION]`: Video description for platform

**Expected output:** Published video with metrics.

---

## 3. Business/CRM Pipeline

**Use case:** Generate leads, enrich data, and launch targeted outreach campaigns.

```
Chain: lead-nurture
1. hubspot-connector → fetch leads from segment "[SEGMENT]" → prospects
2. people-memories → enrich prospects with company data → enriched_list
3. email-automation → send personalized email "[TEMPLATE]" to enriched_list → delivery_report
4. data-analysis → measure open rates, clicks, and responses from delivery_report → metrics
5. mission-control → log campaign metrics and next steps → logged
```

**Customization:**
- `[SEGMENT]`: HubSpot segment (e.g., "Enterprise Prospects", "Trial Users", "Churned Customers")
- `[TEMPLATE]`: Email template name or ID in email-automation skill

**Expected output:** Campaign delivery report and engagement metrics logged in mission-control.

---

## 4. SEO Pipeline

**Use case:** Research keywords, analyze competitors, draft optimized content, publish.

```
Chain: seo-optimization
1. web-scraper → research top 10 results for "[KEYWORD]" → competitor_data
2. data-analysis → analyze competitor content structure, backlinks, keywords from competitor_data → seo_analysis
3. content-generator → draft SEO-optimized article using seo_analysis with word count [WORDS] → draft_article
4. in-depth-research → fact-check and enhance draft_article with recent data → verified_article
5. blog-publisher → publish verified_article to "[BLOG_URL]" with tags "[TAGS]" → published
```

**Customization:**
- `[KEYWORD]`: Target search term
- `[WORDS]`: Article length (e.g., 1500, 2500)
- `[BLOG_URL]`: Your blog platform
- `[TAGS]`: Relevant SEO tags

**Expected output:** Published blog post optimized for search engines.

---

## 5. Social Media Pipeline

**Use case:** Plan, create, and schedule social content across multiple platforms.

```
Chain: social-content
1. trend-analyzer → identify trending topics in "[NICHE]" → trends
2. content-generator → create [COUNT] social media post ideas from trends → post_ideas
3. image-gen → generate image for each post_idea → post_media
4. social-scheduler → schedule posts with post_ideas and post_media to [PLATFORMS] for [DATE] → schedule_confirmation
5. data-analysis → forecast reach, engagement, and growth from schedule_confirmation → forecast
```

**Customization:**
- `[NICHE]`: Your industry or topic (e.g., "AI startups", "fitness", "cybersecurity")
- `[COUNT]`: Number of posts (e.g., 5, 10)
- `[PLATFORMS]`: Twitter, LinkedIn, Instagram, TikTok, etc.
- `[DATE]`: Publication date or schedule spread

**Expected output:** Scheduled social media posts with engagement forecast.

---

## 6. Data Processing Pipeline

**Use case:** Ingest raw data, clean it, analyze, and create visualization/report.

```
Chain: data-report
1. file-importer → load data from "[FILE_PATH]" or "[DATA_SOURCE]" → raw_data
2. data-cleaner → normalize, deduplicate, validate raw_data → clean_data
3. data-analysis → calculate metrics, trends, and anomalies from clean_data → analysis
4. visualization-generator → create charts and graphs from analysis → visualizations
5. report-generator → assemble analysis and visualizations into report → report
6. email-automation → send report to [STAKEHOLDERS] with subject "[SUBJECT]" → delivered
```

**Customization:**
- `[FILE_PATH]`: CSV, JSON, or database connection
- `[DATA_SOURCE]`: API endpoint or database query
- `[STAKEHOLDERS]`: Email list of recipients
- `[SUBJECT]`: Report title

**Expected output:** Professional data report delivered to stakeholders.

---

## Quick Reference

| Pipeline | Input | Output | Duration |
|----------|-------|--------|----------|
| Research | Topic/question | Email report | 10-30 min |
| Content Creation | Concept | Published video | 15-45 min |
| CRM/Leads | Segment filter | Delivered campaigns + metrics | 5-15 min |
| SEO | Keyword | Published blog post | 20-60 min |
| Social Media | Niche topic | Scheduled posts + forecast | 10-25 min |
| Data Processing | Raw data file | Email report + visualizations | 5-20 min |

---

## Tips for Custom Chains

1. **Start simple:** Use 2-3 steps before building complex 5+ step chains
2. **Test with small data:** Use sample data or limited queries in dry-run mode first
3. **Name outputs clearly:** Use descriptive variable names like `research_findings` instead of `data1`
4. **Add error handling:** Plan for skill failures — which step might fail, and what's the fallback?
5. **Monitor execution:** Use mission-control to watch chains run and troubleshoot issues
6. **Save your chains:** Once tested, save as named workflows for reuse with `/orchestrate save chain`
