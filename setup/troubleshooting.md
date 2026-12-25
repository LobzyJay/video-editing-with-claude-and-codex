# Troubleshooting

**Claude doesn't use the skill.** Name it in your message: "Use the post-production skill." In Claude Desktop, check the skill shows in Settings and is switched on. In Claude Code, check the folder exists: `ls ~/.claude/skills`.

**Claude says it has no Resolve, Premiere or CapCut tools.** The connection isn't loaded. Quit the Claude app completely (not just the window) and reopen it. In Claude Code, run `claude mcp list` to see what's connected. In Codex, `codex mcp list`.

**"command not found" for npx, npm or node.** Install Node.js from nodejs.org, then close and reopen the terminal.

**"command not found" for python3 or pip.** Install Python from python.org, then close and reopen the terminal. On Windows, use `py` in place of `python3`.

**"command not found" for ffmpeg.** See the Handy extras section of `00-start-here.md`.

**The edit went wrong.** Reopen your last saved project. Scripted changes don't always undo. Ask Claude to work on a duplicate timeline or sequence next time; the skills do this by default.

**Claude says a feature is Studio-only.** That's Resolve's free edition. Ask for the file route instead: Claude writes a file you import.

**Still stuck.** Copy the exact error message and paste it to Claude with "Use the matching setup guide in my video editing kit and help me fix this."
