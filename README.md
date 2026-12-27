# Video editing with Claude and Codex

Skills that turn Claude (or Codex) into a sharp assistant editor: it researches references and builds moodboards with you, plans the job, preps your media, builds cut lists, writes captions, checks your exports, and, if you want, works directly inside DaVinci Resolve, Premiere Pro or CapCut.

You stay the editor. It does the legwork and tells you plainly what it measured and what still needs your eyes and ears.

**Setup time: about 10 minutes** for the skills. Connecting an editing app is optional and takes another 10.

---

## What's in the kit

Nine skills:

- **`video-editing-workflow`**: the house rules. Footage from folders, selects, timing table, voiceover, sound, QC, delivery. Loads on any editing job.
- **`moodboard-and-reference`**: ideation and research. Collects references, measures their pace and palette, builds boards by direction, and handles long films by sequence.
- **`pre-production`**: brief, two-column script with real timings, shot list, storyboard, folder setup, proxies, contact sheets, licence log.
- **`post-production`**: assembly, rough cut, picture lock, EDL and XML handoffs, colour order of work, audio, captions, export and QC, review notes.
- **`davinci-resolve`**: drives Resolve live (Studio or Free), hands you files Resolve imports, or coaches you through doing it yourself.
- **`premiere-pro`**: drives Premiere live through a community bridge, hands you files Premiere imports, or coaches you through doing it yourself.
- **`capcut`**: honest about CapCut's limits. Edits drafts through a community tool, makes you a handoff pack, or coaches you through doing it yourself.
- **`solo-edit`**: for when there's no editor at the desk. Claude takes the job from brief to delivered file, makes the calls an editor would (and logs every one so you can reverse it), then checks its own export: measured QC, frame pairs at every cut, a muted phone-size pass, on-screen text read back letter by letter, and the voiceover transcribed back against the script.
- **`code-built-video`**: reels, titles, end cards and launch films built as code and rendered frame by frame, with HyperFrames, Remotion, Motion Canvas or Manim. One source, every aspect ratio, the same frames every render.

Each app skill has an in-depth hand-editing guide (shortcuts, colour pipeline, speed and stabilising, performance, export), written from the official manuals, which are linked in [MANUALS.md](MANUALS.md). Each also has a quick start for someone opening the app for the first time, and [LEARNING.md](LEARNING.md) lists official training, open-source docs and community tips (marked as community, with conflicts flagged). A shared under-the-hood guide explains codecs, colour tags, frame rates and loudness, so fixes go after the cause.

Plus templates (brief, script, shot list, timing table, reference log, look and feel, review notes, delivery note, decision log), four tested tools (timing table to EDL; a reference breakdown that measures cuts, pace and palette; a QC check that measures an export and saves the frames to look at; a beat grid that finds the beats in a music track so cuts land on them), and copy-paste prompts in [PROMPTS.md](PROMPTS.md).

Some of the checks came from a fan-made set of "Film Crew" prompt cards (by 4rblaber on X, not Anthropic's own), rewritten to fit this kit: place the end card first, cut two versions of the key moment and watch both, check every descender for clipping, and watch once muted at phone size.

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
- **Renders, exports and anything that spends credits wait for your yes.** In a solo edit you give one go for the job's local renders up front; paid generations still ask each time.
- **Claude can't hear audio.** It measures loudness and tells you what it measured, then asks you to listen.
- **The editing-app connections are community projects**, not made by Blackmagic, Adobe or ByteDance. They're free and open source (MIT), and they can break after an app update. The file route (EDL, XML, SRT) always works.

## Folder map

```
skills/            the nine skills (each with references, some with templates and tools)
setup/             plain-language setup guides
CONNECTIONS.md     what each editing-app connection can and can't do
PROMPTS.md         copy-paste prompts
MANUALS.md         links to the official manuals and help for each app
LEARNING.md        quick starts and where to learn each tool
AGENTS.md          instructions for Codex
tools/             package-skills.sh (zips skills for Claude Desktop)
STYLE.md           writing rules for anyone editing the skills
```

## License

MIT. See [LICENSE](LICENSE).
