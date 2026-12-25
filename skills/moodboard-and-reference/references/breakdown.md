# Breaking down a reference

## The measurable part

`tools/reference_breakdown.py` runs FFmpeg on a video file you have and writes, into one folder:

- `cuts.csv`: every detected cut with its time and the length of the shot before it
- `summary.txt`: duration, frame size, frame rate, cut count, average and median shot length, cuts per minute, shortest and longest shot
- `sheet.jpg`: a contact sheet of evenly spaced frames
- `palette.png`: the main colours as swatches

```bash
python3 <this-skill-folder>/tools/reference_breakdown.py reference.mp4 -o refs/R03_breakdown
# long files: sample only part, and use a higher threshold if it over-detects
python3 <this-skill-folder>/tools/reference_breakdown.py film.mov -o refs/R07 --minutes 10 --threshold 0.4
```

Cut detection uses FFmpeg's scene score. It misses dissolves and soft cuts and can fire on flashes and whip pans. Treat the numbers as close, and spot-check a few cuts against the file. Default threshold 0.3; raise to 0.4 or 0.5 for handheld or flashy footage, lower to 0.2 for slow, similar shots.

## What the numbers mean

| Average shot length | Usually reads as |
|---|---|
| Under 1 s | Hype reel, trailer, music-driven social |
| 1 to 2.5 s | Energetic ad, fast social |
| 2.5 to 5 s | Brand film, considered ad |
| 5 s and over | Documentary, luxury, interview-led |

Compare references against each other, not against a rule. "R03 cuts twice as fast as R05" is the useful sentence.

## The judged part

Watch it, then write one line each:

| Element | Look for |
|---|---|
| Structure | Where the hook lands, where the turn is, how it ends |
| Framing | Lens feel (wide and close, or long and compressed), headroom, symmetry, how much negative space |
| Movement | Locked off, handheld, gimbal, drone, speed ramps |
| Colour | Warm or cool, contrast, saturation, skin, what colour the shadows are |
| Light | Hard or soft, time of day, practicals in shot |
| Type | Font family, size, where it sits, how it enters and leaves |
| Transitions | Hard cuts, match cuts, whips, masks, dips; how often they repeat |
| Sound | Music style and tempo, when it drops in, voice or no voice, sound design up front or underneath |

End each breakdown with "Take" (two or three things to borrow as principles) and "Avoid" (one thing that wouldn't suit this job).
