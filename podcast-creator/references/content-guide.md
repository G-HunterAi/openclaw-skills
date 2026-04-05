# Podcast Creator - Content Guide & Templates

## Content Preparation & Writing

### Content Types NotebookLM Accepts

- Text files and documents
- Google Docs (linked)
- PDFs
- Web URLs
- Pasted text directly

### Content Structure for Best Results

For natural-sounding audio, write content in a conversational style:

```markdown
# Episode Title: [Your Topic]

## Introduction

Hey listeners! I'm excited to talk about [topic] today. Here's what we'll cover:
- Point 1
- Point 2
- Point 3

## Main Content

[Write in conversational, first-person tone as if speaking directly to the listener]

Rather than: "The advantages of X are..."
Use: "One thing I've noticed about X is..."

[Include specific examples and anecdotes to keep it engaging]

## Key Takeaways

So here are the main things to remember:
1. [Takeaway 1]
2. [Takeaway 2]
3. [Takeaway 3]

Thanks for listening! [Call to action or next episode preview]
```

### Writing Tips for Audio Generation

✅ **Do:**
- Use conversational, natural language
- Include questions and rhetorical devices
- Break complex ideas into smaller pieces
- Add specific examples and stories
- Include speaker transitions ("Now let's talk about...")

❌ **Don't:**
- Use bullet points exclusively
- Write in extremely formal academic style
- Include technical jargon without explanation
- Make paragraphs too long (keep under 100 words each)
- Use special characters or formatting that doesn't read aloud

---

## Episode Structure Templates

### Standard Format (10-15 minutes)

```
[0:00-0:30] INTRO
  - Greeting and episode title
  - What listeners will learn
  - Special segments preview

[0:30-1:00] TOPIC PREVIEW
  - Quick overview of main topics
  - Why this episode matters

[1:00-10:00] MAIN CONTENT (3-4 segments)
  - Segment 1: [Topic] (3 min)
  - Segment 2: [Topic] (3 min)
  - Segment 3: [Topic] (3 min)
  - Optional: Interview/guest content

[10:00-12:00] KEY TAKEAWAYS & DISCUSSION
  - Summary of main points
  - Listener call-to-action

[12:00-12:30] OUTRO
  - Thank you for listening
  - Next episode preview
  - Subscribe/follow links
  - Contact information
```

### Episode Types

**Weekly Briefing**
- Activity summary for the week
- Lessons learned
- Previews for next week
- Great for autonomous agents/solo podcasters

**Technical Tips**
- Deep dive into one tool or technique
- Step-by-step walkthroughs
- Pro tips and gotchas
- Q&A from community

**Interview/Panel**
- Conversation with guests
- Multiple perspectives
- Q&A section
- Best for collaborative shows

**Story/Narrative**
- Detailed storytelling
- Case studies and examples
- Lessons extracted
- Highly engaging format

---

## Cover Art Design Guide

### Specifications

- **Size:** 3000x3000px (minimum 1400x1400px)
- **Format:** JPEG or PNG
- **Style:** Bold, readable at thumbnail size
- **Text:** Main title visible when resized to 200x200px

### Design Recommendations

- **Simple color scheme** (2-3 main colors)
- **Bold typography** (readable from distance)
- **Consistent branding** (use same template for all episodes)
- **Avoid gradients** that are too subtle
- **Include podcast/episode info** clearly

### Generate Cover Art with Image Generation

Use image-gen skill with a detailed prompt:

```
Podcast cover art for "My Podcast Title"
- Main topic/theme visualization
- Professional, modern aesthetic
- 3000x3000 pixels square
- Bold title text "My Podcast Title" in bottom half
- Complementary color scheme (specify colors)
- Podcast visual style (not cluttered)
```

---

## Audio Enhancement & Production

### Adding Intro/Outro Music

```bash
# Using ffmpeg to prepend intro music
ffmpeg -i intro.mp3 -i episode.mp3 -c:a aac \
  -filter_complex "[0:a][1:a]concat=n=2:v=0:a=1" \
  output_with_intro.mp3
```

### Recommended Enhancement Tools

- **Audacity** (free, open source) — Remove noise, adjust levels
- **ffmpeg** (command line) — Convert formats, concatenate files
- **Adobe Audition** (professional) — Advanced mixing and processing
- **Podcast Editor** (web-based) — Simple trimming and basic editing

### Background Music Sources

- Epidemic Sound (royalty-free)
- Incompetech (free)
- YouTube Audio Library (free)
- Artlist (licensed)

⚠️ Always verify you have rights to use music in commercial podcasts.

---

## Security & Content Guidelines

### Compliance Checklist

- [ ] No confidential information in episodes
- [ ] No personal identifying information
- [ ] Proper attribution of any sources/quotes
- [ ] No copyright music without permission
- [ ] Clear disclosure that content is AI-generated (if required by platform)

### Best Practices

- State at start: "This podcast was generated with AI audio from [source]"
- Include human review/editing before publishing
- Maintain fact-checking standards
- Respect platform content policies
- Include way for listeners to report issues
