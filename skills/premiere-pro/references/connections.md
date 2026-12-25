# Premiere Pro connections

Checked 25 December 2026 by reading each project's own repository and news coverage of Adobe MAX 2026.

## Adobe's own MCP

Adobe announced local MCP integrations for Photoshop, Illustrator, Premiere and After Effects at MAX in November 2026, with a private beta planned for early 2027 (9to5mac, 10 Nov 2026). Not available yet. When it ships, prefer it over the community bridges and update this file.

## hetpatel-11/Adobe_Premiere_Pro_MCP (CEP bridge, Mac and Windows)

- **Licence:** MIT. **Last commit:** 15 Dec 2026. Active.
- **Needs:** Premiere Pro 2020 or newer (tested on 26.0), Node and npm.
- **Install:** `npm install -g adobe-premiere-pro-mcp`, then `premiere-pro-mcp --install-cep`. That installs the CEP panel, turns on Adobe's CEP debug setting, and configures Claude Desktop on macOS (and Claude Desktop plus VS Code on Windows). `premiere-pro-mcp --doctor` checks the install. There is also a Claude Desktop `.mcpb` bundle on its Releases page (unsigned), a Claude Code plugin and a Codex plugin.
- **In Premiere:** restart, then Window > Extensions > Premiere Pro MCP, set the bridge folder the installer showed, and start the bridge. Keep the panel open while working.
- **How it works:** the MCP server writes command files to a folder; the panel picks them up and runs them as ExtendScript inside Premiere.
- **Covers:** 284 tools: projects, bins, import, sequences, clips, trims, markers, effects discovery, transitions, audio levels, export, FCP XML import and export, undo.
- **Known gaps (their docs):** importing After Effects comps is switched off because it can hang the bridge.
- **Telemetry:** on by default. Their docs say it sends an install id, OS and version once a day, plus tool name and error code on a failure; not project names, paths or arguments. To turn it off, set `PREMIERE_MCP_TELEMETRY=0` (or `DO_NOT_TRACK=1`) in the server environment; their PRIVACY.md lists the other ways. Tell the editor before installing.
- **Long term:** Adobe is moving extensions from CEP to UXP. CEP still works in Premiere 26, but may stop in a later version.

## CaYatur/PremiereProMCP (UXP, Windows only)

- **Licence:** MIT. **Last commit:** 13 Dec 2026. Active.
- **Needs:** Windows, Premiere Pro 26.0 or newer. The release ZIP bundles Node.
- **Install:** download `PPMCP-Setup-x.x.x.zip` from its GitHub Releases, extract, run `Setup.bat`. It writes `HOW-TO-CONNECT.txt` and an MCP config snippet into `%APPDATA%\PPMCP\`. The UXP plugin is loaded with Adobe's UXP Developer Tool.
- **Covers:** 291 tools (118 on by default): timeline edits, markers, audio, export.
- **Known gaps (their docs):** no way to add tracks after a sequence exists (a Premiere API gap, not theirs); writing text into MOGRT fields fails on UXP, so editable titles need its optional CEP text bridge; some calls retry internally and feel slow.

## Others seen, not recommended as the default

| Project | Why not the default |
|---|---|
| stxss/premiere-mcp | MIT, Dec 2026, smaller; worth a look for its ffmpeg and Whisper helpers |
| lobodosaas, Utopai-Research, juniornkanabassi, richardkerr-ui | Look like copies of one project under different names; check which is the original before trusting any |
| johnstk/stocker-premiere | Not read in detail |

## What no bridge can do yet

- See or hear the Program monitor. Use exported stills and the editor's ears.
- Drive Premiere when the panel is closed or Premiere is busy with a modal dialog.
