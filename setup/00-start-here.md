# Start here

This gets the skills working in about 10 minutes. You don't need to know how to code. Where a step says "terminal", that's the Terminal app on a Mac (search for it with Spotlight) or PowerShell on Windows (search the Start menu). You paste a line in and press Enter.

## 1. Pick the app you'll talk to

| App | Best for | Live control of Resolve, Premiere, CapCut |
|---|---|---|
| **Claude Desktop** | Editors who want the simplest setup | Yes, through MCP servers |
| **Claude Code** | Editors comfortable with a terminal, batch jobs, FFmpeg work | Yes |
| **Codex CLI** | People who already use OpenAI's Codex | Yes |

Not sure? Start with Claude Desktop. You can add the others later; the skills are the same files.

## 2. Get the kit onto your computer

On GitHub, open this repo, click the green **Code** button, then **Download ZIP**. Unzip it somewhere you'll find again, like your Documents folder.

(If you use git: `git clone https://github.com/LobzyJay/video-editing-with-claude-and-codex.git`.)

## 3. Install the skills

### Claude Desktop (or claude.ai)

1. In the terminal, go into the kit folder and run the packer. On a Mac:
   ```bash
   cd ~/Documents/video-editing-with-claude-and-codex
   bash tools/package-skills.sh
   ```
   On Windows, open the `skills` folder, right-click each skill folder and choose **Compress to ZIP file**.
2. In Claude, open **Settings**, then **Capabilities** (called **Skills** in some versions), and upload each ZIP from the `dist` folder. Upload all seven; they point at each other.

### Claude Code

```bash
mkdir -p ~/.claude/skills
cp -r skills/* ~/.claude/skills/
```

### Codex CLI

```bash
mkdir -p ~/.agents/skills
cp -r skills/* ~/.agents/skills/
```

Or start Codex inside the kit folder; it picks the skills up from `.agents/skills` and reads `AGENTS.md`.

## 4. Check it worked

Ask: "Use the pre-production skill. Write a brief for a 30-second Instagram Reel for a coffee shop opening."

You should get a one-page brief with a list of the defaults it chose. If Claude doesn't seem to know the skill, see `troubleshooting.md`.

## 5. Connect your editing app (optional)

The skills already help without any connection: planning, scripts, shot lists, timing tables, EDLs you import, captions, export checks. Connect your editing app only if you want Claude to make changes inside it.

- DaVinci Resolve: `davinci-resolve.md`
- Premiere Pro: `premiere-pro.md`
- CapCut: `capcut.md`

## Handy extras

Several skills use FFmpeg to measure and check files. Install it once:
- Mac: install Homebrew from brew.sh, then `brew install ffmpeg`
- Windows: `winget install ffmpeg`
