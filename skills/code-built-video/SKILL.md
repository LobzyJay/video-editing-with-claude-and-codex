---
name: code-built-video
description: Use when a video, motion graphic, title sequence, explainer, data animation, end card or whole reel is built from code and rendered to a file, instead of cut in an NLE. Triggers on "HyperFrames", "HTML to video", "web page to video", "Remotion", "Motion Canvas", "Revideo", "Manim", "GSAP", "Lottie to MP4", "render with Chrome", "programmatic video", "video from code", "animate this in code", "build the end card in code", "a launch video from our website", "three.js to video". Covers picking the renderer, the deterministic build loop, frame checks, install notes and where 3D fits. Pair with solo-edit for the full job and video-editing-workflow for house rules.
---

# Code-built video

You write the film as code and render it frame by frame. Code is exact and repeatable, which makes it the best route for titles, end cards, UI and product films, data, explainers and reels that need three sizes from one source. It is the wrong route for cutting real footage by feel; that belongs in an NLE or FFmpeg.

## Pick the renderer

| Job | Use |
|---|---|
| Reel, ad, launch film, kinetic captions, overlays, a film built from a website or Figma | HyperFrames (HTML + CSS + GSAP or Lottie, rendered in headless Chrome) |
| The project or team is already in React, or needs Remotion Lambda | Remotion |
| Explainer with code-driven vector animation and a timeline editor | Motion Canvas (editor) or Revideo (headless rendering of the same model) |
| Maths, diagrams, equations | Manim (Community edition) |
| Titles over footage, simple lower thirds, batch reformat | FFmpeg with ASS subtitles or Pillow frames, no browser |
| Real 3D: buildings, product, camera fly-through | Blender, or three.js captured frame by frame; see `references/3d-in-video.md` |

Detail, install and render commands: `references/renderers.md`.

## The build loop

1. **Plan in frames.** Timing table with continuous half-open ranges that add up to the runtime (see `../solo-edit/references/run-sheet.md`).
2. **Static layout first.** Lay out the end card and the hero frame at full size before any motion. Approve type size, line height, tracking, margins and safe zones.
3. **Build seekable.** Every animation is a function of the frame number or a paused timeline the renderer seeks. Nothing reads the clock.
4. **Check stills before motion.** Render the first, middle and last frame of each beat and look at them.
5. **Preview at low resolution,** then the full render once the stills are right.
6. **Verify the file** with `../solo-edit/tools/qc_check.py` and the text checks in `../solo-edit/references/self-review.md`.

Full loop, determinism rules and recovery: `references/build-loop.md`.

## Hard rules

- **Deterministic or it doesn't ship.** Same input, same frames. Seed every random value. Wait for fonts, images and video to load before the first frame is captured.
- **Fonts are files, never guesses.** Load the project's own font files and confirm they loaded; a fallback font renders silently.
- **Keep layers editable.** Text, masks, timing and background stay separate, so a copy change is one edit.
- **One source, every size.** Build each aspect ratio from the same composition with its own layout, then recheck every line break.
- **Final renders and paid generations wait for a yes.** Cloud renders and AI media from a renderer's hosted service spend money or credits.
- **Never install on Ade's machine without asking.** Give the install commands; run them only when told to.

## Load these

| Situation | Load |
|---|---|
| Which renderer, how to install, how to render | `references/renderers.md` |
| Writing the composition, determinism, checking frames, fixing failures | `references/build-loop.md` |
| 3D inside a code-built film (Blender, three.js, splats) | `references/3d-in-video.md` |
| Where each tool and claim comes from | `references/sources.md` |
