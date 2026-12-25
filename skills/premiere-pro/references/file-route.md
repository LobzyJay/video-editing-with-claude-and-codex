# Premiere Pro file route (no setup)

## Import a cut from the timing table

1. Make the EDL: `python3 ../post-production/tools/timing_to_edl.py timing.csv --fps 25 -o cut.edl`
2. In Premiere: File > Import, pick `cut.edl`. Choose the sequence preset that matches the film (frame size and rate).
3. Clips arrive offline. Select them in the bin, right-click > Link Media, and point at the footage folder.

FCP 7 XML (`.xml`) imports the same way and carries multiple tracks, basic effects and audio levels. It is the best round trip between Premiere and Resolve.

## Send to a colourist or Resolve

File > Export > Final Cut Pro XML. Send the XML, the original media and a reference export with burned-in timecode.

## Captions

- Import: File > Import, pick the `.srt`; drag it to the timeline as a caption track.
- Make from audio: Text panel > Transcript > Transcribe, then Create captions. Proofread names and numbers.
- Style once in Essential Graphics and save it as a Track Style so every caption matches.
- Burn in: in Export, Captions > Burn Captions Into Video. Export a sidecar `.srt` too.

## Export presets

In Export mode, start from Match Source - High Bitrate, set the format and frame size from the deliverables matrix, and save a preset named for the job. For several files at once, send them to the Media Encoder queue. Ask before starting the queue.

## Loudness

The Essential Sound panel's loudness Auto-Match gets close. Always confirm on the exported file with `ffmpeg -af ebur128=peak=true`.
