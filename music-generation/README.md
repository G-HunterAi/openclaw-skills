# Music Generation Skill

Router skill for selecting the right AI music generation provider and learning how to use each effectively.

## Quick Decision Guide

**Full songs with vocals?** → Suno or Udio
**Instrumentals or background?** → Stable Audio, MusicGen, or Mubert
**Royalty-free commercial?** → Soundraw, Mubert, or Stable Audio
**Running locally?** → MusicGen with Hugging Face
**Quick prototyping?** → Replicate or Riffusion

## Provider Comparison

| Provider | Best For | Speed | Quality | Free? | API |
|----------|----------|-------|---------|-------|-----|
| **Suno** | Vocal songs | Fast | Good | Yes | Unofficial |
| **Udio** | High-fidelity | Moderate | Excellent | Yes | No |
| **Stable Audio** | Instrumentals | Fast | Good | No | Yes |
| **MusicGen** | Local control | Varies | Good | Yes | Yes |
| **Mubert** | Royalty-free | Very fast | Good | Yes | Yes |
| **Soundraw** | Commercial | Moderate | Excellent | No | No |

## Core Providers

### Suno
- Full songs with AI vocals
- Fastest generation
- Most generous free tier
- Unofficial API available
- Website: https://suno.ai/

### Udio
- Professional audio quality
- Superior vocals and arrangements
- Reference track style transfer
- Web interface only
- Website: https://udio.com/

### Stable Audio
- Official API + local open source
- Best for instrumentals/sound effects
- Commercial licensing available
- Excellent for production workflows
- Website: https://stability.ai/stable-audio

### MusicGen
- Open source, fully customizable
- Run locally with GPU
- Full control over parameters
- Free for research/commercial
- Website: https://huggingface.co/facebook/musicgen

### Mubert
- Royalty-free licensed music
- Specifically for background/non-distracting
- Very fast generation
- Commercial use included
- Website: https://mubert.com/

### Soundraw
- Professional commercial music
- High-quality output
- Royalty-free licensing included
- Website: https://soundraw.io/

## Prompting Basics

**Structure:** `[Tempo] [Genre] [Instruments] [Mood] [Duration]`

**Example:**
```
120 BPM upbeat electronic dance music with driving synth bass,
arpeggiated leads, and punchy drums. 3 minutes long.
```

**Key elements:**
- Be specific (not "guitar" but "clean electric guitar arpeggios")
- Include tempo (BPM) for rhythmic content
- Specify mood (energetic, calm, melancholic, etc.)
- Mention instruments (synth, piano, strings, drums, etc.)
- Add style references where supported ("in the style of Hans Zimmer")

## Common Workflows

**1. YouTube intro (10 sec, royalty-free)**
```bash
# Use Mubert or Suno with quick prompt
"10 second energetic electronic intro music"
```

**2. Podcast background (non-distracting, 30+ min)**
```bash
# Use Stable Audio API or MusicGen
"Ambient background music, subtle and non-distracting, 30 minutes"
```

**3. Full song production**
```bash
# Use Suno or Udio with detailed prompt
"Indie pop song about summer, acoustic guitar, energetic female vocals, 3 minutes"
```

**4. Local generation in workflow**
```python
# Use MusicGen
from audiocraft.models import MusicGen
model = MusicGen.get_model('medium')
# ... generate audio locally
```

## Use Cases & Recommendations

- **Video background:** Stable Audio or Mubert
- **Full production:** Suno or Udio
- **Local automation:** MusicGen
- **Royalty-free:** Mubert, Soundraw
- **High quality:** Udio, Soundraw
- **Fast iteration:** Suno, Replicate
- **Commercial:** Mubert, Soundraw, Stable Audio

## Key Features

- **Comprehensive provider comparison** with specs and pricing
- **Quick decision tree** for choosing the right platform
- **Detailed provider profiles** including setup, pricing, and examples
- **Complete workflow examples** for common scenarios
- **Prompting best practices** for each provider
- **Licensing clarity** for commercial use
- **Output format guidance** for different use cases

## Integration

Works well with:
- **podcast-creator** — Add music to podcast episodes
- **ffmpeg-video-editor** — Mix music with video
- **image-gen** — Generate album art
- **ai-music-prompts** — Master advanced prompting

## Documentation

See `SKILL.md` for:
- Detailed provider profiles and API examples
- Complete workflow walkthroughs
- Prompting techniques for each platform
- Output specifications and formats
- Commercial licensing breakdown
- Troubleshooting and error handling

## License

MIT — See LICENSE file
