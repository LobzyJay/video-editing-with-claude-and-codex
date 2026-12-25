# Premiere Pro, hand editing in depth

For editors driving Premiere themselves, and for Claude recommending a technique. Written in this kit's own words from Adobe's official help pages (links at the end) and documented behaviour. Where something is inferred rather than documented, it says so. Adobe's help now calls the app "Adobe Premiere"; versions 25 and 26 are current as of December 2026.

## Workspaces

Window > Workspaces, or Alt/Option + Shift + a number: 1 All Panels, 2 Assembly, 3 Audio, 4 Captions and Graphics, 5 Color, 6 Editing, 7 Effects, 8 Essential, 9 Learning, 0 resets the current one. Panels: Shift 1 Project, Shift 2 Source Monitor, Shift 3 Timeline, Shift 4 Program Monitor, Shift 5 Effect Controls, Shift 7 Effects.

## Editing shortcuts that matter

From Adobe's default shortcut page (Windows / macOS):

| Action | Windows | macOS |
|---|---|---|
| Mark in / out / clip | I / O / X | I / O / X |
| Insert / Overwrite | , / . | , / . |
| Lift / Extract | ; / ' | ; / ' |
| Add edit / Add edit to all tracks | Ctrl K / Ctrl Shift K | Cmd K / Shift Cmd K |
| Extend selected edit to playhead | E | E |
| Ripple delete | Shift Delete (or Alt Backspace in the timeline) | Shift Forward Delete (or Opt Delete) |
| Match frame / reverse match frame | F / Shift R | F / Shift R |
| Snap in timeline | S | S |
| Add marker / next marker | M / Shift M | M / Shift M |
| Render effects in to out | Enter | Enter |
| Export media / send to Media Encoder | Ctrl M / Alt Shift M | Cmd M / Opt Shift M |
| Speed/Duration / Audio gain | Ctrl R / G | Cmd R / G |
| Nudge clip one frame / five frames | Alt Left/Right, add Shift | Cmd Left/Right, add Shift |
| Slip one frame | Ctrl Alt Left/Right | Opt Cmd Left/Right |
| Slide one frame | Alt , / Alt . | Opt , / Opt . |
| Keyboard shortcuts editor | Ctrl Alt K | Cmd Opt K |

Tool keys are long-standing defaults not listed on that page section: V selection, A track select forward, B ripple edit, N rolling edit, R rate stretch, C razor, Y slip, U slide, P pen, T type, H hand, Z zoom. Q and W ripple-trim the previous or next edit to the playhead. Confirm in the shortcuts editor if a key does something else.

**Track targeting:** the source patch buttons (left side of the timeline) decide where insert and overwrite put the clip; the track targets decide which tracks "go to next edit", add edit and match frame use. Most "the clip went to the wrong track" problems are targeting.

## Colour management (documented)

Premiere's colour management, from Adobe's help pages:

