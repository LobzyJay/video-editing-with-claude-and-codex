# AGENTS.md

Instructions for Codex and any other agent that reads AGENTS.md. Claude Code uses the skills directly and ignores this file.

## What this repo is

Six skills for video editors, from planning to delivery, plus connections to DaVinci Resolve, Premiere Pro and CapCut. They live in `skills/` and reach Codex through `.agents/skills` (a link to `skills/`).

| Skill | Load when |
|---|---|
| `video-editing-workflow` | Any editing job. House rules, footage handling, voiceover, sound, delivery. Load first. |
| `pre-production` | Brief, script, shot list, storyboard, asset prep, before cutting. |
| `post-production` | Rough cut to delivery, EDL and XML handoffs, colour, audio, captions, export, QC. |
| `davinci-resolve` | Resolve is the tool. Live MCP (Studio or Free) or the file route. |
| `premiere-pro` | Premiere Pro is the tool. Live MCP (CEP or UXP) or the file route. |
| `capcut` | CapCut is the tool. Draft-file MCP, handoff pack, or manual steps. |

Tool skills layer on top of `post-production`. Load references lazily, from the table in each SKILL.md.

## Hard rules

1. Every skill says "Claude". Read it as you. The rules apply to whichever agent is driving.
2. Never change camera originals. Work on copies, duplicates and new versions.
3. Save before any scripted change in an editing app. Their undo can't be trusted with scripted changes.
4. Never start a final render, an export queue or a credit-spending generation without the user's explicit go.
5. Never delete media, timelines, sequences, projects or drafts unless the user names the item and says yes.
6. Measure before claiming: length, frame rate, size and loudness come from `ffprobe` and `ebur128`.

## Editing this repo

Read `STYLE.md` before writing any skill content. No em dashes. SKILL.md files stay at 40 to 80 lines; knowledge goes in `references/`. Keep `CONNECTIONS.md` dated when you update it.
