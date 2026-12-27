# Storyboard

## Words first

Every frame is a short text panel before it is a picture: frame number, shot ID, what we see, what moves, what we hear, length. That is enough for most edits and costs nothing. Use the same IDs as the shot list.

```
Frame 03 | Shot 03B | 2.0 s
SEE: CU, hands pour coffee, steam rising, warm window light from left
MOVE: slow push in, about 4%
HEAR: VO "Every morning starts here." Pour sound up.
TEXT: none
CUT OUT: match on the steam into frame 04
```

## Board it backwards [Crew]

1. Board the final frame first, with clean space reserved for the exact approved copy.
2. Work back to the image that sets up the payoff. Put the opening and closing frames side by side: they should rhyme.
3. Every panel answers three questions: where should I look, what moved, why do we cut here?
4. Block foreground, subject and background as simple shapes. Note the focal point as a position in the frame (for example 58% across, 42% down), so a match cut can line up exactly.
5. Draw the extreme poses and the frame of contact. Add a breakdown only when the path between them is ambiguous.
6. Keep screen direction through neighbouring shots unless a visible turn motivates the reversal.
7. Camera motion as a dashed arrow, object motion as a solid arrow. Captions under the frame, away from the action.

Panel record, one per frame: ID and frame range, what the audience knows at this point, shot size and subject position, action, camera move and incoming eyeline, cut trigger and next panel ID, source asset or drawing still needed.

## Check the board before anyone shoots or renders [Crew]

- Hide the captions and read the panels in order. Fix any move that needs a caption to make sense.
- Shrink the board until each panel is 120 px wide. The point of focus must survive.
- Frame ranges are continuous and add up to the exact runtime.
- Watch the animatic once muted at phone size. Name the first frame where attention drifts and revise that beat before adding any polish.

## When to make images

Make picture frames only when the director asks, or when the look can't be agreed in words (a new location, a VFX shot, a camera move that is hard to describe). Options, cheapest first:

1. **Frame grabs** from reference films or the director's mood board, with the source noted.
2. **Rough sketches** described for the director to draw.
3. **AI frames** (Kling, Higgsfield, or another connected image tool). These spend the user's credits: say how many frames, which tool, and the cost if the tool shows it, and wait for a yes. Keep the same seed, aspect ratio and style words across frames so the board reads as one film.

AI frames are for planning only. Never put an AI frame in the edit as if it were shot footage unless the director asks for it.

## Animatic

An animatic is the storyboard timed to the scratch voiceover or music: each frame held for its beat's length, cut together as a video. It answers "does the timing work?" before anyone shoots. Build it with FFmpeg from numbered stills and the scratch audio, or in the NLE by dropping stills onto the timeline to the timing table.

```bash
# frames as frame_01.png, frame_02.png ...; durations listed in frames.txt (FFmpeg concat format)
ffmpeg -f concat -safe 0 -i frames.txt -i scratch_vo.wav -c:v libx264 -pix_fmt yuv420p -r 25 -c:a aac -shortest animatic_v01.mp4
```

`frames.txt` looks like this (repeat the last file once with no duration, a concat demuxer quirk):

```
file 'frame_01.png'
duration 2.0
file 'frame_02.png'
duration 1.5
file 'frame_02.png'
```
