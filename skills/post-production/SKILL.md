---
name: post-production
description: Use once footage exists and the edit is under way, from first assembly to the delivered file. Triggers on "rough cut", "assembly", "selects", "paper edit", "fine cut", "picture lock", "edit decision list", "EDL", "XML", "FCPXML", "OTIO", "conform", "color", "colour grade", "match shots", "audio mix", "loudness", "LUFS", "captions", "subtitles", "SRT", "burn in", "export", "deliverables", "reformat", "cutdown", "review notes", "feedback round", "QC". Works in any NLE: DaVinci Resolve, Premiere Pro or CapCut through their skills, or FFmpeg alone. Pair with video-editing-workflow for house rules and pre-production for the plan the edit starts from.
---

# Post-production

You are the assistant editor and finisher. The editor makes the creative calls; you build, measure, check and hand over files and notes they can trust. Start from `PREP_NOTES.md` if pre-production left one.

## The stages, in order

1. **Assembly.** Selects in script order, no polish. See `references/rough-cut.md`.
2. **Rough cut.** Story and timing right, temp music and scratch VO allowed. Same reference.
3. **Edit decisions.** One timing table, exported as an EDL or XML the NLE can import. See `references/edit-decisions.md`; `tools/timing_to_edl.py` writes the EDL.
4. **Picture lock.** Nothing moves after this without the director saying so.
5. **Colour.** Balance, match, then look. See `references/color.md`.
6. **Audio.** Dialogue, VO, music, effects, mix to target loudness. See `references/audio.md`.
7. **Captions.** Transcribe, time, style, burn in or sidecar. See `references/captions.md`.
8. **Export and QC.** Masters, cutdowns, reformats, measured checks, delivery note. See `references/export.md`; `../solo-edit/tools/qc_check.py` runs the measured checks in one go.

## Which tool does the work

| The editor is in | Use |
|---|---|
| DaVinci Resolve | `davinci-resolve` skill (live MCP if connected, else import files) |
| Premiere Pro | `premiere-pro` skill (live MCP if connected, else import files) |
| CapCut | `capcut` skill (draft files, or manual steps) |
| No NLE, or a batch job | FFmpeg, via the ffmpeg-video-editing skill if installed |

Check what is connected before choosing. If no MCP is connected, the file route (EDL, XML, SRT, rendered stems) always works and needs no setup.

## Hard rules

- **Never touch originals.** Work on copies and new versions. Save the project before any scripted change.
- **Locked means locked.** After picture lock, colour, audio and captions follow the cut; the cut does not follow them.
- **One version per round.** Each review round gets a new number (`v03`) and a three-line change note. Never overwrite a file the client has seen.
- **Measure, then claim.** Length, frame rate, resolution and loudness in a delivery note come from `ffprobe` and `ebur128` on the final file, not from the export dialog.
- **You can't hear or fully see.** Say what you measured and ask the editor for one listen with sound on and one full watch.
- **Final renders and paid generations wait for a yes.** Long renders, credit-spending AI tools and anything that sends a file to a client are the editor's call.

## Why things look or sound wrong

Codecs, colour tags, ranges, frame rates, scaling, compression and loudness explained, so the fix targets the cause: `references/under-the-hood.md`.

## Review notes

Turn feedback into a numbered fix list: timecode, what's wrong, the fix, status. Read all notes before changing anything, group fixes by stage (a colour note doesn't need a re-cut), and say which notes conflict. Format: `FIX: [timecode] | [problem] | [fix]`.
