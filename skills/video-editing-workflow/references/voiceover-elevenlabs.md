# Voiceover with ElevenLabs

## Script to picture

- Lock the picture first, then write lines to fit timing windows. Each window has a maximum length, and at least 0.3 s of air before the next line.
- Plan on about 2.3 to 2.6 words per second for a measured, older voice, including pauses.
- Mark the sync word in each line: the word that must land on a specific picture moment.
- Mark the operative word in each line and give it the weight.
- If the film has a fixed length (for example 57 s), cut the script to fit in the same order and move details that don't fit (contacts, long names) from the voice to the screen.

## Voice

- Use the same voice as the brand's earlier films unless told otherwise. Get the voice_id from the voice list or the director, never from memory.
- To design a new voice, write one description (age, accent, tone, pace, microphone), generate three previews, and pick the most natural and intelligible one, not the most dramatic. Test it on the first line and on the must-say line before saving.
- Understated beats performed. No announcer lift on the brand name, no exaggerated accent in either direction. If it sounds performed, pull it back.

## Settings (eleven_v3)

| Setting | Use |
|---|---|
| Stability | Natural (about 0.5). Creative if flat. Never Robust, which ignores direction. |
| Tags | One per line at most: [softly], [warmly], [knowingly], [amused], [curious]. Avoid [dramatic], [excited], [shouts]. |
| Pauses | Ellipses and full stops. v3 has no SSML breaks. |
| Session | Record every line in one session with the same voice and settings, so the takes sound like one person in one room. |

If a take sounds performed, raise stability and regenerate rather than adding tags.

## What the director corrected [Ade]

- A brand close or must-say line can need the opposite of warm: deep, firm and authoritative, with a falling inflection at each full stop. Warm and gentle takes on that line sounded like a call centre.
- Use phrasing that is natural where the audience lives. "Perhaps" was swapped out because it isn't common in Nigerian usage.
- Check how product names are spoken (a "Duo" heard as "door" is a re-take).
- Record the chosen voice's id, model and settings in the project notes, so the next line matches.
- Deliver takes as 48 kHz, mono, 24-bit WAV.
- If a take runs long, shorten the copy and regenerate at a natural pace. Speeding a take up (`atempo` about 1.15 at most) is a fallback; say so and offer the shorter copy.

## Credits and calls

- Generations spend the director's credits. Never repeat a generation call to retry; it charges again.
- When the voice feeds a longer chain (voice, then transcription), create one flow first and pass its id to every call.
- The free queue can be busy. If parts are waiting, say so and carry on with other work.

## After the takes arrive

1. Name them `VO_01.wav` to `VO_NN.wav`, one file per line.
2. Measure each take's real duration with ffprobe and compare it with its window. Report any overrun in seconds.
3. Transcribe each take for word timestamps and check when each sync word lands. Flag any miss over 0.2 s and propose a start-time nudge or a re-read. Never trim words or speed a take up silently.
4. Trim breaths and silence at the head and tail, level all takes to one loudness, and apply one EQ to all so they match.
5. Place them from the timing table and mix (see `sound-and-mix.md`).
