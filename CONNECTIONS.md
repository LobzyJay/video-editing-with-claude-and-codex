# How each editing app connects

Checked on 25 December 2026 by reading each project's own GitHub repository (README, licence, latest commit). These are community projects, not made by Blackmagic, Adobe or ByteDance. Re-check before relying on them; this space moves every month.

## At a glance

| App | Best live option | Licence | Last updated | Works on | What it can do | What it can't |
|---|---|---|---|---|---|---|
| DaVinci Resolve Studio | [samuelgursky/davinci-resolve-mcp](https://github.com/samuelgursky/davinci-resolve-mcp) | MIT | 25 Dec 2026 | Mac, Windows, Linux | Projects, bins, timelines, markers, colour nodes, LUTs, CDL, Fusion, Fairlight, render queue; one-line installer for Claude and Codex | See the viewer for you; reliable undo |
| DaVinci Resolve Free | [emircbngl/davinci-resolve-mcp-free](https://github.com/emircbngl/davinci-resolve-mcp-free) | MIT | 22 Dec 2026 | Mac (full), Windows and Linux (no UI automation) | Import media, build and change timelines, markers, clip colours, LUTs, queue renders, through a Lua bridge inside Resolve | Studio-only features; Python scripting (Studio-only since 21.1) |
| Premiere Pro (Mac or Windows) | [hetpatel-11/Adobe_Premiere_Pro_MCP](https://github.com/hetpatel-11/Adobe_Premiere_Pro_MCP) | MIT | 15 Dec 2026 | Premiere 2020+ | 284 tools: bins, import, sequences, trims, markers, transitions, audio levels, FCP XML in and out, export | Import AE comps (switched off); work with the panel closed. Telemetry on by default |
| Premiere Pro (Windows, 26+) | [CaYatur/PremiereProMCP](https://github.com/CaYatur/PremiereProMCP) | MIT | 13 Dec 2026 | Windows only | Timeline edits, markers, audio, export on Adobe's newer UXP system | Add tracks to an existing sequence; edit MOGRT text without its extra CEP bridge |
| CapCut desktop | [JmsLdrn/capcut-mcp](https://github.com/JmsLdrn/capcut-mcp) | MIT | 7 Aug 2026 | Mac, Windows | Read drafts; add, move, trim, split clips; text, audio, images; backups | Work while CapCut is open; survive every CapCut update; touch phone or web CapCut |
| CapCut for Mac | [jiyeeeah/mcp-cut](https://github.com/jiyeeeah/mcp-cut) | MIT | 8 May 2026 | macOS | Build new drafts with clips, audio, styled captions from SRT | Edit drafts it didn't make; tested on CapCut 8.5 only |

## Official options

- **Blackmagic:** Resolve's own scripting API (Python and Lua) is official and documented in Resolve's Help menu. External Python access is Studio-only. The MCP servers above sit on top of it.
- **Adobe:** announced local MCP for Premiere, After Effects, Photoshop and Illustrator at MAX in November 2026; private beta planned for early 2027. Not available yet.
- **ByteDance (CapCut):** no public API, plugin system or MCP that I could find.

## The route that always works

No connection at all. Claude writes files your editor imports:

| File | Resolve | Premiere Pro | CapCut |
|---|---|---|---|
| EDL cut list (from the kit's `timing_to_edl.py`) | Yes | Yes | No |
| FCP 7 XML | Yes | Yes | No |
| SRT captions | Yes | Yes | Yes |
| LUT (`.cube`) | Yes | Yes (Lumetri) | Yes (some versions) |
| Rendered clips, stems, stills | Yes | Yes | Yes |

## Not verified

- I couldn't run any of these servers against a live Resolve, Premiere or CapCut from here. The "can do" lists come from each project's own documentation.
- Star counts and download numbers weren't available, so "best option" is judged on activity, licence, documentation and fit.
- CapCut's support for LUT import varies by version; check yours.
- Copies of the same Premiere project appear under several GitHub names (lobodosaas, Utopai-Research, juniornkanabassi, richardkerr-ui). I didn't establish which is the original, so none is listed.
