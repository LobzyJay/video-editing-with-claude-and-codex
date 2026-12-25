# Audio

Full mix rules and loudness targets: `../video-editing-workflow/references/sound-and-mix.md`. Voiceover recording: `../video-editing-workflow/references/voiceover-elevenlabs.md`.

## Track layout

Keep the same layout on every job so a mixer, or the next session, can find things:

| Track | Holds |
|---|---|
| A1 to A2 | Dialogue and sync sound |
| A3 | Voiceover |
| A4 to A5 | Music |
| A6 to A7 | Effects and Foley |
| A8 | Room tone and ambience |

## Order of work

1. **Clean dialogue.** Noise reduction lightly (DeepFilterNet, Resolve Voice Isolation, Premiere Enhance Speech, CapCut Reduce Noise). Too much sounds underwater.
2. **Level dialogue and VO** so they sit evenly. Fill gaps with room tone so the floor never drops to silence.
3. **Music** under the voice, about 7 dB below it through spoken passages.
4. **Effects** only where something visible happens.
5. **Loudness** to target on the final mix: -14 LUFS for web and social, -23 LUFS for EBU R128 TV unless the station says otherwise.

## Measuring

```bash
ffmpeg -hide_banner -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -12
```

Report integrated loudness (I), loudness range (LRA) and true peak in the delivery note. Ask the editor for one listen on headphones and one on a phone speaker.

## Stems

For TV and for anyone who may re-mix: export dialogue, music and effects stems, each the full length of the film, starting at the same frame.
