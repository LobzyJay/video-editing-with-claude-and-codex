# Connect CapCut

The honest version: CapCut has no official way for outside apps to control it. The community tools below edit CapCut's project files directly while CapCut is closed. They work, but a CapCut update can break them.

**Most editors should skip the connection.** Ask Claude for a "CapCut handoff pack" instead: trimmed clips in order, a guide cut, levelled audio, proofread captions and plain steps. You import and finish in CapCut, where its templates, effects and auto captions are anyway.

## If you still want the connection (Claude Code)

Uses [JmsLdrn/capcut-mcp](https://github.com/JmsLdrn/capcut-mcp), free and open source (MIT). Edits drafts you already have, on Mac or Windows.

**You need:** Node.js (nodejs.org), Git, FFmpeg (see `00-start-here.md`), Claude Code.

1. In the terminal:
   ```bash
   cd ~/Documents
   git clone https://github.com/JmsLdrn/capcut-mcp
   cd capcut-mcp
   npm install
   ```
2. In CapCut, make a small draft that has one video clip and one text layer. Name it `template`. The tool copies layers from it.
3. Connect it (replace `YOURNAME`):
   ```bash
   claude mcp add capcut --scope user -e CAPCUT_TEMPLATE_DRAFT=template -- node "/Users/YOURNAME/Documents/capcut-mcp/src/server.js"
   ```
4. **Close CapCut.** Duplicate the draft you want to work on first.
5. Ask: "Use the capcut skill. List my CapCut drafts."

**Before every change:** CapCut closed, a copy of the draft made. If CapCut won't open a draft afterwards, restore the `.mcpbak` backup the tool made, or delete the copy and go back to your original.

## Mac only: building new drafts

[jiyeeeah/mcp-cut](https://github.com/jiyeeeah/mcp-cut) (MIT) builds brand-new CapCut drafts with clips, audio and styled captions from an SRT, then opens them in CapCut. It was tested on CapCut for Mac 8.5 and is updated less often. Its page has the install steps (it uses `uv`).

## What isn't possible

- Controlling the CapCut phone or web app.
- Changing a project while CapCut has it open.
- Importing an EDL or XML cut list into CapCut.
