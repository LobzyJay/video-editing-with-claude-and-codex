# Boards

## Shape of a good board

- **Top line:** the question the board answers.
- **Three to five directions**, each in its own row or page, each with: a name in two or three words, one line of intent, four to eight frames, a palette strip, the pace (average shot length from the breakdowns), the sound in one line, and what it takes to make (shoot, stock, AI, motion design).
- **Labels on every frame:** reference id, title and maker, `REF ONLY` or `AI CONCEPT` where it applies.
- **Questions next to the direction they affect**, not in a list at the end.

## Formats

| Format | When | How |
|---|---|---|
| Single image | Quick reaction in a chat | FFmpeg `tile` from chosen frames (below) |
| Page or doc | Sharing with a client or crew | A Claude page or doc, or the user's own Figma, Milanote or Miro |
| Inside the NLE | Editors who think on a timeline | A "REFS" bin or a stringout timeline of reference stills and clips, markers naming each direction |
| PDF | Formal pitch | Export the page or doc to PDF |

For a client-facing board, use the client's brand fonts and a neutral background so the references carry the colour.

## Quick board image

Name chosen frames in order (`A01.jpg`, `A02.jpg` and so on), then:

```bash
ffmpeg -pattern_type glob -i 'A*.jpg' -vf "scale=480:270:force_original_aspect_ratio=decrease,pad=480:270:(ow-iw)/2:(oh-ih)/2:color=0x111111,tile=4x2:padding=8:margin=8:color=0x111111" -frames:v 1 direction_A.jpg
```

Stack several direction strips into one board:

```bash
ffmpeg -i direction_A.jpg -i direction_B.jpg -i direction_C.jpg -filter_complex vstack=inputs=3 board_v01.jpg
```

## Stringout in the NLE

- **Resolve:** a bin named `REFS`, a timeline `refs_stringout` with each direction separated by a 1-second slug and a marker named for the direction.
- **Premiere Pro:** the same as a sequence; Freeform view in the bin for a quick visual board.
- **CapCut:** a draft named `REFS`, one reference per clip, a text title at the start of each direction.

Never let reference media leak into the real timeline. Keep it in its own bin, labelled, and remove it from the project before handing it off.

## Narrowing

When the director reacts, capture it in `templates/look-and-feel.md`: the chosen direction (or the mix), the rules it sets (pace range, palette, type, grade, sound), and what's ruled out. That page goes into `00_brief/` and the pre-production skill builds the brief from it.
