# 3D inside a code-built film

The full 3D guidance lives in Ade's motion design kit (`blender-motion` and `web-3d-motion` skills). This page covers how 3D gets into an edit.

## Three routes

| Route | Best for | How it reaches the edit |
|---|---|---|
| Blender, rendered to frames | Hero architecture, product, anything that must look photographic | PNG or EXR sequence, or a ProRes file, placed on the timeline |
| three.js captured frame by frame | Web-matched looks, many variants, fast iteration, a scene that also lives on a website | Frames captured from the browser, joined with FFmpeg, or a three.js layer inside a HyperFrames composition |
| Gaussian splats (Spark in three.js) | A real place or object captured from photos or video, flown through | Same as three.js |

## Rules that keep 3D frame-accurate

- One time variable drives everything: `t = frame / fps`. Camera, sun, water and people all read `t`.
- Fixed seeds for any noise, shake or scattered dressing, so frame 120 is the same on every render.
- Motion blur and depth of field in three.js: render several sub-frames across the shutter for each output frame and average them. Start with 8, test 16.
- Render the first, middle and last frame of each shot as stills before any full render.
- If headless Chrome gives a blank WebGPU canvas, try the renderer's GPU flag, then a normal Chrome window.

## Joining frames

```bash
ffmpeg -framerate 24 -i frames/shot03_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 16 \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 shot03.mp4
```

Tag BT.709 on export, so players don't guess the colours.

## Matching 3D to the edit

- The 3D shot's frame range comes from the timing table, never the other way round.
- Export the camera's first and last frame as stills and check them against the neighbouring shots' last and first frames before rendering the whole shot.
- On a match cut into or out of 3D, overlay the two sides at half opacity and check centre, size and brightness. At 1080 px wide, a centre shift over 5 px shows [Crew].
