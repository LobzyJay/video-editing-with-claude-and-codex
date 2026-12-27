# Self-review: checking your own export without eyes or ears

You can look at frames and read numbers. You can't watch at speed or listen. So every check here turns watching and listening into frames and numbers. Run them on every version before anyone sees it.

## 1. Measured QC

```bash
python3 tools/qc_check.py renders/v03/film_9x16_v03.mp4 --out qc/v03 \
  --expect-duration 15 --fps 24 --size 1080x1920 --lufs -14 --max-true-peak -1.5 --max-shot 4
```

Read `qc/v03/qc_report.md`. Any line under **Fail** is fixed before anything else. Every line under **Look at** gets a decision: intended (say so in the delivery note) or fixed.

| Report line | Usual cause | Fix |
|---|---|---|
| Flash frame | A clip one or two frames too long at a join, or a stray frame from the next shot | Re-trim on exact frame counts from the timing table |
| Black in the middle | A gap in the timeline, or a missing clip | Check the timing table is continuous |
| Frozen picture | A still held on purpose, a render that repeated a frame, or a clip that ran out | Hold is fine if intended; otherwise extend the source or re-render |
| Silence | A gap in the music edit, or VO placed late | Close the gap or cover it |
| Duration off | Rounded clip lengths adding up | Cut every piece to an exact frame count |
| True peak over | Limiter missing or set too high | Limit to -1.5 dBTP and re-measure |

Cut detection uses the scene score. It misses dissolves and slow continuous camera moves, and can fire on flashes of light. On a film built from long camera moves, lower `--scene` to 0.2 or trust the timing table over the cut list.

## 2. Look at the images, not only the numbers

- **`first_frame.png` and `last_frame.png`.** The first frame is the hook, not black or a logo fade. The last frame is the clean end card.
- **`contact_sheet.png`.** Read it like a storyboard. Can you follow the story with no sound and no text? If not, the picture isn't doing its job.
- **`cut_NN_*.png` pairs.** Left is the last frame before the cut, right is the first after. Flag any jump in eyeline, light direction, screen direction, or a subject that changes size for no reason. On a match cut, the matched shape must sit at the same centre and size.
- **`phone_360.png` and `mid_frame_360w.png`.** This is the phone at arm's length. The subject, the main title and the end line must still read here.

## 3. The muted phone-size pass [Crew]

Do this once per version, after the QC passes.

1. Make a strip of one frame every half second at 360 px wide:
   ```bash
   ffmpeg -i film.mp4 -vf "fps=2,scale=360:-2,tile=10x4" -frames:v 1 qc/v03/strip_360.png
   ```
2. Read it in order, as the viewer would scroll. Name the first frame where nothing new happens for more than about 1.5 s on a reel (3 s on a brand film). That is where attention drifts.
3. Fix that beat first, before any polish: trim it, move the reveal earlier, or give the eye a new target.

## 4. Text on screen, character by character [Crew]

Speech-to-text and render bugs both corrupt text, and a wrong phone number ships easily.

1. For every title, caption and end line, grab a frame from the middle of its hold at full size:
   ```bash
   ffmpeg -ss 12.5 -i film.mp4 -frames:v 1 qc/v03/text_end_card.png
   ```
2. Read the text from the image and compare it with the approved copy letter by letter: apostrophes, capitals, punctuation, line breaks, numbers.
3. Check every descender (g, j, p, q, y) and the final punctuation for clipping by a mask, the frame edge or a safe-zone crop.
4. Check the font actually loaded: compare the letter shapes and the measured width with the approved still. A fallback font is the most common silent failure in code-built titles.
5. Grab the same text from each size (9:16, 4:5, 16:9). Line breaks change on every resize; re-read each one.

## 5. Sound, without hearing it

1. **Loudness and peaks** come from the QC report.
2. **Transcribe the export back** and compare it with the script:
   ```bash
   whisper renders/v03/film.mp4 --model small --language en --output_format srt --output_dir qc/v03
   ```
   Every scripted line must be present, in order, with no repeated or cut-off words. A word missing at a clip head means a trim started inside it.
3. **Sync.** Compare each line's start time in the transcript with its `start` frame in the timing table. Off by more than 2 frames is a fix.
4. **Captions.** If captions are burned in, their timing must match the transcript within 2 frames at the start, middle and end of the film.
5. **Music edits.** Each music splice sits on a beat from `beat_grid.py` and under a picture cut. List the splice times in the delivery note so the director can listen to exactly those moments.
6. **Silence around the key hit** is intended; say so, so it isn't read as a dropout.

## 6. Second pass

Re-render, re-run every check, and compare the new contact sheet with the last one. Two clean passes in a row before delivery. Then write the delivery note.

## What still needs a person

Say these plainly in the delivery note, every time:

- One listen with sound on, naming the music splice times and the loudest moment.
- One full watch at normal speed for rhythm, which frames can't show.
- Any claim, price or name on screen that isn't in the approved copy.
