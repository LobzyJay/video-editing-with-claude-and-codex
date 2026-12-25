# Edit and finish

## Selects and trimming

- Trim every clip to its selected range, with about half a second of handle on each side, before it goes onto the timeline. Hand trimmed selects (not whole camera files) to any other session or tool.
- Pick takes by expression and use: no looking into the lens, no frowning, no stray hands, no visible teleprompter reading on a hold.
- When the director trims clips themselves, stop editing until they arrive, then re-measure every time on the timeline, because all of them change.
- Check each trimmed clip's head and tail against its original audio. A trim that starts inside the first word gets reported, with a re-export or an audio lead-in from the original as the fix.
- Cover same-angle jump cuts with B-roll.

## One timing table

- One table (CSV) drives picture and sound: shot, source, in, out, frame count, voiceover line, sync word, overlay.
- Cut every piece to an exact frame count at the film's frame rate. Do not join clips whose lengths were rounded: the error adds up and the voice drifts.
- Place each voice clip where its picture block starts, cut with sample-accurate trims. No hand-picked delays.
- Seek with accurate ffmpeg seeks, not OpenCV, which can land on an earlier keyframe.
- After each section renders, check its frame count against the table before joining. Measure sync after export; the target is zero frames of error.

## B-roll and match cuts [Ade]

- B-roll must add to the art direction without disturbing the scene. Recommend better shots when a slot is weak, with search terms.
- Match cuts land dead centre: reframe and scale each shot so its subject sits at frame centre at the same size as the shot before, then add a 2 to 3 frame motion-blur push across the cut so it reads as one move.
- Cut stock when the pace drags. Watch for the same shot appearing twice, or three times.
- Don't polish a section that is about to be replaced (a temporary intro). Spend the time on what stays.

## Titles and on-screen text

- Use the exact fonts and layouts from the source project or the approved earlier cut. Copy the font files; never guess.
- When the director shares a reference ("see how they did the text animation"), study it frame by frame and copy the method: spacing, how it enters, how it sits in depth, how it leaves.
- Text can sit behind objects in the scene (palm fronds, a tower) for depth. Matte the foreground object over the text.
- Text over a busy shot: blur and darken the background as the words arrive, rather than adding a box.
- Keep text the same size when asked for "more text"; that usually means one or two more words on screen as they are spoken.
- Don't repeat on screen exactly what the subtitle says at the same moment.
- 9:16 safe zone: keep text between about y=230 and y=1530 on a 1080x1920 frame.

## Picture

- Reformat from the highest-resolution source. A full-height 9:16 crop from 4K is about 1215x2160, so it stays sharp at 1080x1920 with no enlarging. Reframe each shot separately; no blurred bars.
- A vertical version of an approved wide film is a faithful counterpart: same shot order, timing, titles and soundtrack, recomposed. Compare the two at many points (30 or so) before delivering.
- When a framing can't hold the whole subject, get as close as the footage allows and say so.
- One grade across stock, camera footage and renders, kept light so nothing looks doctored. A slow push-in (about 3 to 4 percent per shot) and fine grain help mixed sources read as one film.
- When a shot looks cheap, compare a 200% crop against the camera original before changing anything. It is often the previous grade, not the resolution.
- Slow motion from repeated frames judders. Use optical-flow in-betweens and fall back to real frames where the flow fails.
- Pin colour conversions to BT.709 on decode and encode, and diff untouched frames against the source after any render.

## QC before every delivery

- Look at stills across the whole film at 200%: edges, skin, text, transitions, stale frames, stray frames from another shot.
- Confirm length, resolution, frame rate and frame count with `ffprobe`.
- Check every claim, number and phone number on screen against what has been approved.
- Delete old test outputs before re-rendering, and surface errors, so a silent failure never ships a stale frame.
