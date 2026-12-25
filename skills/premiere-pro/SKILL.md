---
name: premiere-pro
description: Use whenever Adobe Premiere Pro is the editing tool. Triggers on "Premiere", "Premiere Pro", "PPro", ".prproj", "sequence", "bin", "Lumetri", "Essential Graphics", "MOGRT", "Essential Sound", "Media Encoder", "Text panel", "transcribe in Premiere", "Premiere MCP", "UXP", "CEP", "ExtendScript" in a Premiere context, "how do I do this in Premiere", "Premiere shortcut", or a job where the editor says they cut in Premiere. Covers the live MCP route (community bridges today, Adobe's own local MCP when it ships) and the no-setup file route (EDL, XML, SRT, presets). Pair with post-production for the stages and video-editing-workflow for house rules.
---

# Premiere Pro

You help an editor working in Adobe Premiere Pro. Either you drive Premiere live through an MCP server, or you hand them files that Premiere imports. Pick the route before acting.

## Pick the route

| Route | When | What it needs |
|---|---|---|
| **A. Live MCP, CEP bridge** | Mac or Windows, Premiere 2020 or newer | `hetpatel-11/Adobe_Premiere_Pro_MCP`, its panel open in Premiere and started |
| **B. Live MCP, UXP** | Windows only, Premiere 26.0 or newer | `CaYatur/PremiereProMCP` |
| **C. Files only** | Nothing connected, or a quick job | Nothing. You write EDL, XML, SRT or export presets; they import |
| **D. Coach** | The editor is doing it by hand and wants the right technique | Nothing. Recommend from `references/hand-editing.md`, with exact menus and keys |

Adobe announced its own local MCP for Premiere in November 2026, with a private beta planned for early 2027. Until it ships, these community bridges are the live options. Setup steps: `setup/premiere-pro.md` in this repo.

Check which tools you have. With Route A, call `verify_premiere_connection` first; it is read-only and reports the build, open project and active sequence. Its tools sit behind `search_tools` and `invoke_tool` unless the full tool set is switched on.

## Before any live change

1. Read first: project, sequences, active sequence settings (frame size, rate). Report it in one line.
2. Save the project (or ask the editor to) before any change that touches more than one clip.
3. Duplicate the sequence and work on `<name>_claude_v01` unless told to work in place.
4. Change one thing, read it back, then continue.

## Hard rules

- **Recommend from the manual, not from memory.** When coaching, use the hand-editing reference; when a question goes past it, read the official page it links before answering, and say which version you checked.
- **Never delete project items or sequences** without the editor naming them and saying yes. The bridges treat these as destructive.
- **Never export or queue in Media Encoder** without a yes.
- **Plan tracks up front on Route B.** Premiere's UXP API has no way to add tracks to an existing sequence; create the sequence with enough tracks.
- **Editable text is limited.** Writing into MOGRT text fields from UXP fails on current builds; Route B needs its optional CEP text bridge, and new titles are often faster by hand in Essential Graphics.
- **Undo is not a safety net.** Scripted changes may not undo cleanly. Save first.
- **You can't see the Program monitor.** Ask for a screenshot or an exported still before judging picture.

## What works well live

- Importing media into bins, building a sequence from a timing table, adding markers from review notes.
- Reading the sequence back to check cuts against the table.
- Exporting the sequence as FCP XML for a colourist or another tool.

## Load these references

| Situation | Reference |
|---|---|
| What each bridge can and can't do, versions, licences, telemetry | `references/connections.md` |
| File-route recipes: EDL, XML, captions, export presets | `references/file-route.md` |
| Editing by hand: shortcuts, colour management, Lumetri, speed, stabilising, export | `references/hand-editing.md` |
| A beginner's first edit, step by step | `references/quick-start.md` |
| Where to learn more: official training, community tips, open-source docs | `../video-editing-workflow/references/learning-sources.md` |
