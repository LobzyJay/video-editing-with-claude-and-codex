# GFX, titles and motion graphics

Marks: **[Ade]** from Ade's own jobs. **[Research]** from `sources.md`. For motion principles and Blender or After Effects work, use the skills in Ade's motion design repo (`motion-design`, `blender-motion`, `aftereffects-motion`).

## Pick the tool

| Job | Tool |
|---|---|
| Simple titles, lower thirds, subtitles | Pillow or ASS subtitles rendered at full resolution, composited in one ffmpeg graph |
| Animated type, counters, data, UI | Remotion (React), with the official Remotion agent skills installed [Research] |
| Real 3D: buildings, camera fly-throughs, line drawings growing into solids | Blender (bpy), rendered locally or on a render service once the director says go |
| After Effects projects the director already has | AE via MCP or JSX, from the motion design repo |

Remotion skills install with `npx skills add remotion-dev/skills`; they work for Claude Code and Codex [Research].

## Type [Ade]

- Exact fonts from the source project only. Copy the files into `fonts/`. Set variable-font weight explicitly.
- Render text at the output resolution. Never scale a rendered title up.
- Study a reference title frame by frame and copy the method. One that worked: wide letter spacing, a left-to-right reveal that sharpens out of a blur, over a blurred, darkened background.
- Colour and weight are the director's call. Gold, bold or a light swipe only when asked; white regular type is a common answer.
- Depth: put the title behind a foreground object (trees, a tower) by matting the object over the text.
- Big numbers can rise from behind the scene, timed to the word in the voiceover.
- Subtitles help on mute. A dark box with key words in the brand accent worked. Don't let a headline repeat the subtitle at the same moment.

- Text is always the last layer. No film grain and no wide soft glow on text; use a tight 1 to 2 px shadow, or a soft dark gradient behind it for contrast.
- Draw text at 4K and scale down, so it stays crisp on phones.
- Check the font has every glyph you need (currency signs, accents) before rendering. A missing glyph renders as an empty box.
- Made-up channel names, mastheads and logos must not copy a real network, paper or brand.
- Luxury touch on a logo: a faint line or gradient sweep, never obvious.

## Motion [Ade]

- Calm luxury motion: overshoot 2 percent or less, float 2 px or less, slow moves.
- Stills need real moves: parallax from depth, a true 3D camera, or layers separated in depth. A slow zoom on a still reads as "not immersive".
- Rest at exactly 1:1 scale when the shot settles, for crispness. Lanczos while moving.
- Motion blur at a 180 degree shutter, with samples no more than 3 to 4 px apart.
- Every transition is motivated and different: match-move push-throughs, whip pans, light streaks, a paper wave, a dive through a dark floor. Never the same one everywhere.
- A curved horizon or dome means a slight curve. The first attempt at "curved" was too strong.

## Sharp graphics [Research, Ade]

- Composite graphics in premultiplied RGBA, then convert to YUV once, at the end.
- Thin lines and small type flicker in 4:2:0. Make hairlines at least 2 px at 1080p, or deliver a 4:4:4 master for review.
- Check every graphic over its real frame for collisions with faces, products and platform buttons, take by take.
