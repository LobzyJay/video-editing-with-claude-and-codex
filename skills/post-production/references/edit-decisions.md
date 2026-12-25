# Edit decisions and handoff files

The timing table is the source of truth. Everything else (EDL, XML, captions, mix) is generated from it or checked against it.

## Timing table

CSV columns, one row per event on the timeline:

```
event,reel,source_file,src_in,src_out,rec_in,track,note
1,A001C003,A001C003.mov,01:00:10:05,01:00:13:00,00:00:00:00,V1,Hook: pour
2,A001C007,A001C007.mov,01:02:00:12,01:02:02:12,00:00:02:20,V1,Logo reveal
```

- Timecodes are `HH:MM:SS:FF` at the project frame rate.
- `rec_in` can be left empty; the tool places events back to back.
- Template: `templates/timing-table.csv` in this skill's folder.
- Checked: the tool's output reads back correctly in OpenTimelineIO's EDL reader (events, source in points, lengths, total).

## Generating an EDL

`tools/timing_to_edl.py` (in this skill's folder) turns the table into a CMX3600 EDL that DaVinci Resolve and Premiere Pro both import.

```bash
python3 <this-skill-folder>/tools/timing_to_edl.py timing.csv --fps 25 --title "MyAd v03" -o myad_v03.edl
```

Import:
- **Resolve:** File > Import > Timeline, pick the `.edl`, point it at the media folder.
- **Premiere Pro:** File > Import, pick the `.edl`, then relink to the source files.

EDL limits: one video track per file, cuts and dissolves only, no effects, no speed changes beyond simple ones, reel names up to 8 characters for strict readers. Use it for cut lists, conforms and rough assemblies. For multi-track timelines with effects, export XML or OTIO from the NLE that built them.

## Interchange formats at a glance

| Format | Resolve | Premiere Pro | CapCut | Carries |
|---|---|---|---|---|
| CMX3600 EDL | Import and export | Import and export | No | One track of cuts and dissolves |
| FCP 7 XML (`.xml`) | Import and export | Import and export | No | Tracks, basic effects, audio levels |
| FCPXML (`.fcpxml`) | Import and export | Not natively | No | Final Cut Pro timelines |
| AAF | Import and export | Import and export | No | Avid and pro audio round trips |
| OpenTimelineIO (`.otio`) | Import and export | Check your version | No | Tracks and clips, open format |
| SRT | Import | Import | Import | Captions |

CapCut desktop has no timeline import that I could confirm; use the `capcut` skill's draft route or rebuild by hand from the table.

## Conform for colour or audio

- **To a colourist:** XML or AAF plus the original media (not proxies), and a reference export of the locked cut with burned-in timecode.
- **To a sound mixer:** AAF with embedded or linked audio and handles (at least 2 seconds), plus the same reference video.

Burned-in timecode reference:

```bash
ffmpeg -i locked.mp4 -vf "drawtext=timecode='00\:00\:00\:00':rate=25:fontsize=36:fontcolor=white:box=1:boxcolor=black@0.6:x=(w-tw)/2:y=h-80" -c:a copy locked_tc.mp4
```
