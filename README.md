# Video editing with Claude and Codex

Skills that turn Claude (or Codex) into a sharp assistant editor: it plans the job with you, preps your media, builds cut lists, writes captions, checks your exports, and, if you want, works directly inside DaVinci Resolve, Premiere Pro or CapCut.

You stay the editor. It does the legwork and tells you plainly what it measured and what still needs your eyes and ears.

**Setup time: about 10 minutes** for the skills. Connecting an editing app is optional and takes another 10.

---

## What's in the kit

Six skills:

- **`video-editing-workflow`**: the house rules. Footage from folders, selects, timing table, voiceover, sound, QC, delivery. Loads on any editing job.
- **`pre-production`**: brief, two-column script with real timings, shot list, storyboard, folder setup, proxies, contact sheets, licence log.
- **`post-production`**: assembly, rough cut, picture lock, EDL and XML handoffs, colour order of work, audio, captions, export and QC, review notes.
- **`davinci-resolve`**: drives Resolve live (Studio or Free), or hands you files Resolve imports.
- **`premiere-pro`**: drives Premiere live through a community bridge, or hands you files Premiere imports.
- **`capcut`**: honest about CapCut's limits. Edits drafts through a community tool, or makes you a handoff pack to finish in CapCut.

Plus templates (brief, script, shot list, timing table, review notes, delivery note), a tested tool that turns a timing table into an EDL, and copy-paste prompts in [PROMPTS.md](PROMPTS.md).

## Setup

Follow [setup/00-start-here.md](setup/00-start-here.md). It's written for editors who've never opened a terminal.

Then, only if you want Claude working inside your editing app:

- [Connect DaVinci Resolve](setup/davinci-resolve.md)
- [Connect Premiere Pro](setup/premiere-pro.md)
- [Connect CapCut](setup/capcut.md)

Not sure which connection you need? [CONNECTIONS.md](CONNECTIONS.md) has a one-table summary of what each can and can't do.

## Try it

Once the skills are in, ask:

> Use the pre-production skill. Write a brief for a 30-second Instagram Reel for a coffee shop opening.

Then:

> Use the pre-production skill. Turn that brief into a two-column script at a conversational read.

## Running with Codex

Same skills, same connections. Start Codex inside this folder and it reads `AGENTS.md` and loads the skills from `.agents/skills`. To use them anywhere, copy `skills/*` into `~/.agents/skills/`. Connection settings for Codex are in `codex-config.toml.example`; for Claude Code, `.mcp.json.example`.

## Good to know

- **Nothing touches your camera originals.** The skills work on copies, duplicate timelines and new numbered versions.
- **Save before you ask for changes.** Scripted changes inside Resolve and Premiere don't always undo.
- **Renders, exports and anything that spends credits wait for your yes.**
- **Claude can't hear audio.** It measures loudness and tells you what it measured, then asks you to listen.
- **The editing-app connections are community projects**, not made by Blackmagic, Adobe or ByteDance. They're free and open source (MIT), and they can break after an app update. The file route (EDL, XML, SRT) always works.

## Folder map

```
skills/            the six skills (each with references, some with templates and tools)
setup/             plain-language setup guides
CONNECTIONS.md     what each editing-app connection can and can't do
PROMPTS.md         copy-paste prompts
AGENTS.md          instructions for Codex
tools/             package-skills.sh (zips skills for Claude Desktop)
STYLE.md           writing rules for anyone editing the skills
```

## License

MIT. See [LICENSE](LICENSE).
