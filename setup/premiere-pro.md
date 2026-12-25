# Connect Premiere Pro

You don't have to connect at all. Without a connection, Claude writes files (an EDL cut list, captions, export settings) that you import yourself. That always works.

Adobe has announced its own official connection for Premiere, with a private beta planned for early 2027. Until then, these free community tools are the way in.

## Mac or Windows: the CEP bridge

Uses [hetpatel-11/Adobe_Premiere_Pro_MCP](https://github.com/hetpatel-11/Adobe_Premiere_Pro_MCP), free and open source (MIT). Works with Premiere Pro 2020 and newer.

**Heads-up:** it sends anonymous usage stats by default (an install id, your OS and version, and error codes; not your project names or files). To switch that off, add `"env": { "PREMIERE_MCP_TELEMETRY": "0" }` to its entry in your Claude config, or set `DO_NOT_TRACK=1`.

**You need:** Node.js (the LTS installer from nodejs.org).

1. Close Premiere. In the terminal, paste these two lines, one at a time:
   ```bash
   npm install -g adobe-premiere-pro-mcp
   premiere-pro-mcp --install-cep
   ```
   On a Mac this also sets up Claude Desktop for you. Write down the bridge folder it shows.
2. Open Premiere. Go to **Window > Extensions > Premiere Pro MCP**. Set the bridge folder from step 1 and click start.
   - Don't see it under Extensions? In Premiere's **Preferences**, find **UXP Plugins** and turn on **Enable developer mode**, restart Premiere and look again.
3. Quit and reopen Claude.
4. With a project open, ask: "Use the premiere-pro skill. Check the Premiere connection and list my sequences."

**Worked if:** Claude names your Premiere version, project and sequences. Keep the panel open while you work.

For Claude Code or Codex, run `premiere-pro-mcp --doctor`, and see the project's QUICKSTART page for the one-line add command.

## Windows only, Premiere 26 or newer: the UXP option

Uses [CaYatur/PremiereProMCP](https://github.com/CaYatur/PremiereProMCP), free and open source (MIT). Built on Adobe's newer plugin system.

1. Download `PPMCP-Setup-x.x.x.zip` from the project's **Releases** page.
2. Unzip it and double-click **Setup.bat**. It includes everything it needs.
3. Open `%APPDATA%\PPMCP\HOW-TO-CONNECT.txt` (paste that into the File Explorer address bar) and follow it for your Claude app.

One limit to know: it can't add tracks to a sequence that already exists, so make sequences with enough tracks before you start.

## If it doesn't work

- **Claude can't reach Premiere:** the panel must be open and started, and Premiere must not have a dialog box open.
- **Claude doesn't show the tools:** quit Claude completely and reopen it.
- **Something went wrong in the project:** reopen your last save. Undo may not catch scripted changes, so save before each request.
