# Run sheet: brief to delivered file

Marks: **[Ade]** from Ade's own jobs. **[Crew]** adapted from the Film Crew prompt cards (see `../../video-editing-workflow/references/sources.md`). **[Research]** from the sources list.

## 1. Brief, in one file

Write `BRIEF.md` before touching media. Fill every line; a guessed line is marked `[DEFAULT]` and logged.

```
Project:        <name>
Platform/sizes: <9:16 1080x1920 master; 4:5 1080x1350; 16:9 1920x1080>
Length:         <seconds> at <fps> = <frames> frames, numbered 0 to <frames-1>
Viewer:         <who, where they watch, sound on or off>
Promise:        <one sentence the viewer should leave with>
Last image:     <the frame that proves the promise, with the exact end copy>
Must keep:      <logo lockup, legal line, phone number, approved claims, word for word>
Restriction:    <one visual limit, e.g. only the sun and its reflections are warm orange>
Music:          <supplied track / search terms / none>
Voice:          <supplied / ElevenLabs voice and pace / none>
Deadline:       <date>
```

The restriction line matters. One visual limit gives the film a look and stops every shot being solved a different way [Crew].

## 2. Plan backwards [Crew]

1. Write the last image first and reserve clean space for the end copy.
2. Write the reveal or key moment second.
3. Then the opening: three one-line openings, each showing the viewer something different first. Pick one and write why in `DECISIONS.md`.
4. Break the runtime into beats. Every beat gets a shot ID, first frame, last frame, subject, action and the reason for the cut.

## 3. Timing table in frames

One CSV drives picture and sound (`../../post-production/templates/timing-table.csv`). Use half-open ranges: a shot's out frame is the next shot's first frame.

```
shot,start,end,frames,source,in_tc,vo_line,sync_word,overlay,cut_reason
S01,0,60,60,A012_C003.mov,00:00:04:12,,,,"ticket enters"
S02,60,120,60,A014_C001.mov,00:01:10:03,"Every morning starts here.",starts,,"hand closes"
```

Check before building:

- Ranges are continuous: each `start` equals the previous `end`, with no gaps or overlaps.
- The last `end` equals the total frame count from the brief.
- `frames` equals `end - start` on every row.

A ten-line script does this; run it every time the table changes.

```python
import csv, sys
rows = list(csv.DictReader(open(sys.argv[1])))
total = int(sys.argv[2])
prev = 0
for r in rows:
    s, e = int(r["start"]), int(r["end"])
    assert s == prev, f"{r['shot']}: starts at {s}, previous ended at {prev}"
    assert e > s, f"{r['shot']}: empty or reversed range"
    prev = e
assert prev == total, f"table ends at {prev}, film is {total} frames"
print("timing table OK:", len(rows), "shots,", total, "frames")
```

## 4. Folder layout

```
<project>/
  BRIEF.md  DECISIONS.md  timing.csv
  source/        read-only copies of what was supplied
  selects/       trimmed clips with handles
  audio/         vo/, music/, sfx/, mix/
  gfx/           titles, end card, code-built graphics
  renders/       v01/, v02/ ... never overwrite a version
  qc/            qc_check.py output per version
```

## 5. Build order

1. Silent assembly from the timing table, end card and reveal placed first, the rest fitted around them [Crew].
2. Two versions of the central cut, identical everywhere else: A cuts on the action, B waits for the result to land. Render both, watch both straight through without scrubbing, keep the one where the visual link is clearest and log the deciding frame [Crew].
3. Voice placed at the start of its picture block, sample-accurate [Ade].
4. Music: run `tools/beat_grid.py`, then move cuts to the nearest beat where it doesn't break a sync word. Big moments land on bar starts. Hide music edits under picture cuts on phrase boundaries [Ade].
5. Effects only where something visible happens. A short J-cut of sound before the picture arrives, and a small silence around the key hit [Crew].
6. Trim repeated information. Give saved frames to the reveal or the end card hold [Crew].
7. Captions, grade, titles, then export a review copy with burned timecode and a clean copy without overlays [Crew].

## 6. Versions and handoff

- Each round is `vNN` with a three-line change note. Never overwrite a file the director has seen.
- Leave `HANDOFF.md` when the job stops mid-way: current version, what's done, what's open, the exact commands to rebuild the current render.
