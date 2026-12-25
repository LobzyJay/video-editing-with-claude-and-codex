# Delivery and handoff

## Masters

| Use | Export |
|---|---|
| Web and social master | H.264 or HEVC, yuv420p, BT.709, AAC 48 kHz, `-movflags +faststart`, high bitrate (about 40 Mbps at 1080p) |
| TV | ProRes 422 HQ at the station's format (often 1080p25), rebuilt from camera originals, mixed to -23 LUFS. Keep a 4K ProRes archive if the sources allow. |
| Vertical social | 1080x1920. One file works for TikTok and Instagram. |

- Phone platforms play at 1080p or lower, so a 4K master doesn't look sharper there. Build 4K only for TV, LED screens or archive, and say so before starting the long render.
- For TV, every shot comes from its original. No chat, WhatsApp or low-bitrate copies.

## Smaller files that keep quality

- HEVC (libx265) at a high quality setting usually halves the size with no visible loss. Check it frame by frame against the master with SSIM (aim for 0.98 or higher) before sending.
- If H.264 can't get smaller without visible loss, say so and don't send the worse file.
- Keep the full master for archive and editing.

## Before posting

- A QR code on a phone video can't be scanned on the same phone, but it can be screenshot. Hold it fully on screen about 4 seconds.
- Files from some AI tools carry a content credentials tag, which platforms may use to add an AI label. Mention it.
- Name anything on screen that still needs approval, once. Don't ask again about what the approved master already shows.

## Splitting work across sessions

When one film is split (for example one session owns the intro, another owns the main film and the final assembly):

- Write a handoff file (`INTRO_HANDOFF.md` or similar) with the deliverable's path, length, format and loudness, the shot list, the style rules, the known gaps and the checks the other session must run (repeated shots, the join in picture and music, matching colour and loudness).
- The other session doesn't edit what it doesn't own. It reports problems back in one line the director can paste:
  `FIX: [timestamp] | [what's wrong] | [the fix wanted]`
- When the owner renders a new version, it goes in the same folder with the next number, and the handoff says which version is current.

## Lessons log

Keep a running log in the project (`<Project>_Lessons_Learned.md`). Each mistake gets: what happened, the root cause, the rule. Read it at the start of the next job, and add to this skill when a rule applies beyond one brand.
