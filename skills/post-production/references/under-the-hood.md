# Under the hood

How the image and sound are actually stored and processed, so a recommendation fixes the cause and not the symptom. This is standard engineering that applies to every NLE; app-specific behaviour is in each app skill's hand-editing reference. Standards named here are the source; this file explains them in plain terms.

## Codecs: why some files scrub and some don't

| Kind | Examples | How it stores frames | Editing feel |
|---|---|---|---|
| Long-GOP (inter-frame) | H.264, H.265/HEVC, most phone and mirrorless files | A few full frames, and the rest stored as changes from their neighbours | Small files, slow scrubbing, the computer has to rebuild frames to show one |
| Intraframe | ProRes, DNxHR/DNxHD, CineForm | Every frame complete | Large files, smooth scrubbing and trimming |
| Raw | BRAW, ProRes RAW, R3D, ARRIRAW | Sensor data before debayering and colour | Largest grading latitude, needs a capable machine |

Practical rule: edit long-GOP footage through proxies or an intraframe intermediate when playback stutters, and keep the originals for the final export.

**Chroma subsampling:** 4:2:0 (most delivery and phone files) stores colour at a quarter of the resolution of brightness; 4:2:2 stores half; 4:4:4 stores full. Green-screen keys and heavy grades hold up much better from 4:2:2 or 4:4:4.

**Bit depth:** 8-bit gives 256 levels per channel and bands in skies and gradients when graded hard; 10-bit gives 1,024. Log footage should be 10-bit or more.

## Colour: what the numbers mean

- **Colour space** = primaries (which red, green and blue), transfer function (how brightness is encoded) and white point. Rec.709 (ITU-R BT.709) is the HD standard for primaries and is what almost all web and TV SDR delivery uses.
- **Display gamma:** reference monitors for Rec.709 use gamma 2.4 (ITU-R BT.1886) in a dark room. Computer screens and phones are closer to sRGB or gamma 2.2. So the same file can look slightly different on a grading monitor and a laptop. That is expected; grade on one known display and check on a phone.
- **Colour tags:** files carry primaries, transfer and matrix tags. Missing or wrong tags make players guess, which is the usual cause of "it looks washed out in QuickTime" or "it shifted on upload". Tag exports BT.709 / BT.709 / BT.709 for SDR.
- **Full versus limited (video) range:** video normally stores black at 16 and white at 235 (8-bit). Full range uses 0 to 255. A file interpreted with the wrong range looks either washed out (limited shown as full) or crushed (full shown as limited).
- **Scene-referred versus display-referred:** log footage and wide working spaces describe the scene's light; Rec.709 describes what a display should show. Grading in a scene-referred working space and converting to display at the end (colour management) gives cleaner highlights and easier matching than grading on top of a baked-in LUT.
- **Tone mapping and gamut mapping** squeeze HDR brightness and wide-gamut colour into SDR so highlights roll off and saturated colours don't break up.

## Frame rates and timecode

| Rate | Where | Note |
|---|---|---|
| 23.976 | US film-style, streaming | Shown as 23.98; non-drop timecode drifts from real time by about 3.6 s per hour |
| 24 | Cinema | |
| 25 / 50 | UK, Europe, Africa, much of Asia broadcast (PAL regions) | |
| 29.97 / 59.94 | US broadcast (NTSC regions) | Drop-frame timecode (semicolons, 01:00:00;00) skips frame numbers so the clock matches real time |
| 30 / 60 | Phones, web | |

Mixing rates in one timeline causes judder (frames repeated or dropped). Convert odd clips deliberately, or choose the timeline rate that matches most of the footage and the delivery.

## Scaling and interpolation

- Downscaling (4K to 1080p) improves apparent sharpness and lowers noise. Upscaling invents detail; AI upscalers (SuperScale and similar) can look better than bicubic but can add texture that wasn't there.
- Scaling filters: bilinear is soft, bicubic is the common default, Lanczos is sharper and can ring on hard edges.
- Frame interpolation (optical flow) estimates motion vectors between frames and builds new ones. It fails where objects cross, at frame edges, and on fine repeating detail; that's where warping and "jelly" appear.

## Compression settings

- **CRF / constant quality** (FFmpeg x264/x265): picks a quality and lets the bitrate vary. Best for masters made with FFmpeg.
- **VBR** (variable bitrate) varies with picture complexity; **two-pass VBR** analyses first and spends bits better. **CBR** (constant) wastes bits on easy scenes and is mainly for streaming.
- Platforms re-encode everything you upload. Upload at a generous bitrate so their encoder starts from a clean picture.
- Hardware encoders (NVENC, Apple VideoToolbox, Intel Quick Sync) are much faster; software encoders (x264, x265) are usually a little better at the same bitrate.

## Loudness

- LUFS (loudness units relative to full scale) measures perceived loudness with a filter that weights frequencies like the ear, and a gate that ignores near-silence (ITU-R BS.1770). EBU R128 sets -23 LUFS for European broadcast; most web platforms normalise around -14 LUFS.
- **Integrated** = the whole programme. **Short-term** = 3 seconds. **Momentary** = 400 ms. **LRA** = how much loudness varies. **True peak** checks between samples with oversampling, because peaks between samples can clip after encoding.
- A mix that is too loud gets turned down by the platform and loses punch; one that is too quiet gets turned up and its noise floor comes with it.

## Sources

- ITU-R BT.709 (HDTV parameters), BT.1886 (reference display gamma), BS.1770 (loudness measurement), EBU R128 (broadcast loudness): published by the ITU and the EBU.
- FFmpeg documentation for encoder options: https://ffmpeg.org/documentation.html
