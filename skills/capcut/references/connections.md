# CapCut connections

Checked 25 December 2026 by reading each project's own repository.

## The short answer

CapCut (ByteDance) offers no public API, scripting or MCP for its desktop, web or phone apps. Community tools read and write the desktop app's draft files, a JSON format that is undocumented and changes between versions. Treat every one as experimental.

## JmsLdrn/capcut-mcp (edit existing drafts)

- **Licence:** MIT. **Last commit:** 7 Aug 2026. A fork, `alexkhomyakov/capcut-mcp`, has later changes (13 Sep 2026); the original is JmsLdrn's.
- **Needs:** Node, ffmpeg and ffprobe, CapCut desktop. Windows layout assumed; the macOS drafts folder is auto-detected.
- **Install:** clone, `npm install`, then `claude mcp add capcut --scope user -- node "/full/path/to/capcut-mcp/src/server.js"`.
- **Settings:** `CAPCUT_DRAFTS_DIR` if drafts live somewhere unusual. `CAPCUT_TEMPLATE_DRAFT` must name one of your own drafts that has a video and a text layer, or adding text won't work (the default is the author's own draft).
- **Covers:** read drafts, add, move, trim and split clips, text, audio, images, transforms, validate, save with a backup and an atomic write.
- **Method:** clones real segments from an existing draft as templates, which is why it needs a template draft.

## jiyeeeah/mcp-cut (build new drafts, macOS)

- **Licence:** MIT. **Last commit:** 8 May 2026. Quieter.
- **Needs:** macOS with CapCut in `/Applications`, Python 3.10+ via `uv`. Tested against CapCut macOS 8.5.
- **Run:** `uv sync`, then `uv run mcp-cut`. It serves on `http://127.0.0.1:5656/mcp/` (HTTP transport).
- **Covers:** create drafts, add video, images, audio, captions from SRT with styles, open in CapCut, list and inspect drafts. Copies media into the draft folder to avoid macOS sandbox problems.
- **Careful:** it has a `delete_draft` tool. Only use it on drafts it made, with a yes.

## sun-guannan/VectCutAPI

- **Licence:** Apache-2.0. **Last commit:** 18 Dec 2026. Active.
- A Python server (HTTP API and MCP) that generates CapCut and JianYing drafts, plus a separate paid cloud service (VectCut) for previews and rendering. The cloud parts are not all open source. Drafts it saves must be copied into CapCut's drafts folder by hand.
- Mostly built around JianYing (CapCut's China version). Use it if the others don't fit; check the docs for the CapCut international layout.

## Encryption note

Newer JianYing versions (6.0 and later) encrypt drafts; one CLI project reports CapCut 11.x on macOS encrypting tool-written drafts after the app saves them, so they can't be read back. If a draft tool says it can't read a draft, this is the likely reason. New drafts can usually still be written and opened.

## Draft folders

- macOS: `~/Movies/CapCut/User Data/Projects/com.lveditor.draft/`
- Windows: `%LOCALAPPDATA%\CapCut\User Data\Projects\com.lveditor.draft\`

## Not possible today

- Driving the CapCut phone or web app.
- Live control while CapCut is open.
- Importing EDL or XML timelines into CapCut (no such import found).
- Using CapCut's AI features, templates or stock library from outside the app.
