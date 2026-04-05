# Music Generation Providers - Detailed Comparison

## Provider Profiles

### Suno (Recommended for Vocal Songs)

**Best for:** Full songs with AI-generated vocals, lyrics, complete productions

**Website:** https://suno.ai/

**Key Features:**
- Natural-sounding AI vocals
- Custom lyrics support
- Multiple models (V4, V4.5, V5)
- Web interface + unofficial APIs
- Generous free tier (50 credits/day)

**Output Specs:**
- Format: MP3, WAV
- Duration: Unlimited
- Quality: 128-192 kbps
- Vocals: Excellent quality

**Prompt Structure:**
```
[Genre] [Mood] [Instruments] [Vocal style] [Additional details]

Example:
"Upbeat indie pop with acoustic guitar and female vocals,
cheerful and energetic, about summer adventures"
```

**Pricing:**
- Free: 50 credits/day
- Pro: $10/mo (2,500 credits/month, commercial use)
- Premier: $30/mo (10,000 credits/month)

**API Access:**
- No official API
- Unofficial wrappers: SunoAPI.org, PiAPI (suno-v5)
- Web-based workflow recommended

---

### Udio (Recommended for High Quality)

**Best for:** Professional-quality songs, complex arrangements, detailed control

**Website:** https://udio.com/

**Key Features:**
- Superior audio fidelity (up to 48kHz)
- Style transfer from reference tracks
- Extend and remix generations
- High-quality output
- Professional interface

**Output Specs:**
- Format: MP3, WAV
- Duration: Unlimited
- Quality: 48kHz stereo (professional grade)
- Vocals: Excellent clarity

**Prompt Structure:**
```
[Genre], [mood], [era/style], [instruments], [vocal style]

Example:
"70s funk, groovy and uplifting, with brass section,
deep funky bassline, soulful male vocals"
```

**Pricing:**
- Free: Limited generations/month
- Standard: $10/mo (1,200 credits)
- Pro: $30/mo (4,800 credits)

**API Access:**
- No official public API
- Web interface only
- Third-party wrappers under development

**vs. Suno Comparison:**
- Audio quality: Udio superior
- Generation speed: Suno faster
- Free tier: Suno more generous
- API access: Suno has unofficial options
- Vocal clarity: Udio better

---

### Stable Audio (Recommended for Instrumentals)

**Best for:** Instrumentals, sound effects, background music, local control

**Website:** https://stability.ai/stable-audio

**Key Features:**
- Official API with SDK
- Local model available (open source)
- Excellent for sound design
- Commercial license available
- Good for production workflows

**Models:**
- **Stable Audio 2.5:** Commercial model, up to 3 minutes
- **Stable Audio Open 1.0:** Open source, 47 seconds max

**Output Specs:**
- Format: MP3, WAV
- Duration: Up to 3 min (API), 47s (open)
- Quality: 44.1kHz stereo
- Vocals: No (instrumental/SFX only)

**API Access:**
```python
import requests

response = requests.post(
    "https://api.stability.ai/v1/generation/stable-audio",
    headers={
        "Authorization": f"Bearer {STABILITY_API_KEY}",
        "Content-Type": "application/json"
    },
    json={
        "prompt": "Cinematic orchestral trailer music, epic drums",
        "duration": 30,
        "output_format": "mp3"
    }
)
```

**Local Setup:**
```bash
pip install stable-audio-tools
# Then use with PyTorch and Diffusers
```

**Pricing:**
- API: Pay per second generated
- Open model: Free for research, license for commercial

---

### MusicGen (Recommended for Local/Flexible)

**Best for:** Local control, flexible workflows, research, custom fine-tuning

**Website:** https://huggingface.co/facebook/musicgen

**Key Features:**
- Open source, fully customizable
- Multiple model sizes (small, medium, large)
- Local execution (GPU required)
- Hugging Face integration
- Full control over generation parameters

