# Ethics and Legal Considerations

Guidelines for responsible web scraping.

## Legal Foundations

### Terms of Service

**Always check the website's ToS:**
- Most sites prohibit automated scraping
- Some explicitly allow it
- Others are ambiguous (requires judgment)

**What to look for:**
- Search for "scraping", "bot", "automated", "crawler"
- Check "Acceptable Use" or "Prohibited Activities" sections
- Contact site owner if unclear

**Common language:**
```
❌ "Automated access to our site is prohibited"
✅ "Scraping for non-commercial research is permitted"
❓ "Does not permit commercial scraping" (ambiguous for personal use)
```

### Copyright Considerations

**Data extracted may be copyrighted:**
- Article text, reviews, comments
- Photos, videos, artwork
- Data compilations (sometimes)

**Fair use guidelines:**
- Small excerpts for commentary/criticism
- Transformative use (e.g., analyzing trends)
- Non-commercial, educational research
- Do NOT copy entire works

**Best practices:**
- Attribute source material
- Link to original content
- Use minimal excerpts
- Don't republish full content
- When in doubt, ask permission

### robots.txt Compliance

**What it is:**
Text file at website root declaring scraping policy

**How to check:**
```bash
curl https://example.com/robots.txt
```

**Understand the directives:**
```
User-agent: *           # Applies to all bots
Disallow: /admin/       # Prohibited paths
Disallow: /private/     # Hidden content
Allow: /public/         # Explicitly allowed
Crawl-delay: 10         # Minimum seconds between requests
Request-rate: 1/10s     # 1 request per 10 seconds
```

**Legal status:**
- Not legally binding in most jurisdictions
- Generally considered industry standard
- Ignoring it can result in legal action
- Always respect clearly stated disallow rules

## Ethical Guidelines

### Rate Limiting

**Why it matters:**
- Excessive requests can crash servers
- Slows down service for legitimate users
- Bad faith scraping

**Implementation:**
```python
import time

for page in range(1, 100):
    # Scrape
    time.sleep(2)  # 2 seconds between requests
```

**Recommended delays:**
- Small sites: 2-5 seconds
- Medium sites: 1-2 seconds
- Major sites (Google, Wikipedia): 0.5-1 second
- If rate limited: 5+ seconds

### Identify Yourself

**Set appropriate User-Agent:**
```python
headers = {
    'User-Agent': 'Mozilla/5.0 (MyBot/1.0; +http://mysite.com/bot)'
}

response = requests.get(url, headers=headers)
```

**Why:**
- Transparency about automated access
- Allows site to contact you if needed
- Industry best practice

### Don't Scrape Protected Content

**Never scrape:**
- Login-protected pages (violates ToS)
- Private user data (privacy violation)
- Paywalled content (copyright violation)
- Personal information without consent

**Indicators of protected content:**
- Requires authentication
- License key needed
- "Private" or "Members Only"
- CAPTCHA or verification required

### Respect Server Resources

**Don't:**
- Scrape during peak traffic times
- Request images at full resolution if you need thumbnails
- Download entire video files (scrape metadata only)
- Cache-bust by adding random parameters

**Do:**
- Scrape during off-peak hours
- Batch requests efficiently
- Download only necessary resources
- Implement caching

## Common Scenarios

### Scenario: Scraping Wikipedia

**Status:** ✅ Generally permitted

**Reasoning:**
- Creative Commons license
- Explicitly allows data mining
- robots.txt allows it
- Educational use

**Example permission:**
```
User-agent: *
Allow: /

# Crawlers
User-agent: *
Allow: /w/api.php?
Disallow: /w/index.php?
```

### Scenario: Scraping LinkedIn

**Status:** ❌ Not permitted

**Reasoning:**
- Terms prohibit scraping
- Legal action history (Microsoft vs LinkedIn)
- Personal data concerns
- Competitive intelligence concern

