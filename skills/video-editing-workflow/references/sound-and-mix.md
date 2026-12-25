# Sound and mix

The director's standard: the sound engineering has to be perfect. You can't listen, so you measure everything and say plainly what only their ears can judge.

## Music

- Licensed tracks only (Envato Elements, AudioJungle, or what the director supplies). No synthesised music or sound effects; they sound cheap.
- When asked for music, give search terms the director can paste, plus filters: tempo range, no vocals, length, mood. Say what to listen for (soft start, a lift at the hero moment, an ending that resolves) and what to skip ("too strong" means no big drums, brass or trailer hits).
- New music lands in the folder they name. Take the newest audio file there and unzip it if needed. If several arrived, ask which.
- Keep music on its own track so a new pick swaps in within minutes.
- Cut music on phrase-aligned beats (16-beat multiples) and hide each splice under a picture cut. Let the track's own ending land on the last card, or fade it cleanly.
- Inserting picture means inserting music: extend a quiet breath with a crossfaded loop, and check the audio after the insert is unchanged, only shifted.

## Mix rules

- Start the music full and keep the bed steady. No planned dips, drops or filter sweeps under the voice; they read as the sound "going down" or "going thin". A small lift at the hero moment is enough.
- Duck the music under the voice, about 7 dB below it through busy passages. 3 to 4 dB is too little.
- Effects only where something visible happens (an impact, a door, a light sweep), and under the voice.
- No shimmer or sparkle layers unless asked.
- Look at the picture before designing Foley (sandals or heels), time steps from visible contacts, and keep at least 0.45 s between steps across cuts.
- Clean dialogue (DeepFilterNet), loudness-match it to the voiceover, duck music under it.

## Loudness targets

| Delivery | Integrated | True peak |
|---|---|---|
| Web and social | -14 LUFS | -1.5 dBTP or lower |
| TV broadcast | -23 LUFS (EBU R128) unless the station's spec says otherwise | -1 dBTP |

Measure with `ffmpeg -af ebur128=peak=true` on the final file, and report the numbers in the delivery note.

## Licences

Check the licence covers the use. Some free tracks allow online ads but not TV or radio. If a film goes to broadcast, name each track and its licence so the director can confirm.
