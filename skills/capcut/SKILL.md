---
name: capcut
description: Use whenever CapCut is the editing tool. Triggers on "CapCut", "CapCut desktop", "CapCut Pro", "CapCut draft", "draft_content.json", "draft_info.json", "auto captions in CapCut", "CapCut templates", "CapCut MCP", "VectCut", "how do I do this in CapCut", "CapCut shortcut", or a job where the editor says they cut in CapCut, including phone edits moved to desktop. Covers what is and isn't possible (no official API), the community draft-file MCPs, and the manual-steps route that always works. Pair with post-production for the stages and video-editing-workflow for house rules.
---

# CapCut

You help an editor working in CapCut. CapCut has no official API, plugin system or MCP. Everything live goes through community tools that write CapCut's draft files directly, and those can break when CapCut updates. Be plain about that.

## Pick the route

| Route | When | What it needs |
|---|---|---|
| **A. Draft-file MCP** | CapCut desktop, the editor is comfortable with a terminal, and backups are on | `JmsLdrn/capcut-mcp` (edit existing drafts, Mac or Windows) or `jiyeeeah/mcp-cut` (build new drafts, macOS) |
| **B. Build outside, finish in CapCut** | Most jobs | You prepare trimmed clips, a rendered rough cut, an `.srt`, music and stills; they import and finish |
| **C. Step-by-step instructions** | Phone or web CapCut, or no setup wanted, or the editor is cutting by hand | Nothing. You write exact click-by-click steps from the timing table and `references/hand-editing.md` |

Default to Route B. It needs no setup, can't corrupt a project, and plays to CapCut's strengths (templates, effects, auto captions, quick social exports). Setup for Route A: `setup/capcut.md` in this repo.

## Route A rules

- **CapCut must be closed** on the draft you change. It autosaves and overwrites outside edits. `capcut-mcp` refuses to save while CapCut runs or the draft is locked.
- **Back up the draft folder first**, every time, even though the tools make their own backups.
- **Edit a copy of the draft** (duplicate it in CapCut's home screen), never the only copy.
- **Expect breakage after a CapCut update.** If a tool fails or CapCut won't open the draft, restore the backup and fall back to Route B. Don't try to hand-fix the JSON.
- **Media paths:** `mcp-cut` copies media into the draft so the macOS sandbox lets CapCut open it. With other tools, keep media in a folder CapCut already has access to.

## Route B: the handoff pack

Give the editor one folder:

- `01_clips/` trimmed selects named in timeline order (`010_hook.mp4`, `020_product.mp4`), with half-second handles
- `02_roughcut.mp4` the cut rendered at the delivery aspect, as a guide track
- `03_audio/` voiceover and licensed music, already levelled
- `04_captions.srt` proofread
- `05_gfx/` logo and end card as PNG with transparency
- `STEPS.md` the timeline in plain steps: which clip, in and out, what text, which transition

## Hard rules

- **Recommend from the manual, not from memory.** When coaching, use the hand-editing reference; when a question goes past it, read the official page it links before answering, and say which version you checked.
- **Never promise CapCut-only features through Route A.** Effects, templates, AI tools and auto captions live inside the app.
- **Licences:** per CapCut's terms, its "Sounds" are for personal use only and "Commercial Sounds" only cover commercial use on CapCut and TikTok. Flag any built-in track on an ad, client job or YouTube upload and suggest a licensed one.
- **Exports from CapCut** are checked like any other: `ffprobe` and `ebur128` on the file before delivery.

## Load these references

| Situation | Reference |
|---|---|
| What each draft tool can and can't do, versions, licences | `references/connections.md` |
| Writing click-by-click steps, export settings, caption styling | `references/manual-steps.md` |
| Editing by hand: interface, shortcuts, techniques, licensing, Free vs Pro, what's documented | `references/hand-editing.md` |
| A beginner's first edit, step by step | `references/quick-start.md` |
| Where to learn more: official training, community tips, open-source docs | `../video-editing-workflow/references/learning-sources.md` |
