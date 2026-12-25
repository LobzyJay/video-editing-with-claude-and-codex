# Learning sources

Where Claude (and the editor) can learn each tool properly, best first. Researched 25 December 2026. Official sources outrank everything else here. Community tips are marked as such; where one disagrees with official guidance, the conflict is named.

## Official, free

| Tool | Source | What it's good for |
|---|---|---|
| Resolve | Blackmagic training page, https://www.blackmagicdesign.com/products/davinciresolve/training | Free training books (The Beginner's Guide to DaVinci Resolve 20, plus editing, colour, Fairlight and Fusion books) with lesson project files, and free training videos by page |
| Resolve | Reference Manual, Resolve 21, https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_21_Reference_Manual.pdf | Every tool; about 4,400 pages. Search its index for the feature name |
| Resolve | Blackmagic certification (listed on the training page) | Structured path if the editor wants a credential |
| Premiere | Adobe help, https://helpx.adobe.com/premiere/desktop/ | Feature-by-feature help, kept current |
| Premiere | Premiere Pro Best Practices and Workflow Guide (long-form and episodic), https://helpx.adobe.com/premiere-pro/using/long-form-episodic-best-practices.html | Adobe's free guide for big projects: hardware and settings, dailies, Productions, multicam, Dynamic Link, turnovers, remote work. Announced by Adobe in July 2022, so check newer help pages for anything version-specific |
| Premiere | UXP docs, https://developer.adobe.com/premiere-pro/uxp/ (source on GitHub: https://github.com/AdobeDocs/uxp-premiere-pro) | How plugins and scripts talk to Premiere |
| CapCut | CapCut desktop tutorial, https://www.capcut.com/resource/capcut-desktop-tutorial | Interface, shortcuts, captions, audio, licensing, export; CapCut's most complete official page |

## Open-source code and docs (how things work underneath)

| Source | Use it to understand |
|---|---|
| FFmpeg documentation, https://ffmpeg.org/documentation.html | Codecs, filters, colour tags, loudness measurement |
| OpenColorIO, https://opencolorio.org and the ACES project, https://acescentral.com | How colour management pipelines are built; Resolve and many tools follow the same ideas |
| samuelgursky/davinci-resolve-mcp and its docs, https://github.com/samuelgursky/davinci-resolve-mcp | What Resolve's scripting API can actually do, measured on real versions |
| hetpatel-11/Adobe_Premiere_Pro_MCP, https://github.com/hetpatel-11/Adobe_Premiere_Pro_MCP | Premiere's ExtendScript surface and its limits |
| JmsLdrn/capcut-mcp, https://github.com/JmsLdrn/capcut-mcp | How CapCut drafts are structured (reverse-engineered, not official) |

## Community (useful, not authoritative)

Subreddits: r/davinciresolve, r/premiere, r/editors (working editors, career and workflow), r/colorists (grading), r/CapCut (mostly beginner help). Also the official Blackmagic forum and Adobe Community forums, where staff sometimes answer.

Community-reported tips worth knowing, each checked against the official guidance:

| Tip (community-reported) | Where | Check against official guidance |
|---|---|---|
| Do rough assembly on Resolve's Cut page, using Source Tape to see all clips as one tape; switch to Edit for precise trimming | r/davinciresolve, highly upvoted tips post | Consistent with Blackmagic's training order |
| Use Smart Bins with rules so new media sorts itself | r/davinciresolve | Consistent; Smart Bins are a Resolve feature |
| Set Render Cache to Smart, keep the cache on a fast SSD separate from the media drive | r/davinciresolve | Consistent with how the render cache works |
| Use Gallery stills and split-screen wipes to match shots | r/davinciresolve | Consistent with Color page tools |
| Save a render preset for every delivery type | r/davinciresolve | Consistent |
| Generate proxies as **H.264** | r/davinciresolve | **Conflicts** with general engineering advice in this kit: H.264 is long-GOP and slower to scrub; ProRes Proxy or DNxHR LB are usually smoother as proxies. H.264 proxies are smaller, so they can make sense for remote work |
| For learning colour grading, structured paid courses (for example Lowepost, Mixing Light, Dado Valentic's courses) beat scattered free videos | r/colorists, opinion post | Opinion only; Blackmagic's free colour book covers the fundamentals first |
| Search before you ask: most beginner questions are already answered | r/premiere | Good practice |

Commonly recommended YouTube teachers for Resolve, from an r/davinciresolve beginner list: Casey Faris, MrAlexTech, Patrick Stirling, Darren Mostyn, Jason Yadlovski. Community picks, not endorsed by Blackmagic; check the date on any video, because menus change between versions.

## How Claude should use this

1. Answer from the app skill's hand-editing reference first.
2. If the question goes further, read the official source in the table above.
3. Use community tips only as ideas to check, say they're community-reported, and name any conflict with official guidance.
4. Never copy text from a manual, book or post into the repo; summarise in your own words and link.
