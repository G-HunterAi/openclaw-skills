# Music Generation - Advanced Prompt Engineering Guide

## Complete Workflow Examples

### Example 1: Create a Full Song with Vocals (Using Suno)

**Goal:** Generate a pop song about climate action

```
Step 1: Craft prompt
"Upbeat pop song with synth and electronic elements,
hopeful and energetic vibe, female vocals, about climate action and hope"

Step 2: Go to https://suno.ai/
Step 3: Paste prompt, optionally add custom lyrics
Step 4: Click "Create"
Step 5: Wait for generation (1-2 minutes)
Step 6: Download MP3
Step 7: Use with podcast-creator or video editing skills
```

**Next Steps:**
- Use with podcast-creator skill (add as background for narration)
- Use ffmpeg-video-editor to include in YouTube video
- Upload to music distribution platform

---

### Example 2: Background Music for 10-Minute Video (Using Stable Audio)

**Goal:** Instrumental background for corporate video

```
Step 1: Determine video mood and length
"Professional, inspiring, subtle orchestral with modern elements, 10 minutes"

Step 2: Use Stable Audio API
curl -X POST "https://api.stability.ai/v1/generation/stable-audio" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Inspiring corporate background music, light orchestral with piano",
    "duration": 600,
    "output_format": "mp3"
  }'

Step 3: Receive MP3 file
Step 4: Adjust levels in ffmpeg-video-editor
Step 5: Mix with video
```

---

### Example 3: Royalty-Free Podcast Intro (Using Mubert)

**Goal:** 10-second intro music for podcast

```
Step 1: Visit https://mubert.com/
Step 2: Select "Background Music" template
Step 3: Configure:
  - Genre: Electronic
  - Mood: Energetic
  - Duration: 10 seconds
Step 4: Generate
Step 5: Download royalty-free MP3
Step 6: No licensing concerns for commercial podcast
```

---

### Example 4: Local Music Generation (Using MusicGen)

**Goal:** Generate 30 seconds of ambient music locally

```python
import torchaudio
from audiocraft.models import MusicGen

# Load model
model = MusicGen.get_model('medium')
model.set_generation_params(duration=30)

# Generate
description = 'ambient atmospheric synth pad, slow and meditative'
wav = model.generate([description])

# Save
torchaudio.save('ambient_30s.wav', wav[0], 32000)

# Result: WAV file ready for use
```

**Advantages:**
- No cloud dependency
- No rate limits
- Full control
- Can integrate into automated workflows

---

## Prompting Best Practices

### Structure Your Prompts

```
[Tempo/Energy] [Genre] [Instruments] [Mood] [Duration] [Special Notes]
```

**❌ Vague:**
"Nice music"

**✅ Specific:**
"120 BPM upbeat electronic dance music with driving synth bass,
punchy drums, and arpeggiated leads. Energetic and fun. 3 minutes."

### Genre Keywords

**Electronic:** House, techno, trance, dubstep, ambient, synthwave, EDM, drum & bass

**Hip-Hop/R&B:** Boom bap, trap, lo-fi hip hop, neo-soul, funk

**Rock/Metal:** Classic rock, punk, grunge, indie rock, metal

**Classical/Orchestral:** Orchestral, symphonic, chamber, baroque

**Other:** Jazz, blues, country, folk, reggae, cinematic

### Mood Descriptors

**Energy:** Energetic, upbeat, driving, intense, calm, peaceful, mellow

**Emotion:** Happy, joyful, sad, melancholic, mysterious, dreamy, epic

### Instrument Specification

**Be specific:**
- ❌ "with guitar"
- ✅ "with clean electric guitar arpeggios and fingerpicking"
- ✅ "with distorted power chords and palm muting"

### Duration

For time-bound content:
- "10 second intro" — Short, punchy
- "30 second background" — Subtle, loop-friendly
- "3 minute full song" — Complete arc
- "5 minute ambient" — Long, evolving

---

## Tips & Best Practices

1. **Start with short clips** — Validate style before full generation
2. **Iterate prompts** — First generation rarely perfect
3. **Compare providers** — Different tools excel at different tasks
4. **Check licensing upfront** — Avoid legal issues later
5. **Generate variations** — Create multiple versions, pick best
6. **Consider local options** — MusicGen for automation/integration
7. **Use reference styles** — "In the style of Hans Zimmer" (where supported)
8. **Batch generation** — Generate multiple pieces in one session
9. **Export stems when available** — For mixing and remixing
10. **Test platform compatibility** — Some platforms prefer specific formats
