# Colour grading and matching

Marks: **[Ade]** from Ade's own jobs. **[Research]** from `sources.md`. Deep-skin, food and product grading rules are in the `commercial-post-production` skill; load it for those.

## Order of work [Research, Ade]

1. Convert log footage to Rec.709 with the camera maker's LUT first. Never balance or match log against Rec.709.
2. Balance each shot: white balance, exposure, black level.
3. Match shots to one hero frame.
4. Apply one look across the whole film, kept light.
5. Local work inside masks (skin, sky, product) last.

## Look and LUTs [Research]

```bash
ffmpeg -i in.mp4 -vf "lut3d=file=look.cube:interp=tetrahedral" -c:v libx264 -crf 16 out.mp4
```

- Use tetrahedral interpolation for LUTs.
- A LUT has no spatial awareness: no noise reduction, sharpening or vignette. Do those as separate filters.
- Mix a strong LUT back with the original rather than running it at full strength.
- Desaturating warm tones in HSL turns them brown. Shift hue or rebalance RGB instead.

## Measure, don't eyeball [Research, Ade]

- Use scopes on stills before and after: `ffmpeg -i f.png -vf waveform=g=green:fl=numbers,format=yuv420p wf.png` and `-vf vectorscope=m=color3` for hue.
- Targets on display-referred footage: blacks just above 0, mid-grey around 0.45 median, skin hue around the skin line on the vectorscope.
- Match shots by numbers: channel means and black level against the hero frame, with the same values inside a skin mask. Script it (NumPy, or a colour transfer library) and re-measure after.
- Measure skin in Lab before and after every grade. Lightness and a* must not drop on deep skin [Ade].

## Ade's look rules [Ade]

- One grade across stock, camera footage and renders, light enough that nobody notices it was graded ("not doctored").
- Light example that worked across mixed stock: `eq=contrast=1.05:saturation=0.9:gamma=0.98,colorbalance=rs=0.03:bs=-0.03:rh=0.02:bh=-0.03,vignette=PI/5` plus fine grain.
- 3D renders: less brown, more contrast, a soft dark gradient at the bottom where text sits.
- Separate outdoor and indoor presets. Show before and after for every look change.
- When asked to "tune it a bit", tune it a bit.

## Colour accuracy in the pipeline [Ade, Research]

- Pin BT.709 on every decode and encode (`in_color_matrix=bt709`, `out_color_matrix=bt709`), and diff untouched frames against the source after a render.
- Use `zscale` for colour conversions from 10-bit sources; libswscale has a range gain error there.
- cv2 decodes about 1.2 levels darker than a BT.709 ffmpeg decode. Correct for it or decode through ffmpeg.