**What happened:**
LinkedIn v. hiQ Labs (2022) — Court ruled hiQ could scrape public data, but LinkedIn still prohibits it in ToS.

### Scenario: Scraping Job Listings

**Status:** ⚠️ Depends on site

**Check each site:**
- Indeed: ✅ Permits scraping (has API)
- LinkedIn: ❌ Explicitly prohibited
- Glassdoor: ❌ Prohibited
- Company career pages: Usually ✅ Allowed

### Scenario: Scraping E-commerce Prices

**Status:** ⚠️ Depends on purpose and site

**For price comparison:**
- ✅ Google Shopping API
- ✅ Amazon Product API
- ⚠️ eBay (ask permission)
- ❌ Some retailers block scrapers

**Best practice:** Use official APIs when available

### Scenario: Research/Academic Use

**Status:** ✅ Usually permitted

**Considerations:**
- Non-commercial use
- Check university ethics board
- Credit sources
- Respect privacy (anonymize personal data)
- Ask permission if unclear

## Red Flags

Avoid these sites or use extreme caution:

1. **Financial services** — Heavily regulated, likely prohibited
2. **Personal data sites** — Privacy laws (GDPR, CCPA) apply
3. **Social networks** — Consistently prohibit scraping
4. **Paywalled sites** — Copyright concerns
5. **Government systems** — Potential security issues
6. **Healthcare data** — HIPAA and privacy concerns
7. **Real estate MLS** — Restricted licensing

## How to Get Permission

### Contact the Site Owner

**Template email:**
```
Subject: Request to scrape data from [sitename]

Hello,

I'm interested in scraping [specific data] from your website for
[purpose: research, analysis, etc.].

I will:
- Add 2+ second delays between requests
- Identify my scraper in User-Agent
- Respect robots.txt directives
- Not republish content without attribution
- Stop upon request

May I have permission to proceed?

Best regards,
[Your name]
[Contact info]
```

### Use Official APIs

Many sites provide APIs:
- Twitter → API v2
- GitHub → REST/GraphQL API
- Amazon → Product API
- YouTube → Data API
- Google → Various APIs

**Benefits:**
- Explicitly permitted
- More reliable
- Better documentation
- Rate limits are clear

## GDPR and Privacy Laws

### If scraping involves personal data:

**Obligations:**
- Only collect necessary data
- Clear privacy policy
- User consent (if applicable)
- Secure storage
- Delete on request
- Minimal retention

**Examples of personal data:**
- Names, email addresses
- Phone numbers
- Social media handles
- Behavioral data
- Cookies/tracking data

**Penalties for violations:**
- GDPR: Up to €20 million or 4% of revenue
- CCPA: Up to $7,500 per violation

### Safe practices:

```python
# Don't scrape
email_addresses = [...]  # Personal data

# Do scrape
company_name = "..."     # Public business info
job_titles = [...]       # Public information
product_reviews = [...]  # Publicly posted
```

## Responsible Scraping Checklist

- [ ] Checked website's Terms of Service
- [ ] Reviewed robots.txt file
- [ ] Verified scraping is allowed (or got permission)
- [ ] Understood copyright concerns
- [ ] Set appropriate User-Agent
- [ ] Implemented rate limiting (2+ seconds)
- [ ] Not scraping personal/protected data
- [ ] Have plan for handling errors
- [ ] Will respect blocking/rate limit responses
- [ ] Will identify myself if asked
- [ ] Understand legal risks in my jurisdiction
- [ ] Will stop if site requests it

## Resources

### Further Reading
- robots.txt specification: https://www.robotstxt.org/
- EFF on web scraping: https://www.eff.org/
- GDPR compliance: https://gdpr.eu/

### APIs Instead of Scraping
- https://rapidapi.com/
- https://www.programmableweb.com/
- Individual site API documentation

### Legal Questions
- Consult a lawyer for significant projects
- Check with university ethics board for research
- Industry groups may have guidelines
