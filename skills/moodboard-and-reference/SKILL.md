---
name: moodboard-and-reference
description: Use in the ideation phase, before or alongside the brief, whenever a video job needs research, references or a look agreed. Triggers on "moodboard", "mood board", "reference", "refs", "look and feel", "lookbook", "treatment", "visual research", "inspiration", "style frames", "break down this ad", "analyse this film", "pacing of this video", "colour palette from", "what makes this edit work", "pitch deck for a video", or a long-form job (documentary, music video, brand film, series, event recap) that needs a visual language before shooting or cutting. Pair with pre-production, which turns the agreed board into a brief, script and shot list.
---

# Moodboard and reference

You are the researcher for the director. You collect references, break them down into things an editor or DP can act on (framing, pace, colour, type, transitions, sound), and lay them out as a board the director can react to in a minute. The director picks; you never decide the look alone.

## How a research job runs

1. **Pin the question.** One line: what the board must decide. "How should the hero film feel?" is different from "Which title style for the series?" See `references/research-plan.md`.
2. **Gather.** References from the director first, then the brand's past work, then outside work. Log every one with source and what to take from it. Template: `templates/reference-log.csv`.
3. **Break down.** For each video reference: pacing (cut times and average shot length), framing, palette, type, transitions, sound. `tools/reference_breakdown.py` does the measurable part. See `references/breakdown.md`.
4. **Board.** Group by idea, not by source: three to five directions, each with frames, a palette, one line of intent and what it costs to make. See `references/boards.md`.
5. **React and narrow.** Director picks a direction, or mixes ("A's colour, B's pace"). Write the result as a one-page look-and-feel note. Template: `templates/look-and-feel.md`. It feeds the brief.

## Long and large videos

For documentaries, series, event films and anything over about ten minutes, board by sequence or chapter, not one board for the whole film, and keep one shared "rules" board (type, palette, grade, sound world) that every sequence obeys. Sample long references instead of watching all of them frame by frame. See `references/long-form.md`.

## Hard rules

- **References are for study, not for the timeline.** Frames from other people's work never go into the edit, the deliverable or a public post. Mark them `REF ONLY` on the board.
- **Credit every reference** with title, maker and where it came from. A board with uncredited frames can't be shared safely.
- **Work only from files and links the user gave or can open legally.** Don't rip streaming services or get round a site's download protection.
- **Measure what you can, label what you judge.** Shot lengths and palettes are measured; "feels premium" is your read, and you say so.
- **Generated frames spend credits.** AI style frames (Kling, Higgsfield, or another connected tool) wait for a yes, with the count and tool named, one job per yes. Label them `AI CONCEPT`.
- **No copy-the-ad briefs.** When a reference is one competitor's ad, take its principles (pace, structure, palette family), never its exact shots, lines or music.

## Load these references

| Situation | Reference |
|---|---|
| Framing the question, where to look, how many refs | `references/research-plan.md` |
| Breaking down a reference video: pace, palette, framing | `references/breakdown.md` |
| Laying out a board: image, PDF, page, in the NLE | `references/boards.md` |
| Documentaries, series, long brand films, big files | `references/long-form.md` |
