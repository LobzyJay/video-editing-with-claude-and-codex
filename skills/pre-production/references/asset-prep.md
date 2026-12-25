# Asset prep

The goal: the first edit session opens a project where every file is findable, playable and logged.

## Folder structure

```
<Project>/
  00_brief/          brief, script, shot list, storyboard, PREP_NOTES.md
  01_footage/
    A_cam/           camera originals, read-only, as copied off the card
    B_cam/
    drone/
  02_proxies/        edit-friendly copies, same file names
  03_audio/
    vo/
    music/           with the licence file next to each track
    sfx/
  04_gfx/            logos, fonts, lower thirds, end cards
  05_stock/          stock and AI clips, licence or credit note per file
  06_project/        the NLE project files and auto-saves
  07_exports/        numbered versions: <project>_v01.mp4, v02 ...
  08_delivery/       what actually went to the client
```

Copy cards with verification (the NLE's clone tool, or a checksum copy). Never edit inside `01_footage`.

## Naming

`<project>_<date>_<cam>_<clip>` for anything you create. Camera originals keep their camera names; put the meaning in the log, not in a rename. Renaming originals breaks relinking.

## Probe everything

```bash
for f in 01_footage/*/*; do
  ffprobe -v error -select_streams v:0 \
    -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt,color_transfer \
    -show_entries format=duration -of csv=p=0 "$f" | sed "s|^|$f,|"
done > 00_brief/media_log.csv
```

Flag in the log: mixed frame rates (25 and 30 in one project), variable frame rate phone clips, HDR or log footage (`color_transfer` of `arib-std-b67`, `smpte2084`, or a camera log profile) and anything below the delivery resolution.

## Variable frame rate phone footage

Phone clips are often variable frame rate, which drifts out of sync in an NLE. Convert to constant frame rate before editing:

```bash
ffmpeg -i phone.mp4 -vf fps=30 -c:v libx264 -crf 16 -preset slow -c:a aac -b:a 320k phone_cfr.mp4
```

## Proxies

Make proxies when the source is 4K or larger, long-GOP H.265, or RAW, and the machine stutters. Same file name as the original, so the NLE relinks.

```bash
# ProRes Proxy, half resolution, keeps every audio channel
ffmpeg -i in.mov -vf scale=iw/2:-2 -c:v prores_ks -profile:v 0 -c:a pcm_s16le -map 0 02_proxies/in.mov
```

Resolve and Premiere can also make proxies themselves (Resolve: right-click clips > Generate Proxy Media; Premiere: right-click > Proxy > Create Proxies). Prefer the NLE's own when it is available, because it handles relinking.

## Contact sheet

One image per clip lets the director pick selects in a minute.

```bash
ffmpeg -i clip.mov -vf "fps=1/2,scale=320:-1,tile=6x4" -frames:v 1 clip_sheet.jpg
```

## Licences

Every music track, stock clip, font and AI asset gets a line in `00_brief/licences.csv`: file, source, licence type, project it was licensed for, date. If a licence doesn't cover the use (broadcast, paid ads, a client other than the licence holder), flag it in the prep notes.

## Scene detection for long files

For long single takes or found footage, split into shots automatically before logging:

```bash
pip install scenedetect[opencv]
scenedetect -i long.mp4 detect-adaptive list-scenes save-images
```
