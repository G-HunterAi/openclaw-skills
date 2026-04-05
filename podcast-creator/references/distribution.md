# Podcast Creator - Platform Distribution Guide

## Platform-Specific Distribution

### Spotify for Podcasters

**URL:** https://podcasters.spotify.com/

**Setup:**
1. Sign in or create account
2. Click "Create a podcast"
3. Enter show details:
   - **Title** (name of your podcast)
   - **Description** (2-3 sentences about the show)
   - **Category** (pick most relevant)
   - **Cover Art** (3000x3000px, at least 1400x1400px)
   - **Language** (default: English)

**Publishing Episodes:**
1. Click "Create an episode"
2. Add title and description
3. Upload MP3 file
4. Set publish date/time
5. Click "Publish"

**Output:** Automatic RSS feed generation; Spotify handles distribution to other platforms.

---

### YouTube

**Best approach:** Upload audio with static image or animated waveform

**Setup:**
1. Sign in to https://www.youtube.com/
2. Click profile → "Create a channel" (if needed)
3. Click "Create" → "Upload video"

**For Audio + Static Image:**
1. Use video editor to combine MP3 + PNG cover image
2. Upload as 1080p MP4 (1-3 hours duration)
3. Add title, description, tags
4. Set as "Unlisted" or "Public"

**Example using ffmpeg:**
```bash
ffmpeg -loop 1 -i cover.png -i episode.mp3 \
  -c:v libx264 -c:a aac -shortest -pix_fmt yuv420p \
  episode_video.mp4
```

**For Animated Waveform:**
Use tools like Headliner.app or Wavve for more engaging visuals.

---

### Apple Podcasts

**URL:** https://podcastsconnect.apple.com/

**Setup:**
1. Sign in with Apple ID
2. Click "Podcasts" in sidebar
3. Click "+" → "Add a Podcast"
4. Paste your **RSS feed URL** (see RSS Hosting below)

**Approval:**
- Takes 24-48 hours typically
- Apple reviews for quality and appropriateness
- Once approved, episodes auto-update from your RSS feed

---

### Amazon Music / Audible

**Via RSS Hub:** Most RSS hosts automatically submit to Amazon when you set up Spotify/Apple.

---

## RSS Feed Hosting (Recommended for Multi-Platform Distribution)

Using an RSS host simplifies distribution across multiple platforms:

### Recommended Services

| Service | Free? | Features | Best For |
|---------|-------|----------|----------|
| **Spotify for Podcasters** | Yes | Automatic RSS + distribution | Starting out |
| **Buzzsprout** | Yes (limited) | RSS + analytics + editing | Growing podcasts |
| **Podbean** | Yes (limited) | RSS + monetization options | Monetized content |
| **Anchor** | Yes | Distribution to Spotify & others | Quick setup |
| **Transistor** | No | Professional RSS + analytics | Serious creators |

### Typical Distribution Flow

1. Upload episode to **Spotify for Podcasters**
2. Copy generated **RSS Feed URL**
3. Submit RSS to:
   - Apple Podcasts
   - Google Podcasts
   - Amazon Music
   - Any other platform
4. All platforms auto-update when you add new episodes

---

## Distribution & Promotion

### Automatic Distribution Checklist

- [ ] Set up Spotify for Podcasters (auto-generates RSS)
- [ ] Submit RSS to Apple Podcasts
- [ ] Submit RSS to Google Podcasts
- [ ] Submit RSS to Audible/Amazon Music
- [ ] (Optional) Submit to other platforms

### Social Media Announcement Template

**Template for each episode:**

```
🎙️ NEW EPISODE: [Episode Title]

[1-2 sentence description of what's covered]

Key topics:
• [Topic 1]
• [Topic 2]
• [Topic 3]

Listen now:
🎵 Spotify: [link]
📱 Apple: [link]
📺 YouTube: [link]

#Podcast #[Topic] #[BrandName]
```

### Platforms for Promotion

- Twitter/X — Audience announcements
- LinkedIn — Professional insights
- Threads — Casual engagement
- Reddit — Niche communities
- Email newsletter — Direct subscriber notification

---

## Publishing Schedule & Optimization

### Recommended Frequency

- **Weekly:** Most sustainable long-term
- **Bi-weekly:** If content creation is demanding
- **Daily:** Only with automation/batching
- **Monthly:** Minimum to stay discoverable

### Best Days/Times

- **Best day:** Friday (listened to on commutes) or Monday (start of week)
- **Best time:** 6-9 AM (commute listening)
- **Consistency:** Same day/time each week

### Batch Recording for Sustainability

To sustain a schedule:
1. Batch-create content (write 4-8 scripts at once)
2. Generate all audio in NotebookLM
3. Edit and upload over several weeks
4. Schedule publication dates
5. Focus on marketing between upload cycles

---

## Analytics & Performance Tracking

### Key Metrics

- **Downloads/Plays** — Total audience size
- **Completion Rate** — % of listeners finishing episode
- **Subscriber Growth** — New followers per episode
- **Traffic Sources** — Where listeners discover you
- **Drop-off Points** — Where listeners stop listening

### Monthly Review

1. Check analytics on each platform
2. Identify top-performing episodes
3. Note common feedback/comments
4. Adjust content/format based on data
5. Plan next month's topics

### Iterative Improvement

- Vary content types (briefing, deep-dive, interview)
- Adjust episode length if needed
- Improve audio quality with each batch
- Build on successful episode formats
- Respond to audience requests

---

## Workflow Automation

### Complete Publishing Sequence

```
Mon: Plan topics for week
Tue: Write episode content in doc/text file
Wed: Upload to NotebookLM → Generate audio
Thu: Download audio → Quick quality check → Upload to Spotify
Fri: Copy RSS feed → Submit to Apple/other platforms → Post social announcements
Sat-Sun: Monitor engagement → Plan next week
```

### Automation Tools

- **Zapier** — Trigger notifications when RSS updates
- **IFTTT** — Auto-post to social media
- **Buffer** — Schedule social announcements
- **Make.com** — Complex workflow orchestration
