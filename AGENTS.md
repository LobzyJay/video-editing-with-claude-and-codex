# AGENTS.md

Instructions for Codex and any other agent that reads AGENTS.md. Claude Code uses the skills directly and ignores this file.

## What this repo is

Nine skills for video editors, from research to delivery, a solo mode where the agent finishes the job and checks its own work, video built from code, plus connections to DaVinci Resolve, Premiere Pro and CapCut and in-depth notes for editing each by hand. They live in `skills/` and reach Codex through `.agents/skills` (a link to `skills/`).

| Skill | Load when |
|---|---|
| `video-editing-workflow` | Any editing job. House rules, footage handling, voiceover, sound, delivery. Load first. |
| `moodboard-and-reference` | Ideation: references, breakdowns, moodboards, look and feel, long-form research. |
| `pre-production` | Brief, script, shot list, storyboard, asset prep, before cutting. |
| `post-production` | Rough cut to delivery, EDL and XML handoffs, colour, audio, captions, export, QC. |
| `davinci-resolve` | Resolve is the tool. Live MCP (Studio or Free), the file route, or coaching a hand edit. |
| `premiere-pro` | Premiere Pro is the tool. Live MCP (CEP or UXP), the file route, or coaching a hand edit. |
| `capcut` | CapCut is the tool. Draft-file MCP, handoff pack, manual steps, or coaching a hand edit. |
| `solo-edit` | No editor driving: brief to delivered file alone, decision log, self-review, QC and beat tools. |
| `code-built-video` | The film or graphic is code rendered to video: HyperFrames, Remotion, Motion Canvas, Manim. |

Tool skills layer on top of `post-production`. Load references lazily, from the table in each SKILL.md.

## Hard rules

1. Every skill says "Claude". Read it as you. The rules apply to whichever agent is driving.
2. Never change camera originals. Work on copies, duplicates and new versions.
3. Save before any scripted change in an editing app. Their undo can't be trusted with scripted changes.
4. Never start a final render, an export queue or a credit-spending generation without the user's explicit go.
5. Never delete media, timelines, sequences, projects or drafts unless the user names the item and says yes.
6. When coaching a hand edit, answer from the app skill's hand-editing reference and the official manual it links, not from memory.
7. Measure before claiming: length, frame rate, size and loudness come from `ffprobe` and `ebur128`. `skills/solo-edit/tools/qc_check.py` runs them all.
8. Code-built animation is keyed to the frame number or a fixed seed, never the clock.

## Editing this repo

Read `STYLE.md` before writing any skill content. No em dashes. SKILL.md files stay at 40 to 80 lines; knowledge goes in `references/`. Keep `CONNECTIONS.md` dated when you update it.
