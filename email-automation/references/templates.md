# Email Templates

Ready-to-use templates for common email workflows. Customize these with your own details and personalization.

## Template 1: Follow-Up Email

**Use case**: Following up after a meeting, call, or previous email.

```
Subject: Quick follow-up on [TOPIC]

Hi [NAME],

I wanted to follow up on our conversation about [TOPIC] on [DATE].

[Your message - 2-3 sentences covering]:
- Key point discussed
- Next step or action item
- Timeline for follow-up

Please let me know if you have any questions or if there's anything else I can help with.

Best regards,
[YOUR NAME]
[YOUR TITLE]
[YOUR CONTACT INFO]
```

**Personalization variables**:
- `[NAME]` — recipient's first name
- `[TOPIC]` — discussion topic
- `[DATE]` — meeting date
- `[YOUR NAME]`, `[YOUR TITLE]` — your details

---

## Template 2: Research Digest / Newsletter

**Use case**: Sending curated findings, news, or research to a distribution list.

```
Subject: Weekly Digest: [TOPIC] — [DATE RANGE]

Hi [NAME],

Here's this week's top findings on [TOPIC]:

**1. [FINDING 1 TITLE]**
[1-2 sentence summary]
→ [Link or source]

**2. [FINDING 2 TITLE]**
[1-2 sentence summary]
→ [Link or source]

**3. [FINDING 3 TITLE]**
[1-2 sentence summary]
→ [Link or source]

---

**Key Insight**: [One sentence takeaway]

Have any thoughts or findings to add? Reply to this email.

Best regards,
[YOUR NAME]
```

**Personalization**:
- Create a version per recipient with their `[NAME]`
- Customize findings based on their interests
- Vary "Key Insight" for different audiences

---

## Template 3: Introduction / Cold Outreach

**Use case**: Introducing yourself, product, or opportunity to a new contact.

```
Subject: [Your company/topic] × [Their company/interest]

Hi [NAME],

I noticed you [RELEVANT ACTION: blog post / LinkedIn post / shared interest] about [TOPIC].

I'm [YOUR NAME] at [COMPANY]. We help [TARGET AUDIENCE] with [VALUE PROP].

Given your interest in [TOPIC], I thought you might find our recent work on [RELEVANT WORK] interesting.

[Include 1-2 sentences on why they specifically should care]

No pressure—happy to chat anytime. Feel free to reply or book time [CALENDAR LINK] if you'd like to explore further.

Best regards,
[YOUR NAME]
[YOUR TITLE]
[COMPANY]
[CONTACT]
```

**Key elements**:
- Specific observation (not generic)
- Clear value proposition
- Relevant work/case study
- Low-pressure CTA
- Calendar link (optional)

---

## Template 4: Notification / Alert Email

**Use case**: Alerting users to system events, changes, or important updates.

```
Subject: [ACTION REQUIRED / FYI]: [DESCRIPTION]

Hi [NAME],

[HEADLINE]: [Brief description of what happened]

**What changed:**
[Bullet point 1]
[Bullet point 2]
[Bullet point 3]

**What you need to do:**
[Action 1]
[Action 2]

**Questions?**
Contact us at [SUPPORT EMAIL] or [SUPPORT LINK]

Timeline: [If applicable, when does this take effect?]

Best regards,
[TEAM NAME]
```

**Variations**:
- System downtime notice
- Policy change notification
- Account security alert
- Workflow status update

---

## Template 5: Meeting Confirmation / Calendar Invite

**Use case**: Confirming meeting details and sending calendar invite.

```
Subject: Meeting Confirmed: [MEETING TITLE] — [DATE & TIME]

Hi [NAME],

Thanks for confirming! Here are the details for our upcoming meeting:

📅 **Date & Time**: [FULL DATE AND TIME] ([TIMEZONE])
📍 **Location**: [ZOOM LINK / IN-PERSON ADDRESS]
⏱️ **Duration**: [30/60/90 minutes]

**Agenda:**
[Topic 1 — X minutes]
[Topic 2 — X minutes]
[Topic 3 — X minutes]

**Before we meet:**
[Preparation task 1]
[Preparation task 2]

Calendar invite attached. Reply if you have any questions or need to reschedule.

Looking forward to chatting!

Best regards,
[YOUR NAME]
[YOUR TITLE]
```

---

