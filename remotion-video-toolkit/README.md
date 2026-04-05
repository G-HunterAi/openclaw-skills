# Remotion Video Toolkit

Build MP4 videos from React components. Automate video creation at scale with data-driven templates, animations, and effects.

## Features

- **React-based video composition** — Write video logic as JSX components
- **Programmatic rendering** — Generate videos from API endpoints, CI/CD, Lambda, or Cloud Run
- **Data-driven templates** — Feed JSON props, get unique videos (personalization at scale)
- **29 comprehensive rules** — Animations, timing, captions, charts, 3D, text effects, media handling
- **Serverless ready** — AWS Lambda, Google Cloud Run, or Express server patterns included
- **Animation first** — Spring physics, easing curves, keyframe interpolation
- **Media handling** — Video trimming, audio sync, GIFs, image optimization
- **Caption generation** — Auto-transcribe audio to captions via Whisper, Deepgram, or AssemblyAI
- **Data visualizations** — Animated charts, line graphs, real-time dashboards

## Installation

Install Remotion and scaffold a project:

```bash
npx create-video@latest my-video
cd my-video
npm start  # Preview in browser
```

This skill provides 29 rule files and patterns to guide your development.

## Usage

### 1. Define a Composition (React Component)

```tsx
// src/MyComposition.tsx
import { Composition } from 'remotion';

export const MyComposition = ({
  title,
  duration,
}: {
  title: string;
  duration: number;
}) => {
  return (
    <div style={{ flex: 1, backgroundColor: 'blue', display: 'flex' }}>
      <h1>{title}</h1>
    </div>
  );
};
```

### 2. Render Locally

```bash
npx remotion render src/index.ts MyComposition out/video.mp4 \
  --props '{"title": "Hello", "duration": 5}'
```

### 3. Render Programmatically

```javascript
import { render } from '@remotion/renderer';

await render({
  composition: 'MyComposition',
  serveUrl: 'http://localhost:3000',
  outputLocation: 'out/video.mp4',
  inputProps: {
    title: 'Hello World',
    duration: 5,
  },
});
```

### 4. Deploy as API (Express)

```javascript
import express from 'express';
import { render } from '@remotion/renderer';

const app = express();

app.post('/generate-video', async (req, res) => {
  const { title, duration } = req.body;

  const output = `/tmp/video-${Date.now()}.mp4`;

  await render({
    composition: 'MyComposition',
    serveUrl: 'http://localhost:3000',
    outputLocation: output,
    inputProps: { title, duration },
  });

  res.download(output);
});

app.listen(3001, () => console.log('Video API ready on port 3001'));
```

### 5. Deploy Serverless (AWS Lambda)

```javascript
import { renderOnLambda } from '@remotion/lambda';

export const handler = async (event) => {
  const { title, duration } = JSON.parse(event.body);

  const { outputUrl } = await renderOnLambda({
    functionName: 'remotion-render',
    composition: 'MyComposition',
    inputProps: { title, duration },
    region: 'us-east-1',
  });

  return { statusCode: 200, body: JSON.stringify({ videoUrl: outputUrl }) };
};
```

## Common Use Cases

### Spotify Wrapped Clone
```jsx
<Composition
  id="wrapped-video"
  component={WrappedVideo}
  durationInFrames={300}
  fps={30}
  width={1920}
  height={1080}
  defaultProps={{
    topArtists: ['Artist1', 'Artist2'],
    topSongs: ['Song1', 'Song2'],
    totalMinutesListened: 5000,
  }}
/>
```

### Data Visualization Dashboard Video
```jsx
import { BarChart } from 'recharts';

export const DashboardVideo = ({ data, dateRange }) => (
  <div>
    <h1>{dateRange}</h1>
    <BarChart data={data} width={800} height={400}>
      {/* Animate bars over time */}
    </BarChart>
  </div>
);
```

### TikTok Caption Video
```jsx
import { transcribe } from '@remotion/transcribe';

export const CaptionedVideo = ({ audioUrl }) => {
  const captions = transcribe(audioUrl);
  return <CaptionedText captions={captions} />;
};
```

## 29 Rules Included

**Core:** Compositions · Rendering · Calculate metadata

**Animation:** Animations · Timing · Sequencing · Transitions · Trimming

**Text:** Text animations · Fonts · Measuring text

**Media:** Videos · Audio · Images · GIFs · Assets · Decode check

**Captions:** Transcribe captions · Display captions · Import SRT

**Data:** Charts

**Advanced:** 3D content · Lottie · TailwindCSS · DOM measurement

**Utilities:** Get video duration · Get video dimensions · Get audio duration · Extract frames

See `references/rules-index.md` for complete details on all rules.

## Performance Tips

- **Optimize props** — Keep input data small and serializable
- **Cache results** — Store rendered videos to avoid re-rendering the same composition
- **Use optimized codecs** — H.264 for compatibility, VP9 for small file size
- **Parallel rendering** — Use multiple Lambda instances or Cloud Run replicas
- **Monitor memory** — Complex animations may need more RAM; monitor CloudWatch logs
- **Test locally first** — Use `npm start` to preview before deploying

## Error Handling

Common errors and solutions:

| Error | Fix |
|-------|-----|
| `Rendering timed out` | Increase `--timeout-in-seconds` or simplify composition |
| `Out of memory` | Reduce resolution or split video into segments |
| `Module not found` | Run `npm install` to ensure all dependencies are present |
| `H.264 not available` | Reinstall FFmpeg or use a different codec (VP9, etc.) |
| `Port 3000 in use` | Kill other process or use `--port 3001` |

## Directory Structure

```
my-video/
├── src/
│   ├── index.ts            # Composition registry
│   ├── MyComposition.tsx    # Your video components
│   └── ...
├── public/                 # Assets (images, fonts, etc.)
├── references/
│   └── rules-index.md      # Complete rules reference
├── rules/                  # All 29 rule files
├── package.json
└── remotion.config.ts      # Remotion configuration
```

## Works Well With

- **ffmpeg-video-editor** — Post-process rendered videos
- **image-gen** — Generate images for use in compositions
- **youtube-factory-pro** — Full content pipeline
- **upload-post** — Automatically upload to YouTube, TikTok, Instagram
- **discord-bot** / **slack-bot** — On-demand video generation bots

## Testing

```bash
# Start preview
npm start

# Run tests
npm test

# Quick render test (short duration for fast feedback)
npx remotion render src/index.ts MyComposition out/test.mp4 \
  --props '{"duration": 1}' --fps 10
```

## Documentation

- **SKILL.md** — Skill overview and integration guide
- **README.md** — This file
- **CHANGELOG.md** — Version history
- **references/rules-index.md** — All 29 rules with examples
- **LICENSE** — MIT

## License

MIT License — see LICENSE file for details.

## Attribution

- **Remotion** — Built on [Remotion](https://remotion.dev) by Jonny Burger
- **Rules** — Contributed by [shreefentsar](https://github.com/shreefentsar) / [Zone 99](https://99.zone)

## Contributing

Issues and PRs welcome. Please test locally before submitting:

```bash
npm test
npm start  # Verify preview works
```

---

**Learn more:** [Remotion Docs](https://www.remotion.dev/docs)
