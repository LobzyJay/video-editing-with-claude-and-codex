# Keying, matting and stabilisation

Marks: **[Ade]** comes from Ade's own jobs. **[Research]** comes from the sources in `sources.md`.

## Pick the right cut-out method

| Footage | Method |
|---|---|
| Evenly lit green or blue screen, good codec | FFmpeg `chromakey` plus `despill` [Research] |
| Uneven screen, shadows, 4:2:0 phone footage, no screen at all | A video matting model: Robust Video Matting (RVM) or MatAnyone [Research] |
| A hand or finger over a screen, deep skin in shadow | SAM2 with positive points on the hand and negative points on the glass, filled as one solid shape [Ade] |
| One still image or a product | BiRefNet, refined with ViTMatte or pymatting from a trimap [Research] |

Never key deep skin on brightness. Shadowed skin and dark glass have the same values [Ade].

## Green screen with FFmpeg [Research]

```bash
# Test on 2 seconds first. Raise similarity until the green edge goes; stop before hair goes see-through.
ffmpeg -ss 5 -t 2 -i plate.mov -i bg.mp4 -filter_complex \
 "[0:v]chromakey=0x00FF00:0.10:0.05,despill=type=green[fg];[1:v][fg]overlay=shortest=1" test.mp4
```

- Start at similarity 0.10 and blend 0.05. 0.1 to 0.2 is normal; 0.3 and up eats the subject.
- Sample the real screen colour from the plate instead of pure `0x00FF00`.
- 4:2:0 footage smears colour at edges, so expect halos. Matting usually beats keying there.
- Keep alpha in ProRes 4444 (`-c:v prores_ks -profile:v 4`) or a PNG sequence between steps.

## Video matting [Research, Ade]

- RVM keeps the edge steady across frames because it carries a recurrent state. Feed frames in order and pass the state back each time; never run it on shuffled frames.
- RVM `downsample_ratio`: 0.25 for a 1080p portrait, 0.4 for 1080p full body, 0.125 for 4K portrait, 0.2 for 4K full body. Aim for 256 to 512 px on the short side after downsampling.
- Export alpha and foreground separately (`--output-alpha`, `--output-foreground`), not only the composite, so the edge can be refined and the grade applied to the subject alone.
- MatAnyone is the stronger choice when a frame-by-frame model flickers. Give it a clean first-frame mask.
- Per-frame models (BiRefNet) flicker on video unless you smooth the masks over time.
- For the newsreader job, the presenter was re-cut with a video matting model, and Ade chose the clean-edge option after comparing two. Show two edge options side by side as stills before rendering the whole section [Ade].
- Put cutaways on their own B-roll track inside the presenter comp, so the lower third and ticker never jump at a cut [Ade].
- Overlay-check every matte on the first, middle and last frame, and through any occlusion, at 200% [Ade].

## The news presenter job [Ade]

The presenter was filmed against marble, not a green screen, so she was cut out with a matting model and placed on a new set. What worked, in order:

1. **Check the source first.** Her first file was a 3 Mbps export of a 151 Mbps 4K camera file. Any cut-out on top of that has a soft, blobby edge. Rebuild from the camera original before judging edges.
2. **Design on stills, approve before anything moves.** Background options went out as stills (plain colour, light, blurred city, studio), and nothing was animated until the director picked one.
3. **Match the camera.** An aerial city behind an eye-level presenter looked fake, because the perspective and scale disagree. An eye-level plate fixed it.
4. **Generated plates:** brief them for eye level, an 85mm portrait look, an empty centre, light from the same side as her key light, and no people, text, logos or furniture. Ask for it sharp; add the lens blur yourself. Crop tight, the way a long lens would see the set.
5. **Sit her in the plate:** lens blur with round bokeh (not a smear), light wrap from the plate onto her edges, a faint shadow only where she would cast one, and matched colour temperature, contrast, noise and sharpness between her and the plate.
6. **Soft comp and hard comp:** a solid core matte for the body, a feathered edge layer for hair, plus light wrap. Show it beside the director's own idea as stills and let them pick.
7. **Light backgrounds show every halo around dark hair.** Rebuild the edge colour from her own hair.
8. **Fine detail:** the person model dropped her long nails. Merge a second cut-out model that holds fine detail.
9. **Motion:** a barely visible 2 percent push-in over her section, with the background moving a little slower than her for depth.
10. **Clean the plate:** paint out stands and stray kit; ask before removing things like a mic pack.
11. **Graphics never sit behind the presenter.** Text behind a subject is for scenery shots only.

## Matte hygiene [Ade]

- Premultiply colour by alpha before any warp or blur; unpremultiply once at the end.
- Pull the edge in 1 to 2 px and feather 1 to 1.5 px. Inpaint edge colours if green or the old background shows.
- Remove low-saturation grey islands and keep the largest connected piece. Draw rigid objects (a phone, a table edge) as exact shapes.

## Stabilisation

### vid.stab, two passes [Research]

```bash
ffmpeg -i in.mp4 -vf vidstabdetect=shakiness=5:accuracy=15:result=t.trf -f null -
ffmpeg -i in.mp4 -vf "vidstabtransform=input=t.trf:smoothing=10:optzoom=2:zoomspeed=0.25:interpol=bicubic,unsharp=5:5:0.8:3:3:0.4" \
 -c:v libx264 -crf 16 -preset slow out.mp4
```

- `shakiness` 1 to 10 (10 for very shaky). `smoothing` is frames each side; higher is smoother but fights intended pans. `tripod=N` in both passes locks to frame N for a locked-off look.
- Both passes must see the same frames at the same rate. Apply any `fps` change identically in both, or before both.
- `optzoom=2` zooms adaptively to hide borders. Check how much it crops on the widest frame.

### Rules from Ade's jobs [Ade]

- Stabilise first, from the camera originals, before sharpening, grading and graphics.
- Mask the moving subject out of the motion solve, or the person's movement reads as shake.
- On follow shots, smooth over about 0.3 s; don't lock. Don't correct scale on walk-ins.
- Measure shake in its own band (above about 1.5 Hz). A plain jitter number counts the intended pan as shake.
- For heavy shots, OpenCV optical flow with a clamped, smoothed trajectory gives more control than vid.stab. Plot the path before tuning.
- Stream frames (decode, warp, encode). Holding full-resolution frames in memory kills the job on a small box.
