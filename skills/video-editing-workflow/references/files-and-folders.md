# Files and folders

## Attach the folder, don't upload the videos

Chat uploads and old chat attachments are the wrong source for video:

- Files over about 30 MB can't be uploaded in a message, and files over about 32 MB can't be pulled back out of an earlier chat.
- Chat previews and messaging apps recompress video. A copy from a chat or WhatsApp is never the sharpest version.
- Re-encoding a low-bitrate copy can't restore detail. Only the camera original or the original export can.

So the footage stays on the director's computer and the session reads it in place:

1. Ask once for the folder to be attached to the session (Remote Control on the Mac: the director adds the folder, or approves the device card in the desktop app). Make one request, early, while they are there. If they are on a phone, do everything that doesn't need the Mac first.
2. Look in the folder they name. If they name none, check the folder added most recently, then Downloads. "It's in the folder I added now" means the newest attached folder, not Downloads.
3. Ask for read access when you only need to read. Write outputs only where they asked, normally the same working folder.
4. When a file is missing, name it exactly (file name and what it is) and say what it costs to go without it ("her section stays soft on TV").

- In the Claude desktop app, the director adds a folder from the + menu with "Add folder". That beats sending stills or clips.
- For stills, export frames at full size. Never screenshot a playing preview; it is small and compressed.
- When the director re-exports sources to save space, shrink the bitrate, not the resolution: keep native resolution and frame rate, HEVC 10-bit at 60 to 80 Mbps (or CRF 16 to 18), original audio, and no grading, LUTs, sharpening or stabilising [Ade].
- Until the final sources arrive, mark each shot "final quality" or "waiting on source" so a soft frame never slips into the master [Ade].

## Folder conventions

| What | Where |
|---|---|
| Camera originals, 4K stock, renders | The director's source folder. Read only. Never edit or overwrite. |
| Working copies, proxies, scripts, build files | The session's workspace or the project's shared folder, in a subfolder per film |
| Fonts | A `fonts/` folder beside the film, copied from the source project |
| Deliverables for review | The director's working folder (for example `To review/<film>/`) or the project's shared folder |
| Contact sheets and temporary stills | Prefix with `_claude_` so they are easy to find and delete. Tell the director they can delete them. |

## Naming

- `<Film>_<Format>_v<N>.mp4`, for example `Film_9x16_v3.mp4` or `Film_Intro_v8.mp4`. Bump the number for every delivery and keep the earlier versions so they can be compared.
- Cut-outs say what they are: `Film_v3_clean_0m34-0m42.mp4` (no text, no audio, that time range).
- Smaller copies say how: `Film_v3_HEVC_104MB.mp4`.
- Never reuse a file name for different content. Never overwrite a file a running job reads.

## Before any build

- `ffprobe` every input: duration, resolution, frame rate, codec, bitrate, audio sample rate. Note the true resolution of each clip; an HD shot inside a 4K film will look soft and must be named in the delivery note.
- Make a contact sheet (one frame every few seconds per clip) and look at it before choosing anything.
- Find the newest and sharpest version by bitrate and resolution, not by file name.