## Template 6: Thank You Email

**Use case**: Following up after a meeting, collaboration, or feedback.

```
Subject: Thanks for [ACTION/MEETING]

Hi [NAME],

I wanted to say thank you for [SPECIFIC ACTION: taking the time to meet / sharing your feedback / collaborating on PROJECT].

Our conversation about [SPECIFIC POINT] was particularly helpful, and it's given me some great ideas for [NEXT STEP].

[Optional: Share one specific insight or outcome from the interaction]

Let's stay in touch! [OPTIONAL: Suggest next step or connection point]

Best regards,
[YOUR NAME]
```

---

## Best Practices for Templates

### Before Sending:

✅ **Do:**
- Personalize recipient name and details
- Proofread for grammar and tone
- Add specific details (dates, metrics, names)
- Use clear subject line (no vague "Hello" or "Quick question")
- Keep to 200-300 words (scannable on mobile)
- Include clear CTA (reply, click link, schedule)

❌ **Don't:**
- Send the same email to multiple people without personalization
- Use placeholder text by mistake
- Make it longer than necessary
- Use overly casual or overly formal tone
- Forget signature with contact info
- Send at odd hours (aim for 9-11 AM workday time)

### Subject Line Checklist

**Good subject lines include:**
- Specific topic or keyword
- Personal element (name, reference)
- Urgency or relevance (optional)
- No spam trigger words: "FREE", "URGENT", "ACT NOW", "$$"

**Examples:**
- ✓ "Quick follow-up on Q2 planning — Jane"
- ✓ "Your feedback on the redesign"
- ✓ "Coffee next week?"
- ✗ "Hello" (too vague)
- ✗ "FREE OPPORTUNITY!!" (spam-like)

### Personalization Variables

Replace these in templates:

```
[NAME]           → recipient's name (Jane, John, etc.)
[FIRST_NAME]     → first name only
[COMPANY]        → their company name
[TOPIC]          → discussion/project topic
[DATE]           → specific date (March 15, 2025)
[TIME]           → specific time (2 PM ET)
[TIMEZONE]       → timezone (ET, PT, UTC)
[LINK]           → URL to resource
[YOUR NAME]      → your full name
[YOUR TITLE]     → your job title
[CONTACT]        → your email, phone, etc.
```

### HTML Templates

To send HTML-formatted emails:

```python
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

msg = MIMEMultipart("alternative")
html = """
<html>
  <body>
    <p>Hi <b>{name}</b>,</p>
    <p>Here's a link: <a href="{link}">Click here</a></p>
  </body>
</html>
"""
msg.attach(MIMEText(html, "html"))
```

### Using Templates with email-automation skill

Example prompt:

```
Send an email using Template 3 (Cold Outreach) with:
- Recipient: alice@company.com
- [NAME]: Alice
- [TOPIC]: AI automation
- [COMPANY]: TechCorp
- [RELEVANT WORK]: Case study on email automation
- [CALENDAR LINK]: calendly.com/me

[Show draft to me before sending]
```

The skill will:
1. Fill in all personalization variables
2. Show draft for approval
3. Wait for "send" confirmation
4. Send only after explicit approval

---

## Template Customization Tips

### For Different Industries:

**B2B SaaS**: Emphasize ROI, metrics, team collaboration
**Nonprofit**: Emphasize impact, mission, community
**Agency**: Emphasize portfolio, case studies, results
**Consulting**: Emphasize expertise, network, strategy

### For Different Tones:

**Formal**: Full title, proper greeting, professional closing
**Casual**: First names, conversational, friendly emoji (light use)
**Urgent**: Clear deadline, action items, simple CTA
**Nurturing**: Story-driven, value-first, relationship-building

### For Follow-Up Sequences:

**Email 1** (Day 1): Introduction
**Email 2** (Day 4): Gentle reminder with new angle
**Email 3** (Day 7): Final outreach with clear CTA

---

## Templates by Use Case

| Use Case | Template | Key Focus |
|----------|----------|-----------|
| After meeting | Follow-Up | Recap, next steps, timeline |
| News/updates | Digest | Curated findings, insights |
| New prospect | Cold Outreach | Specific observation, low pressure |
| System issue | Notification | What happened, what to do |
| Meeting setup | Confirmation | Logistics, agenda, prep |
| Appreciation | Thank You | Specific detail, maintain connection |