**Requirements:**
- GPU: 8GB+ VRAM (24GB+ for large model)
- CUDA 11.8+
- Python 3.10+
- PyTorch

**Setup:**
```bash
pip install audiocraft

python -c "
import torchaudio
from audiocraft.models import MusicGen

model = MusicGen.get_model('medium')
model.set_generation_params(duration=30)
descriptions = ['upbeat electronic dance music']
wav = model.generate(descriptions)
torchaudio.save('output.wav', wav[0], 32000)
"
```

**Output Specs:**
- Format: WAV (recommended)
- Duration: Custom, up to several minutes
- Quality: 32kHz mono/stereo
- Vocals: No

**Prompt Structure:**
```
[Genre] [Mood] [Instruments] [Tempo] [Details]

Example:
"120 BPM upbeat house music with driving synth bass, arpeggios, punchy drums"
```

**Pricing:** Free (open source)

---

### Mubert (Recommended for Royalty-Free)

**Best for:** Background music, royalty-free content, commercial use, streaming

**Website:** https://mubert.com/

**Key Features:**
- Specifically designed for royalty-free music
- Commercial license included
- Multiple API options
- Very fast generation
- Non-distracting background music templates

**Output Specs:**
- Format: MP3
- Duration: 30 sec to 5 minutes
- Quality: 192 kbps
- Vocals: No

**Use Cases:**
- YouTube video background
- Podcast intro/outro
- Podcast background ambience
- Streaming game background
- Corporate video background

**Pricing:**
- Free: Limited API access
- Subscription: Various tiers for commercial/streaming

---

### Soundraw (Recommended for Commercial Music)

**Best for:** Commercial music, music production, professional quality

**Website:** https://soundraw.io/

**Key Features:**
- Professional music generation
- Royalty-free licensing included
- Customizable parameters
- Curated templates by genre
- High-quality output

**Output Specs:**
- Format: MP3, WAV
- Duration: 30 sec to 5 minutes
- Quality: High (professional grade)
- Vocals: No

**Pricing:** Subscription-based (commercial license included)

---

## Output Formats & Specifications

| Format | Use Case | Quality | File Size | Platform Support |
|--------|----------|---------|-----------|------------------|
| **MP3** | General, streaming | Good | Small | Universal |
| **WAV** | Professional, editing | Lossless | Large | Audio DAWs |
| **FLAC** | Archival, lossless | Lossless | Medium | Specialized |
| **Stems** | Mixing, remixing | Varies | Large | Professional |
| **M4A** | Apple ecosystem | Good | Small | iTunes, Apple |

---

## Common Use Cases & Provider Recommendations

| Use Case | Recommended Provider | Reason |
|----------|----------------------|--------|
| YouTube intro | Suno or Mubert | Fast, royalty-free |
| Podcast background | Stable Audio or Mubert | Non-distracting, long duration |
| Full song production | Suno or Udio | Vocal quality and production |
| Ambient/relaxation | MusicGen (local) | Full control, looping support |
| Video game music | Stable Audio or Soundraw | Professional quality |
| Commercial licensing | Mubert, Soundraw, Stable Audio | Clear licensing |
| Testing/prototyping | Replicate or Riffusion | Quick, low commitment |

---

## Licensing & Commercial Use

### Important Considerations

**Always check current licensing terms before commercial use.**

| Provider | Personal | Commercial | Streaming | Notes |
|----------|----------|------------|-----------|-------|
| Suno | ✅ Free tier | Pro plan | ✅ Pro tier | Free = non-commercial |
| Udio | ✅ Free tier | Subscription | Varies | Check terms with plan |
| Stable Audio | ✅ | ✅ License required | ✅ | Varies by model |
| MusicGen | ✅ | ✅ License required | ✅ | Research/commercial distinction |
| Mubert | ✅ | ✅ Built-in | ✅ Built-in | Royalty-free licensed |
| Soundraw | ✅ Subscription | ✅ Included | ✅ Included | Professional licensing |
