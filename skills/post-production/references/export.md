# Export and QC

Export settings and smaller-file rules: `../video-editing-workflow/references/delivery-and-handoff.md`. This is the checklist.

## Deliverables matrix

Write one before the first export, from the brief:

| File | Aspect | Size | fps | Audio | Captions | Name |
|---|---|---|---|---|---|---|
| Master | 16:9 | 1920x1080 | 25 | -14 LUFS stereo | none | `<project>_master_v03.mp4` |
| Social vertical | 9:16 | 1080x1920 | 25 | -14 LUFS | burned in | `<project>_9x16_v03.mp4` |
| Cutdown 15 s | 9:16 | 1080x1920 | 25 | -14 LUFS | burned in | `<project>_15s_9x16_v03.mp4` |

## Export defaults

| Use | Codec |
|---|---|
| Web and social | H.264 High, yuv420p, BT.709 tags, AAC 48 kHz 320 kbps, `+faststart` |
| Archive and handoff | ProRes 422 HQ, PCM audio |
| TV | Station spec, usually ProRes 422 HQ or XDCAM HD |

In the NLEs: Resolve's Deliver page (use the H.264 Master preset as a start), Premiere's Export mode (Match Source High Bitrate as a start), CapCut's Export (set resolution, frame rate and bitrate yourself, choose "Higher" quality).

## QC, every time

Run the measured QC tool first; it covers the checks below that numbers can answer and saves the frames to look at:

```bash
python3 <kit>/skills/solo-edit/tools/qc_check.py final.mp4 --out qc/v03 --expect-duration 30 --fps 25 --size 1080x1920 --lufs -14
```

The manual commands, if the tool isn't to hand:

```bash
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt,color_primaries,color_transfer -show_entries format=duration,bit_rate -of default=nw=1 final.mp4
ffmpeg -hide_banner -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -12
```

- [ ] Length, size, fps match the matrix
- [ ] Loudness and true peak on target
- [ ] Watched start to end at full size; stills checked at 200% across the film
- [ ] First and last frame are intended (no flash frame, no black head unless asked)
- [ ] Stepped through every cut frame by frame: no flash frames, no duplicated poses, no broken motion [Crew]
- [ ] Exported duration matches the timing table to the frame, measured on the file, not the export dialog [Crew]
- [ ] Watched once muted and once with sound; the muted pass still tells the story [Crew]
- [ ] Review copy with burned timecode, and a clean copy with no overlays, both from the same render [Crew]
- [ ] Text, prices, names, phone numbers match the approved script
- [ ] Captions in sync at start, middle and end
- [ ] Licences logged for every music track and stock clip

## Delivery note

Three to six lines: what changed since the last version, measured specs, what was left out and why, whether the exported file was watched all the way through, and what only the editor or client can judge (the mix by ear, a claim to confirm, a licence to check).
