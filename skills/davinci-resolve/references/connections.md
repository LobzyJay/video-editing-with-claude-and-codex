# Resolve connections

Checked 25 December 2026 by reading each project's own repository.

## samuelgursky/davinci-resolve-mcp (Studio)

- **Licence:** MIT. **Last commit:** 25 Dec 2026. Very active.
- **Needs:** DaVinci Resolve Studio, Python 3.10+, Node for the npx installer. In Resolve: Preferences > General > External scripting using > **Local**.
- **Install:** `npx davinci-resolve-mcp setup`. The installer makes its own Python environment, finds Resolve and can write the config for Claude Desktop, Claude Code and Codex CLI. There is also a Claude Code plugin and a Codex plugin from the same repo.
- **Modes:** compound (37 tools, the default, light on context) and full (390 tools, one per API method). Use compound unless a job needs a method it doesn't group.
- **Covers:** projects, media pool and bins, timelines and markers, render settings and queue, colour (nodes, CDL, LUTs, stills), Fusion, Fairlight, Resolve 21 additions behind capability checks.
- **Extras:** a local control panel in the browser for inspecting state and running media analysis; an optional "advanced" Node server that works on project files offline.
- **Optional helpers it uses:** ffmpeg on PATH (silence and loudness), numpy, librosa (beat detection). Run its `scripts/doctor.py` to see what is missing.
- **Free edition:** has an in-app bridge script that worked on Free 21.0; their docs say Free 21.1 moved Python scripting to Studio and the Scripts menu no longer lists it. Treat Free 21.1+ as unsupported by this server.
- **Update checks:** it checks GitHub for new releases at startup (throttled, can be turned off in the installer).

## emircbngl/davinci-resolve-mcp-free (Free)

- **Licence:** MIT. **Last commit:** 22 Dec 2026. Active.
- **Needs:** Python 3.11+, ffmpeg and ffprobe, Resolve Free or Studio. macOS 12+ for the UI-automation tools; the rest also runs on Windows and Linux.
- **Install:** into its own virtual environment from PyPI, package `davinci-resolve-mcp-free`, then point the MCP client at the `resolve-pilot` command inside it (full path, no `~`).
- **How it reaches Free:** a live Lua bridge started inside Resolve, FCPXML timelines Resolve imports, paste-ready Lua snippets, and on macOS the Accessibility API for menus and AI tools.
- **Covers:** import media, build and change timelines, import timelines, markers, clip colours, LUTs, queue renders, run Lua.
- **Mac App Store build** of Resolve is sandboxed; the bridge has to be started from inside Resolve's own Scripts menu. Their docs cover it.

## Others seen, not recommended as the default

| Project | Why not the default |
|---|---|
| CiprianSpiridon/davinci-resolve-mcp | MIT, large tool set, last commit Aug 2026, quieter |
| DigitalWorkflowCompany/resolve-mcp | No licence file found, last commit Jun 2026 |
| lordhoell, hoyt-harness, kerwilgil, Aedelon | Not read in detail; check activity and licence before use |

## What no MCP can do

- Replace the editor's eyes and ears. Grades and mixes still need a human check.
- Use Studio-only features on Free.
- Undo reliably. Resolve's undo history doesn't always capture scripted changes. Save first, work on duplicates.
