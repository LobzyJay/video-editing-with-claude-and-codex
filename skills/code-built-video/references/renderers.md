# Renderers: what each is for, install, render

Install commands are for Ade to run, or for Claude to run on its own cloud machine. Never install on Ade's machine without asking. Versions were checked on 27 December 2026; run each tool's `--help` on the installed version before relying on a flag.

## HyperFrames (default for reels, ads and launch films)

HTML, CSS and JavaScript compositions rendered to MP4 by seeking each frame in headless Chrome and encoding with FFmpeg. Apache 2.0, no per-render fees. Made by HeyGen.

- **Needs:** Node.js 22.19 or later, FFmpeg. It downloads its own Chrome on first render.
- **Animation:** GSAP, CSS, Lottie, Three.js, Anime.js or WAAPI, through seekable adapters. Register a paused GSAP timeline on `window.__timelines[<composition-id>]`.
- **Timing:** clips are elements with `data-start`, `data-duration` and `data-track-index` (seconds). Audio and video are `<audio>` and `<video>` clips on their own tracks.

```bash
npx hyperframes init my-reel --non-interactive --resolution portrait --example blank
cd my-reel
npx hyperframes check .                      # lint + runtime validation + layout inspection in one gate
npx hyperframes snapshot .                   # key frames as PNGs, for looking before rendering
npx hyperframes render . -q draft -f 24 -o renders/v01_draft.mp4
npx hyperframes render . -q delivery -f 24 -o renders/v01.mp4
npx hyperframes doctor                       # when something won't run
```

Tested on 27 December 2026 with version 0.10.79: init, check and a 2-second 1080x1920 draft render ran end to end on a CPU-only Linux machine. `check` flags a closing line held under 2 seconds, which matches the end-card rule in `../../solo-edit/references/creative-calls.md`.

Other useful commands: `beats` (beat grid from the music track), `audio` (onsets, loudness, silence in film time), `compare` (variants side by side in one sheet), `grade-compare`, `add <block>` and `catalog` (about 450 ready-made blocks: transitions, titles, captions, charts, maps, 3D, camera moves). Use a catalog block before hand-building a named effect.

Agent skills: `npx skills add heygen-com/hyperframes` (pick Core Skills). They teach the HyperFrames work loop. They load alongside this kit; where they disagree, Ade's house rules win.

**Spends money:** `hyperframes cloud render`, the hosted Studio's generation credits and `media-use` generations from HeyGen. Local renders are free.

## Remotion

React components rendered to video. Mature, with Remotion Lambda for distributed cloud renders.

- **Licence:** source-available. Free for individuals and small companies; larger companies need a paid company licence. Read remotion.dev/license before using it for a client.
- **Needs:** Node.js, a bundler (set up by the starter).

```bash
npx create-video@latest
npx remotion studio                          # preview
npx remotion still <CompositionId> --frame=120 out/frame120.png
npx remotion render <CompositionId> out/video.mp4
```

Animate with `useCurrentFrame()` and `interpolate()` or `spring()`. Never use CSS transitions or `setTimeout`; they run on wall-clock time and render differently each time. Agent skills: `npx skills add remotion-dev/skills`.

## Motion Canvas and Revideo

Code-driven vector animation with generator functions (`yield* title().opacity(1, 0.6)`). Motion Canvas has a live editor and renders from it; Revideo is a fork that adds headless rendering from code.

```bash
npm init @motion-canvas@latest               # editor, render from the UI
npm init @revideo@latest                     # headless: renderVideo() from @revideo/renderer
```

Good for explainers with diagrams and code. Not the first choice for footage-heavy reels.

## Manim (Community edition)

Python, for maths and diagrams.

```bash
pip install manim
manim -pql scene.py MyScene                  # low-quality preview
manim -qh scene.py MyScene                   # high quality
```

## FFmpeg only

For titles over footage, lower thirds and batch reformats with no browser: ASS subtitles or Pillow-rendered PNG frames composited in one filter graph. See the ffmpeg-video-editing skill and `../../video-editing-workflow/references/gfx-and-motion.md`.

## Cinetic Studio (optional skill)

A motion design skill for coding agents that writes the script, animates artwork, cuts to music and checks the export, with a Remotion kit and Python tools (numpy, scipy, skia-python, OpenCV). MIT. Its direction guides are worth reading for launch films and kinetic type.

```bash
npx skills add Leonxlnx/cinetic --skill cinetic-studio
```

Review a third-party skill before installing it; it runs with the same access as Claude.

## Pick by question

| Question | Answer |
|---|---|
| Does the film need real footage cut by feel? | NLE or FFmpeg, not a code renderer |
| Is it mostly type, UI, graphics and a few clips? | HyperFrames |
| Is the team already in React, or does it need Lambda at scale? | Remotion (check the licence) |
| Diagrams and equations? | Manim or Motion Canvas |
| Real 3D? | `3d-in-video.md` |
