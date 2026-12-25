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

```bash
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt,color_primaries,color_transfer -show_entries format=duration,bit_rate -of default=nw=1 final.mp4
ffmpeg -hide_banner -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -12
```

- [ ] Length, size, fps match the matrix
- [ ] Loudness and true peak on target
- [ ] Watched start to end at full size; stills checked at 200% across the film
- [ ] First and last frame are intended (no flash frame, no black head unless asked)
- [ ] Text, prices, names, phone numbers match the approved script
- [ ] Captions in sync at start, middle and end
- [ ] Licences logged for every music track and stock clip

## Delivery note

Three to six lines: what changed since the last version, measured specs, what was left out and why, and what only the editor or client can judge (the mix by ear, a claim to confirm, a licence to check).
