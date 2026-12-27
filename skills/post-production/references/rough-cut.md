# Assembly and rough cut

## Assembly

- Lay selects in script or paper-edit order, one take per beat, with handles (about half a second each side).
- No transitions, no grade, no music polish. The question is only "is the story here?"
- Mark gaps with a slug (black with text: `MISSING: shot 05A`) so nothing is silently skipped.
- For interviews: cut the radio edit first, audio only, then lay picture over it.
- Place the reveal and the end card first, then fit the opening around those two anchors. A film built front to back runs out of time at the end, where it matters most [Crew].
- Log the first clean frame, the strongest moment and the last clean frame of every usable take on the first screening, and keep alternates in their own bin [Crew].

## Rough cut

Order of work, and stop at each step if the director wants to review:

1. **Structure.** Does the order work? Move whole beats before trimming anything.
2. **Length.** Get within 10% of target by cutting beats, not by speeding up.
3. **Pace.** Trim heads and tails. Most cuts land late; try each cut 4 to 6 frames earlier.
4. **Coverage.** Cover jump cuts and bad takes with B-roll or a cutaway.
5. **Scratch sound.** Temp music and scratch VO so timing reads. Label temp tracks `TEMP_` so they never ship.

## Two versions of the key cut [Crew]

Build the central cut twice and keep everything else identical. In A, cut on the action (the hand closing). In B, wait for the result (the light filling the frame). Watch both straight through without scrubbing, keep the one where the link between the two shots is clearest, and note the frame that decided it. Give any frames saved by trimming repeated information to the reveal or the final line.

## Talking-head speed-ups

Remove silences and filler with care. A machine pass is a starting point, never the cut.

```bash
pip install auto-editor
auto-editor interview.mp4 --margin 0.2sec --export premiere   # or --export resolve, --export final-cut-pro
```

Check `auto-editor --help` on the installed version for the export names. Review every cut it makes: it removes breaths that carry meaning and keeps "um"s with sound under them.

## Picture lock checklist

- [ ] Director has signed off the cut in writing (a message is enough)
- [ ] Length matches the brief, measured
- [ ] No TEMP_ media left on the timeline that isn't approved
- [ ] No shot used twice unless intended
- [ ] All `[CONFIRM]` text confirmed
- [ ] Timing table exported (see `edit-decisions.md`)
