# Colour

The full grading rules live in `../video-editing-workflow/references/color-grading.md`. This is the order of work and the handoff.

## Order of work

1. **Technical transform.** Log or HDR footage to the delivery colour space (Rec.709 for almost all web and TV). Use the camera maker's LUT or a colour-managed project, never a creative LUT as the first step.
2. **Balance.** Each shot neutral: exposure, white balance, contrast. Use scopes (waveform, vectorscope, parade), not the monitor alone.
3. **Match.** Shots in the same scene match each other. Pick a hero shot and match the rest to it.
4. **Look.** One creative look over the whole film, applied once (a group, adjustment layer or timeline node), kept subtle.
5. **Shot fixes.** Power windows, skin, sky, last.

## Rules

- Skin tones sit on or near the vectorscope skin line. Check every face.
- Mixed sources (camera, stock, AI) get one grade so they read as one film. Fine grain helps.
- Pin colour tags to BT.709 on export; a missing tag makes players guess and the picture shifts.
- When the director says "warmer" or "more contrast", move a little. Show before and after on the same frame.

## In each NLE

| NLE | Where |
|---|---|
| Resolve | Color page. Nodes: one for balance, one for match, the look on a timeline node. LUTs via node > LUT. |
| Premiere Pro | Lumetri Color panel. Balance on each clip, look on an adjustment layer above the cut. |
| CapCut | Adjust panel per clip; Filters for looks. Limited scopes, so check on a calibrated screen and a phone. |
| FFmpeg | `lut3d`, `eq`, `colorbalance`; see the workflow skill's colour reference. |
