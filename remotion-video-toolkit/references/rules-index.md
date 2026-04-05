# Remotion Rules Index

Complete index of all 29 Remotion rule files bundled with this skill.

## Core Rules

| # | Rule File | Purpose |
|---|-----------|---------|
| 1 | `remotion-setup.mdc` | Project initialization, dependencies, folder structure |
| 2 | `remotion-composition.mdc` | Composition setup, fps, duration, dimensions |
| 3 | `remotion-sequences.mdc` | Sequence timing, offsets, nested compositions |
| 4 | `remotion-spring.mdc` | Spring animations, config presets |
| 5 | `remotion-interpolate.mdc` | Interpolation, easing, value mapping |
| 6 | `remotion-useCurrentFrame.mdc` | Frame-based logic, conditional rendering |
| 7 | `remotion-audio.mdc` | Audio tracks, volume keyframes, sync |
| 8 | `remotion-video.mdc` | Video embedding, trimming, overlays |
| 9 | `remotion-img.mdc` | Image handling, static assets, delayRender |
| 10 | `remotion-transitions.mdc` | Scene transitions, wipes, fades |

## Data & Input

| # | Rule File | Purpose |
|---|-----------|---------|
| 11 | `remotion-props.mdc` | Input props, JSON data, default props |
| 12 | `remotion-data-fetching.mdc` | API calls, delayRender/continueRender pattern |
| 13 | `remotion-fonts.mdc` | Font loading, Google Fonts, local fonts |
| 14 | `remotion-env.mdc` | Environment variables in builds |

## Rendering

| # | Rule File | Purpose |
|---|-----------|---------|
| 15 | `remotion-rendering.mdc` | CLI rendering, output formats, quality |
| 16 | `remotion-ssr.mdc` | Server-side rendering, Node.js API |
| 17 | `remotion-lambda.mdc` | AWS Lambda rendering, concurrency |
| 18 | `remotion-cloudrun.mdc` | GCP Cloud Run rendering |
| 19 | `remotion-gpu.mdc` | GPU acceleration, Chrome flags |

## Advanced

| # | Rule File | Purpose |
|---|-----------|---------|
| 20 | `remotion-tailwind.mdc` | Tailwind CSS integration |
| 21 | `remotion-three.mdc` | Three.js 3D scenes in video |
| 22 | `remotion-lottie.mdc` | Lottie animation embedding |
| 23 | `remotion-gif.mdc` | GIF rendering and embedding |
| 24 | `remotion-rive.mdc` | Rive animations |
| 25 | `remotion-noise.mdc` | Perlin noise, generative effects |
| 26 | `remotion-paths.mdc` | SVG path animations |
| 27 | `remotion-layout.mdc` | Layout utilities, absolute fill |
| 28 | `remotion-player.mdc` | In-browser preview player |
| 29 | `remotion-testing.mdc` | Visual regression, snapshot tests |

## Usage

Each rule file is a Markdown instruction set (`.mdc`) that teaches your AI agent the API patterns, gotchas, and best practices for that Remotion feature. Load relevant rules when building a specific type of video.

**Example workflow:**
```
1. Load remotion-setup → scaffold project
2. Load remotion-composition → define video specs
3. Load remotion-spring + remotion-interpolate → animate
4. Load remotion-rendering → export MP4
```

## Attribution

Rule files contributed by [shreefentsar](https://github.com/shreefentsar) / [Zone 99](https://99.zone).
