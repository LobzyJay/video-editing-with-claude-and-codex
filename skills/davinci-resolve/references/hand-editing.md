# Resolve, hand editing in depth

For editors driving Resolve themselves, and for Claude recommending a technique. Written in this kit's own words from Blackmagic's official documents (links at the end) and documented behaviour. Where something is inferred rather than documented, it says so. Checked against Resolve 21 documents, December 2026.

## Pages and what each is for

| Page | Use it for | Shift + key (default) |
|---|---|---|
| Media | Importing, organising bins, metadata, syncing audio, proxies | 2 |
| Cut | Fast assembly, social edits, source tape, dual timeline | 3 |
| Edit | Full editing, trimming, titles, multicam, subtitles | 4 |
| Fusion | Node-based compositing, motion graphics, tracking | 5 |
| Color | Grading, node graph, scopes, power windows, tracking | 6 |
| Fairlight | Audio editing and mixing, buses, loudness | 7 |
| Deliver | Render settings and the render queue | 8 |
| Photo (new in 21) | Stills grading, RAW photos, albums that feed the other pages | check the page bar |

The page shortcuts are long-standing defaults (Shift 2 to Shift 8); confirm in DaVinci Resolve > Keyboard Customization if they've been changed.

## Editing shortcuts that matter

From Blackmagic's published shortcut list (Mac shown; Windows uses Ctrl for Cmd and Alt for Option):

| Action | Key |
|---|---|
| Selection mode / Trim edit mode / Blade mode | A / T / B |
| Split clip at playhead | Cmd B (also Cmd \\) |
| Insert / Overwrite / Replace / Place on top | F9 / F10 / F11 / F12 |
| Fit to fill / Append at end | Shift F11 / Shift F12 |
| Delete leaving a gap / Ripple delete | Delete / Shift Delete |
| Mark in / out, add marker | I / O, M |
| Shuttle back / stop / forward | J / K / L |
| Snapping / linked selection | N / Shift Cmd L |
| Match frame | F |
| Colour: add serial / parallel / layer node | Option S / Option P / Option L |
| Grab still | Option Cmd G |

Three-point editing works as in any NLE: set two of source in, source out, timeline in, timeline out, and Resolve works out the fourth. Track destination controls (the patch buttons left of the timeline) decide where the clip lands.

### Trim mode in practice

