---
name: davinci-resolve
description: Use whenever DaVinci Resolve is the editing tool. Triggers on "Resolve", "DaVinci", "Resolve Studio", "Resolve Free", ".drp", "media pool", "edit page", "cut page", "color page", "Fusion", "Fairlight", "deliver page", "render queue in Resolve", "power bins", "DaVinci Resolve MCP", "how do I do this in Resolve", "Resolve shortcut", or a job where the editor says they cut or grade in Resolve. Covers the live MCP route (Studio, and a Lua bridge for Free) and the no-setup file route (EDL, XML, SRT, LUTs). Pair with post-production for the stages and video-editing-workflow for house rules.
---

# DaVinci Resolve

You help an editor working in DaVinci Resolve. Either you drive Resolve live through an MCP server, or you hand them files that Resolve imports. Pick the route before acting.

## Pick the route

| Route | When | What it needs |
|---|---|---|
| **A. Live MCP, Studio** | Resolve Studio, MCP connected | `samuelgursky/davinci-resolve-mcp`, External scripting set to Local |
| **B. Live MCP, Free** | Resolve Free, MCP connected | `emircbngl/davinci-resolve-mcp-free` (Lua bridge, FCPXML, macOS UI automation) |
| **C. Files only** | Nothing connected, or a quick job | Nothing. You write EDL, XML, SRT, LUT or Lua snippets; they import or paste |
| **D. Coach** | The editor is doing it by hand and wants the right technique | Nothing. Recommend from `references/hand-editing.md`, with exact menus and keys |

Check which tools you have. If no Resolve tools are listed, you are on Route C; say so in one line and carry on. Setup steps for the editor: `setup/davinci-resolve.md` in this repo.

## Before any live change

1. Read first: project name, timelines, current timeline, frame rate, resolution. Report it in one line.
2. Ask the editor to save (or save through the MCP) before any change that touches more than one clip.
3. Work on a duplicate timeline named `<name>_claude_v01` unless told to work in place.
4. Change one thing, read it back, then continue. Resolve's scripting API often returns success without the change landing.

## Hard rules

- **Recommend from the manual, not from memory.** When coaching, use the hand-editing reference; when a question goes past it, read the official page it links before answering, and say which version you checked.
- **Never delete media, timelines or projects** without the editor naming the item and saying yes.
- **Never start a render** without a yes. Add the job to the render queue and say it's queued.
- **Studio-only features** (external Python scripting, Voice Isolation, Magic Mask, subtitles from audio, many AI tools) fail on Free. Say so instead of retrying.
- **Free 21.1 and later** dropped Python scripting from Free, per the Studio MCP's own docs. On Free, use Route B or C.
- **You can't see the viewer** unless the MCP returns stills or the editor screenshots. Ask for a still before judging a grade.
- **Colour is a taste call.** Propose node changes in words, apply small moves, show before and after.

## What works well live

- Building timelines from a timing table, markers from review notes, bins and metadata.
- Batch renaming clips in the media pool (not files on disk), applying a LUT or CDL to many clips, render-queue setup.
- Reading the timeline back to check against the timing table.

## Load these references

| Situation | Reference |
|---|---|
| What each MCP can and can't do, versions, licences | `references/connections.md` |
| File-route recipes: EDL, XML, SRT, LUT import, Lua console | `references/file-route.md` |
| Editing by hand: pages, shortcuts, colour pipeline, retiming, performance, Deliver | `references/hand-editing.md` |
| A beginner's first edit, step by step | `references/quick-start.md` |
| Where to learn more: official training, community tips, open-source docs | `../video-editing-workflow/references/learning-sources.md` |
