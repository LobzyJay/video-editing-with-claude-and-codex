# Connect DaVinci Resolve

Which version do you have? Open Resolve, then **DaVinci Resolve** menu > **About DaVinci Resolve**. If it says **Studio**, follow Part A. If not, you have the free version: follow Part B.

You don't have to connect at all. Without a connection, Claude writes files (an EDL cut list, captions, LUTs, small Console snippets) that you import yourself. That always works.

## Part A: Resolve Studio

Uses [samuelgursky/davinci-resolve-mcp](https://github.com/samuelgursky/davinci-resolve-mcp), free and open source (MIT).

**You need:** Resolve Studio, Node.js (the LTS installer from nodejs.org), Python 3.10 or newer (the installer from python.org; on a Mac this matters, because Resolve only finds Python in certain places).

1. Open Resolve. Go to **Preferences > System > General** and set **External scripting using** to **Local**. Restart Resolve.
2. Open the terminal and paste:
   ```bash
   npx davinci-resolve-mcp setup
   ```
3. Follow its questions. When it asks which apps to configure, pick the one you use (Claude Desktop, Claude Code or Codex).
4. Quit and reopen Claude (or your app) so it loads the new connection.
5. With Resolve open and a project loaded, ask Claude: "Use the davinci-resolve skill. Tell me the name of my current project and list its timelines."

**Worked if:** Claude lists your timelines. **Didn't work?** See the bottom of this page.

## Part B: Resolve Free

Uses [emircbngl/davinci-resolve-mcp-free](https://github.com/emircbngl/davinci-resolve-mcp-free), free and open source (MIT). Since Resolve 21.1, Blackmagic only allows outside scripting in Studio, so this one works through a small helper script that runs inside Resolve.

**You need:** Python 3.11 or newer (python.org), FFmpeg (see `00-start-here.md`).

1. In the terminal, make a home for it and install it (Mac with Apple Silicon shown; the project's page lists the line for Windows and Intel Macs):
   ```bash
   python3 -m venv ~/resolve-pilot
   ~/resolve-pilot/bin/pip install "davinci-resolve-mcp-free[transcribe,ui]"
   ```
2. Add it to Claude Desktop: open **Settings > Developer > Edit Config**, and add this inside `mcpServers` (replace `YOURNAME` with your Mac user name):
   ```json
   "resolve-pilot": { "command": "/Users/YOURNAME/resolve-pilot/bin/resolve-pilot" }
   ```
   For Claude Code: `claude mcp add resolve-pilot -- /Users/YOURNAME/resolve-pilot/bin/resolve-pilot`
3. Follow the project page's step for starting the bridge inside Resolve (Workspace > Scripts).
4. Restart Claude and ask: "Use the davinci-resolve skill. What project is open in Resolve?"

## If it doesn't work

- **"Can't connect to Resolve":** Resolve must be open with a project loaded. On Studio, check External scripting is set to Local.
- **Mac, Python not found:** install Python from python.org (not Homebrew), then rerun the setup.
- **Claude doesn't show the tools:** quit Claude completely and reopen it.
- **Still stuck:** run `python scripts/doctor.py` in the installed folder (Studio server) and paste what it says into Claude.

Always save your project before asking Claude to change it. Resolve's Undo doesn't always catch scripted changes.
