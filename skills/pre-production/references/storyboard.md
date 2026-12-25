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