- **Input:** Premiere reads colour space from the file where it can. Raw formats (ProRes RAW, ARRI, Canon, RED, Sony) carry the most reliable metadata. Many log formats in QuickTime, MXF or MP4 don't carry full colour metadata, so they may need tagging by hand: select clips > Modify > Color (or the Lumetri Settings tab). Media transcoded through Media Encoder often loses that metadata too.
- **Supported log inputs** include Apple Log, ARRI LogC3 and LogC4, Canon Log 1 to 3, DJI D-Log, Fuji F-Log, Leica L-Log, Panasonic V-Log, RED Log3G10, Sony S-Log 1 to 3, ACEScct.
- **Working and output:** set per sequence (Sequence Settings > Color, or the Lumetri Settings tab's sequence controls). Don't change the working colour space after you've started grading: colour-space-aware effects (Lumetri, Black and White, Tint, Extract, Color Pass, Color Replace, Track Matte Key, Cross Dissolve, Film Dissolve, Dip to Black) will look different.
- **Tone mapping** squeezes HDR or wide-range media into SDR. Three methods: Hue Preservation (the default, adjustable highlight saturation and knee, good all-rounder), By Channel (smooth, can darken and desaturate highlights), Max RGB (smooth, keeps more highlight saturation). Applied on input it happens before effects, so highlight detail it throws away can't be recovered by grading; applied on output (Sequence Settings > Color > Advanced) it happens after grading, for the whole sequence. For grading, output tone mapping is usually the better choice.
- **Gamut compression:** Luminance Preserving (default, desaturates out-of-range colours) or Saturation Preserving (keeps saturation, darkens). Only affects wide-gamut media with saturated highlights.
- **Project setting:** Enable Color Space Aware Effects is off for projects imported from older versions, so old projects keep their old look.

## Lumetri Color: order of work

Lumetri sections in order: Basic Correction (white balance, tone, saturation; the Auto button is a starting point only), Creative (looks, faded film, sharpen, vibrance), Curves (RGB curves and hue-versus curves), Color Wheels and Match (shadows, midtones, highlights; Color Match compares a reference frame), HSL Secondary (key one colour range and adjust only that), Vignette.

Practice: balance on each clip; put the look on an adjustment layer above the cut (File > New > Adjustment Layer) so one change updates the film. Use Lumetri Scopes (Window > Lumetri Scopes): waveform, parade, vectorscope with the skin-tone line.

## Speed and interpolation

Clip > Speed/Duration (Ctrl/Cmd R). Time Interpolation options:

| Option | How it works | Result |
|---|---|---|
| Frame Sampling | Repeats or drops frames | Stutter, no artefacts |
| Frame Blending | Blends neighbouring frames | Smooth but ghosty |
| Optical Flow | Estimates motion to build new frames | Smoothest; warps on complex motion |

Time remapping (right-click clip > Show Clip Keyframes > Time Remapping) draws speed ramps on the clip itself.

## Stabilisation

Warp Stabilizer (Effects > Distort) analyses the clip in the background, then stabilises. Result: Smooth Motion (keeps the camera move, removes shake) or No Motion (locks the shot). Method: Position; Position, Scale, Rotation; Perspective; Subspace Warp (the default, most powerful, most likely to warp faces and straight lines). Subspace Warp is the first suspect when a stabilised shot wobbles like jelly; step down to Perspective or Position, Scale, Rotation. Documented in Adobe's help; the jelly symptom is common experience, not Adobe's wording.

## Audio

- Essential Sound panel: tag clips as Dialogue, Music, SFX or Ambience. Dialogue has Enhance Speech and loudness auto-match; Music has Auto Ducking (Ducking) that keys under dialogue.
- Audio Track Mixer (Shift 6) for track levels and submixes; put dialogue, music and effects on submixes so stems export.
- Measure the final export with `ebur128` regardless of what the meters say.

## Text, captions and graphics

- Text panel: Transcript (Transcribe sequence or clips), then Captions (Create captions). Text-based editing lets you cut by deleting words in the transcript.
- Essential Graphics: titles and MOGRTs (motion graphics templates, often made in After Effects). Save styles as Track Styles so every caption matches.
- Shortcuts: Ctrl/Cmd T new text layer; Ctrl/Cmd Alt/Opt A new caption track; Ctrl/Cmd Alt/Opt C caption at playhead.

## Performance

| Tool | What it is | Use when |
|---|---|---|
| Proxies | Low-resolution copies linked to originals (right-click > Proxy > Create Proxies, or ingest settings); toggle with the Program Monitor's proxy button | 4K and up, long-GOP codecs, slow machines |
| Preview files | Rendered sections of the timeline (Enter renders in to out); red bar means needs rendering, yellow may play, green is rendered | Heavy effects |
| Render and Replace | Bakes a clip (often a Dynamic Link After Effects comp) to a file | Heavy comps, speed |

Mercury Playback Engine: set to GPU acceleration in Project Settings > General. Long-GOP camera files (H.264, H.265) are slow to scrub because each frame depends on others; intraframe codecs (ProRes, DNxHR) are fast because each frame stands alone.

## Export

Export mode (Ctrl/Cmd M): pick a preset (Match Source - High Bitrate is a good start), then format, codec, frame size and bitrate. Use Media Encoder (Alt/Opt Shift M) for queues and several formats at once. "Use Maximum Render Quality" helps when scaling down large sources; "Use Previews" reuses preview files (only safe if previews were rendered at master quality). Check the colour output space matches the delivery (Rec.709 for most web).

## Extending Premiere

- UXP is Adobe's current plugin system for Premiere (arrived in version 25.6). Docs: https://developer.adobe.com/premiere-pro/uxp/
- CEP and ExtendScript are the older system; still working in version 26, but Adobe is moving to UXP.
- From Adobe's UXP reference (its docs repo, updated 15 Dec 2026): changes to a project are made inside `project.executeTransaction(...)`, which groups them into one undoable step, and `project.lockedAccess(...)` holds the project still while a script reads it. Both arrived in 25.6. This is why a well-built plugin's changes undo in one go, and why a sequence's tracks must be planned when it's made (there is no add-track action).

## Official documents

- Premiere help home: https://helpx.adobe.com/premiere/desktop/
- Default keyboard shortcuts: https://helpx.adobe.com/premiere/desktop/get-started/keyboard-shortcuts/default-keyboard-shortcuts.html
- Colour management options: https://helpx.adobe.com/premiere/desktop/correct-color/set-up-color-management/color-management-options.html
- How colour management works: https://helpx.adobe.com/premiere/desktop/correct-color/set-up-color-management/how-color-management-works.html
- UXP developer reference: https://developer.adobe.com/premiere-pro/uxp/

When a question goes deeper than this file, open the matching help page and read it before answering. Adobe moves pages often; search the help site for the feature name if a link has moved.
