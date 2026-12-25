# CapCut manual steps

## Writing steps an editor can follow

- One action per line, starting with the verb and the exact button name in bold.
- Give times as the timeline shows them (`00:04`), and clip names as the editor named them.
- Group by pass: import, lay clips, trim, text, audio, captions, export. Don't mix passes.

Example:

```
Import
1. Click **Import** and select every file in 01_clips and 03_audio.
2. Drag 02_roughcut.mp4 to the top track, mute it, lower its opacity to 30%. It is your guide.

Lay clips
3. Drag 010_hook.mp4 onto the main track at 00:00.
4. Trim its end to 00:02 (drag the right edge until the playhead reads 00:02).
```

## Auto captions

Text > Auto captions (in some versions: Captions > Auto captions), choose the spoken language, Generate. Then proofread every line against the script. To use a proofread file instead: Text > Local captions > Import, pick the `.srt`.

Style once, then apply to all: select one caption, set font, size, outline, position inside the safe area, and turn on the option that applies the style to every caption.

## Export settings

| Field | Social | Master |
|---|---|---|
| Resolution | 1080p | 1080p or 4K to match the source |
| Frame rate | Match the project (25 or 30) | Match |
| Bitrate | Higher, or Custom about 20 to 40 Mbps | Custom 40 Mbps or more |
| Codec | H.264 | H.264 or HEVC |
| Format | MP4 | MP4 or MOV |

Menu names move between CapCut versions. If a step doesn't match, ask the editor for a screenshot rather than guessing.
