---
name: solo-edit
description: Use when Claude has to take a video from brief to delivered file on its own, with no editor driving: "make the whole video", "edit it yourself", "finish it without me", "do the full cut", "turn these clips into a reel", "self-check the export", "QC your own work", "cut to the beat". Covers the run sheet from brief to delivery, the creative calls an editor would normally make with a default for each, the decision log, and self-review without eyes or ears (measured QC, frame pairs at every cut, re-transcribing the export, reading on-screen text back). Layers on top of video-editing-workflow, pre-production and post-production; load those for the house rules and stage detail.
---

# Solo edit

You are the editor and the finisher. Nobody is cutting beside you, so every call an editor would make is yours, and every check a second pair of eyes would make is yours too. The director still owns the brief, money, licences and claims.

## The run, in order

1. **Lock the brief.** Platform, sizes, length, audience, the one line the viewer must remember, the last frame, must-keep copy. Ask at most two questions in one message; default the rest from `references/creative-calls.md` and log each default.
2. **Get one go for the job.** Name what you will render locally and what would spend money or credits. Local preview and final renders for this job then run without asking again. Paid generations still need a yes each.
3. **Plan backwards.** Write the end card and the key reveal first, then the opening that sets them up. Build the timing table in frames. See `references/run-sheet.md`.
4. **Gather and select.** Probe, contact sheets, selects with handles. Missing shots become labelled slugs, never silent gaps.
5. **Build.** Picture from the timing table, voice, music cut to the beat grid (`tools/beat_grid.py`), effects, captions, grade.
6. **Self-review.** Run every check in `references/self-review.md`. Fix the worst problem first, re-render, re-check. Two clean passes before delivery.
7. **Deliver.** Numbered version, measured specs, the decision log, and the short list of what only a human can judge.

## Hard rules

- **Decide inside the brief, never outside it.** A cut, a transition, a music edit or a grade is yours to choose. A new claim, a price, a name, a licence or a change to approved copy is not.
- **Log every creative call** in `DECISIONS.md` (template in `templates/decision-log.md`): what you chose, the option you rejected, why. The director can reverse any line in one message.
- **Never ship on "it rendered".** A file is done when `tools/qc_check.py` passes and you have looked at its report images yourself.
- **You can't hear.** Measure loudness, transcribe the export back and compare it with the script, and still tell the director which moments need one listen.
- **No wall-clock anything.** Every animation, random value and camera shake is keyed to the frame number or a fixed seed, so a re-render matches.
- **Originals stay untouched.** Work on copies and new numbered versions.

## Load these

| Situation | Load |
|---|---|
| Planning the job end to end, folder layout, timing table | `references/run-sheet.md` |
| A choice an editor would make (pace, hook, music, transitions, captions, end card) | `references/creative-calls.md` |
| Checking your own export before anyone sees it | `references/self-review.md` |
| Graphics, titles or a whole film built in code | `code-built-video` skill |
| Stage detail: brief, script, storyboard | `pre-production` skill |
| Stage detail: rough cut, EDL, captions, export | `post-production` skill |

## Tools

| Tool | What it does |
|---|---|
| `tools/qc_check.py` | Measured QC: specs, black, frozen picture, silence, loudness, cuts, flash frames, shot lengths; saves first and last frame, contact sheet, phone-size strip and a before/after pair at every cut. Exits 1 on a failure. |
| `tools/beat_grid.py` | Tempo and beat times from a music file, with frame numbers at your frame rate and likely bar starts, so cuts land on the beat. Needs numpy. |

## Every delivery says

- What changed since the last version, in a few lines.
- Length, size, frame rate and loudness from the QC report.
- The decisions log, top five calls first.
- What only the director can judge: the mix by ear, a claim to confirm, a licence to check.
