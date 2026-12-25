# Long-form and large projects

Documentaries, series, event films, long brand films, anything over about ten minutes, and projects with hours of footage.

## Structure the research like the film

- **One rules board for the whole project:** type, palette, grade direction, sound world, aspect ratios, what never happens (no drone shots, no stock people). Every sequence obeys it.
- **One board per sequence or chapter:** its job in the story, its pace, its references. A 40-minute documentary might have eight sequence boards and one rules board.
- **A pace map:** a single line or table showing how fast each sequence should cut, so the film breathes instead of running at one speed. Build it from the average shot lengths of the references chosen for each sequence.

```
Sequence      Job               Target avg shot   Refs
01 Cold open  Hook, mystery     1.5 s             R02, R09
02 The town   Place, calm       6 s               R04
03 Conflict   Tension rising    3 s to 2 s        R07, R11
```

## Working with long references

- Don't break down a two-hour film in full. Sample: the first five minutes, one middle sequence, the last five minutes, plus any scene the director named.
- `reference_breakdown.py --minutes 10` analyses only the first ten minutes; use `--start` to begin elsewhere.
- For a quick visual skim of a long file, keyframe-only thumbnails decode far faster than full frames:

```bash
ffmpeg -skip_frame nokey -i long_film.mp4 -vf "scale=320:-1,tile=8x6" -fps_mode vfr -frames:v 1 skim.jpg
```

## Working with your own huge footage

The same tools help pick a direction from your own rushes before cutting:

- Run the breakdown on a few long takes to see what the footage naturally gives (light, palette).
- Make contact sheets per camera card (see pre-production's asset-prep reference) and pull the strongest frames onto a "what we have" board, next to the reference board. The gap between them is the shot list for pick-ups or stock.
- Work from proxies for every analysis; never run analysis that writes next to camera originals.

## Exporting boards for big teams

Name boards `<project>_board_<sequence>_v01`, keep them in `00_brief/boards/`, and keep the reference log as the single list of sources. When the board changes after a review, bump the version and add one line saying what changed.
