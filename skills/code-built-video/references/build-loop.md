# The build loop for a code-built film

## 1. Plan

- Timing table in frames, continuous half-open ranges that sum to the runtime. Convert to seconds only at the renderer boundary (`data-start` in HyperFrames, `durationInFrames` in Remotion).
- Name every element by role (`#end-line`, `#price`, `#logo-lockup`), so a later edit can find it.
- Write the end card first and reserve clean space for the exact approved copy [Crew].

## 2. Static layout first

Lay out one frame per beat at full size before any motion.

- Type: size, line height, tracking, margins. Find the longest approved line and test it at the smallest viewing size (360 px wide).
- Group words by meaning across lines ("Wake up" / "somewhere new."), and compare against one line at phone size [Crew].
- Safe zones per platform. 9:16: keep text between about y=230 and y=1530 on a 1080x1920 frame [Ade].
- Text, masks, timing and background on separate layers.

## 3. Write it seekable

The renderer seeks to frame N and captures it. Anything that depends on how long the page has been open breaks.

| Breaks determinism | Use instead |
|---|---|
| `setTimeout`, `setInterval`, CSS transitions | A paused GSAP timeline (HyperFrames) or `useCurrentFrame()` (Remotion) |
| `Math.random()` | A seeded generator, seed written in the code |
| `requestAnimationFrame` loops with delta time | Time `t = frame / fps`, every value a function of `t` |
| Web fonts loading late | Local font files, and wait for `document.fonts.ready` before the first capture |
| Videos starting late | Preloaded media; the renderer's own video element handling |
| Physics or particles stepped per real frame | Pre-simulate and bake to keyframes, or step a fixed number of times per film frame |

Seeded random for the browser:

```js
function mulberry32(seed) {
  return function () {
    seed |= 0; seed = (seed + 0x6D2B79F5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
const rand = mulberry32(20261227);   // same seed, same film
```

## 4. Motion

Motion principles live in Ade's motion design kit (`motion-design` skill). The rules that matter most in code:

- Animate the matte, not the text, for reveals; the text layer stays still and crisp [Crew].
- Ease out on entrances, ease in on exits. Calm luxury motion: overshoot 2 percent or less [Ade].
- One moving target at a time. Stagger, don't fire everything together.
- Build controls for the start frame, reveal length, hold, font and safe margins, so a timing note is one number [Crew].
- Make a reduced-motion version where the brief asks for accessibility: a short opacity fade to the same final layout [Crew].

## 5. Check stills, then motion

1. Render the first, middle and last frame of each beat (`hyperframes snapshot`, `remotion still`).
2. Look at each at full size. Check type against the approved copy, safe zones, collisions with faces and products.
3. Draft render the whole film at low quality. Run `../../solo-edit/tools/qc_check.py` on it.
4. Fix, then render at delivery quality and run the checks again.

## 6. Every size from one source

- Recompose each aspect ratio with its own layout values; never scale the 16:9 frame into 9:16.
- Recheck every line break after every resize [Crew].
- Render each size, run QC on each, and compare the three contact sheets side by side for matching timing.

## 7. Audio

- Place voice and music as clips in the composition, or mix in FFmpeg after the picture render. Either way the timing table is the source of truth.
- Run `../../solo-edit/tools/beat_grid.py` (or `hyperframes beats`) on the music and snap big moments to bar starts.

## When it fails

| Symptom | Cause | Fix |
|---|---|---|
| Wrong font in the render, right in preview | Font not local, or captured before it loaded | Bundle the font file; wait for `document.fonts.ready` |
| Animation jumps or stutters only in the render | Wall-clock timing | Move it onto the seekable timeline |
| Different output each render | Unseeded random, or network media | Seed it; use local media |
| Blank canvas for WebGL or WebGPU | Headless Chrome without GPU | Try the renderer's GPU flag; for HyperFrames `--browser-gpu`; else render in a normal Chrome window |
| Thin coloured text looks soft | 4:2:0 chroma | Thicker strokes, or a 4:4:4 review master (`--chroma-subsampling 444` in HyperFrames) |
| Render far slower than expected | Too many workers for the RAM, or 4K | Fewer workers; render 1080 for phones |