Press T, then click near an edit: the cursor changes to ripple (on one side), roll (on the cut itself), slip (in the middle of the clip's upper half) or slide (lower half). Dynamic trim mode lets you trim while playing with J K L. Use roll to fix a cut's timing without changing the film's length; use ripple when the length should change.

## Colour: how Resolve processes the image

**Documented:** Resolve processes colour in 32-bit floating point (Blackmagic calls this YRGB processing). Settings live in Project Settings > Color Management.

| Mode | What it does | Pick it when |
|---|---|---|
| DaVinci YRGB (not managed) | No automatic conversion; you add transforms yourself (LUTs, Color Space Transform nodes) | Simple Rec.709 jobs, or you want full manual control |
| DaVinci YRGB Color Managed | Resolve converts each clip's input colour space into a working space and out to the output space | Mixed cameras, log footage, HDR, anything you want to stay consistent |
| ACEScct / ACEScc | The industry ACES pipeline | A facility or client asks for ACES |

With colour management, the working space (often DaVinci Wide Gamut / DaVinci Intermediate) is wider than the delivery space. Grading happens in that wide space, then Resolve maps down to Rec.709 or HDR on output, with optional gamut mapping and tone mapping so highlights roll off rather than clip.

**Node order matters.** Nodes are processed left to right; an adjustment after a LUT sees the LUT's result. A sensible chain: input transform (if not colour managed) > balance > match > look > output transform. Serial nodes stack; parallel nodes blend their results; layer nodes stack with the lower node winning, like layers.

**Where grades live:**

| Level | Applies to | Use for |
|---|---|---|
| Clip | One clip | Balance and shot fixes |
| Group pre-clip / post-clip | Every clip in a group | Camera-wide fixes (pre), scene looks (post) |
| Timeline | The whole timeline, after clip grades | The film's look, film grain, final limiting |

**Scopes:** Waveform (brightness per column of the image), Parade (the same split into red, green, blue, best for spotting colour casts), Vectorscope (hue and saturation; the skin-tone indicator line shows where human skin sits regardless of ethnicity), Histogram. Workspace > Video Scopes opens them in their own window.

**Studio-only colour tools** include temporal and spatial noise reduction, Magic Mask, most DaVinci Neural Engine features, and some Resolve FX. Blackmagic publishes the exact list; check it before promising a tool on the free version.

## Speed changes and frame interpolation

Clip > Retime Controls (Cmd R) shows speed points. Retime Process in the Inspector chooses how in-between frames are made:

| Option | How it works | Result |
|---|---|---|
| Nearest | Repeats or drops whole frames | Stutters, but no artefacts |
| Frame Blend | Cross-dissolves neighbouring frames | Smooth but ghosty |
| Optical Flow | Estimates motion and builds new frames; quality set by Motion Estimation (Speed Warp is the Neural Engine option, Studio only) | Smoothest, but warps on complex motion, edges and crossing objects |

Slow motion looks best when it was shot at a higher frame rate; set the clip's playback speed to match (a 50 fps clip on a 25 fps timeline at 50%). Interpolation is the fallback.

## Stabilisation

Color page (or Edit page Inspector) > Stabilisation. Modes: Perspective (most correction, can wobble), Similarity (position, rotation, scale), Translation (position only, safest). Cropping ratio and smoothing trade stability against how much the frame is zoomed. Analyse, then check edges for black borders.

## Performance: proxies, optimised media, render cache

| Tool | What it is | Use when |
|---|---|---|
| Proxy media | Low-resolution copies linked to originals; toggle with Playback > Use Proxy Media if Available | Heavy codecs, 4K and up, slow laptops; works across machines |
| Optimized media | Resolve-made intermediate copies stored in the cache folder | Similar to proxies, but kept inside the project's cache rather than next to the media |
| Render cache | Stores rendered results of effects and grades so playback is real time; Smart or User mode | Heavy grades, noise reduction, Fusion comps |

Set the cache and proxy codec in Project Settings > Master Settings (ProRes on Mac, DNxHR on Windows are the usual choices). Long-GOP camera files (H.264, H.265) are slow to scrub because each frame depends on others; intraframe codecs (ProRes, DNxHR) are fast because every frame stands alone.

## Fairlight and loudness

- Fairlight's loudness meter can be set to a standard (EBU R128, ATSC A/85, or a custom target) in Project Settings > Fairlight. Read the integrated value after playing the whole programme through.
- Bus structure: tracks feed buses; put dialogue, music and effects on their own buses so stems export cleanly.
- Studio audio tools include Voice Isolation and the Dialogue Separator, per Blackmagic's Studio list.

## Deliver

- Start from a preset (H.264 Master, YouTube, ProRes), then set format, codec, resolution, frame rate and quality.
- Quality: "Automatic" lets the encoder decide; for masters set a restrict-to bitrate or a quality setting. Hardware encoding (on supported GPUs) is faster; software encoding is often a little more efficient at the same bitrate.
- "Individual clips" renders each clip separately with handles, for VFX or conform handoffs.
- Data levels: leave on Auto for web deliveries. Full versus video levels mismatches are a classic cause of washed-out or crushed exports. Inferred from common practice: if an export looks lighter than the viewer, check the data levels and colour tags first.

## Scripting

Resolve's scripting API (Python and Lua) is documented in a README installed with Resolve: Help > Documentation > Developer, in the Scripting folder. External scripting (from outside Resolve, which is what MCP servers use) is a Studio feature per Blackmagic's Studio list. The Lua console (Workspace > Console) runs inside Resolve.

## Official documents

- DaVinci Resolve 21 Reference Manual (PDF, about 4,400 pages): https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_21_Reference_Manual.pdf
- DaVinci Resolve 21 New Features Guide: https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf
- Resolve Studio 21 features (what is Studio only): https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_Studio_21_Features.pdf
- Keyboard shortcuts (published for Resolve 15; most defaults still apply): https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-15-Keyboard-Shortcuts.pdf

When a question goes deeper than this file, search the reference manual's index for the tool's name and read that section before answering.
