# CapCut, hand editing in depth

For editors driving CapCut desktop themselves, and for Claude recommending a technique. CapCut is closed source and publishes no reference manual like Resolve's or Premiere's. Its own documentation is a set of help articles and tutorials on capcut.com. This file separates what CapCut documents from what is inferred. Written in this kit's own words; menus and keys were checked against CapCut's own desktop tutorial (verified there on CapCut Desktop 9.9.0 for macOS, page dated 8 Dec 2026).

## Interface (documented)

Four zones: media and tools bin (top left: Media, Audio, Text, Captions, Effects, Transitions, Filters, Stickers), player (top centre), Inspector (top right, shows controls only after you click a clip), timeline (bottom). The Inspector resets when you click a different kind of item; if a slider disappears, click the clip again.

The timeline is built around a magnetic **Main Track**: overlays, text and captions stack above it, audio below. Main Track Magnet is on by default, so deleting a clip on the main track closes the gap.

## Project setup (documented)

- Imported media stays where it is by default. Put raw files in one project folder before importing, or CapCut shows Media Not Found when the folder moves.
- Set aspect ratio, frame rate (30 or 60) and resolution in Project Settings before cutting. Turn on Proxy there if 4K stutters.
- Update inside the app (Settings > Version > Check for updates). CapCut warns against uninstalling first, because local drafts can be lost.

## Shortcuts (documented, default Shortcut 1 map)

Windows shown; on Mac Cmd replaces Ctrl and Option replaces Alt.

| Action | Key |
|---|---|
| Play / pause, shuttle | Space, J / K / L |
| Step one frame / five frames | Left/Right, Shift Left/Right |
| Split clip / split all tracks | Ctrl B / Ctrl Shift B |
| Split mode / select mode | B / A |
| Ripple-trim left / right of playhead | Q / W |
| Delete and close gap | Ctrl Shift D |
| Main Track Magnet / Auto Snapping | P / N |
| Mute / extract audio / toggle linkage | M / Ctrl Shift S / ~ |
| Keyframe panel / add keyframe | Alt K / Shift Alt K |
| Previous / next keyframe | Alt J / Alt L |
| Add text / caption line break | Ctrl T / Ctrl Enter |
| Speed panel / rotate 90 / crop | Ctrl R / R / Ctrl Shift C |
| Nudge clip / move clip to another track | Alt Left/Right / Ctrl Up/Down |
| Zoom timeline / fit | Ctrl + / Ctrl -, Shift Z |
| Import / export | Ctrl I / Ctrl E |

Help > Shortcut (or the top bar's shortcut icon) shows and remaps them. Two traps CapCut itself points out: after B, every click splits until you press A; and Ctrl B does nothing while a text box has focus (press Esc first).

## Techniques

- **Ripple edits:** lock tracks you don't want shifted (padlock on the track header) before ripple deletes on the main track, or music and B-roll slide out of sync.
- **Keyframes:** click the diamond beside Position, Scale, Rotate, Opacity or Volume, move the playhead, change the value. Open the keyframe graph to ease moves, so zooms don't stop abruptly.
- **Ducking:** set a volume keyframe 2 to 3 frames before speech, drop the music 6 to 12 dB as speech starts, ramp back over about half a second in the pause. (This kit's own mix rule is about 7 dB under the voice.)
- **Captions:** Text or Captions > Auto captions. Import `.srt` or timed `.txt` through Captions. Keep "apply to all" on while fixing brand names. Export captions alone from Export by ticking caption export and unticking video.
- **Transcript editing:** Menu > Layout > Transcript-based editing; deleting words cuts video, audio and captions together.
- **Background removal:** Video > Remove BG, auto or chroma key, then refine edges with the brush.
- **Auto reframe:** Video > Basic > Auto reframe, pick the aspect, set stabilisation and camera speed. Duplicate the master first: CapCut notes auto reframe can crop out edges of wide shots and clears custom cutouts.
- **Speed:** the Speed panel has Normal (constant) and Curve (ramps). A frame-smoothing option exists for slow motion in current versions; inferred to be optical-flow style interpolation, since CapCut doesn't describe the method.

## Audio (documented)

- Record voiceover with the timeline's microphone button.
- Audio > Basic: Reduce noise; Enhance voice and Loudness normalization carry the Pro badge. Normalisation evens average loudness across clips; it can't repair audio clipped at 0 dBFS.
- Don't denoise sound effects or product sounds you want to keep; split them into their own clips first.

## Music licensing (documented, US terms updated 22 Jan 2026)

- **Sounds:** personal, non-commercial videos only.
- **Commercial Sounds:** commercial use only on CapCut, TikTok and TikTok for Business; other platforms (YouTube, Instagram, websites) need separate clearance.
- For client work, ads and monetised channels, bring your own licensed music.

## Free and Pro

The free tier covers multitrack cutting, keyframes, basic audio and watermark-free MP4 or MOV export when every asset used is free. Items with a Pro badge (some caption styles, filler-word removal, some audio tools, AI tools that use credits) need a subscription; credit-using AI tools ask before spending. Prices and credit counts change; check CapCut's site rather than quoting them.

## Export (documented)

- MP4 or MOV, H.264 or HEVC, up to 4K 60 fps on capable machines. Bitrate: Lower, Recommended, Higher or Customized (CBR or VBR in kbps).
- CapCut's own suggestions: YouTube 1080p at about 8 to 12 Mbps; 4K at 35 to 68 Mbps; TikTok and Reels at 1080x1920, Recommended or Higher.
- Audio alone (MP3, WAV, AAC, FLAC) and captions alone (SRT, TXT) can be exported from the same dialog.
- If 2K or 4K is missing, raise the project resolution and check the source clips (CapCut help article on missing 2K and 4K options).

## Under the hood: documented versus inferred

| Topic | Documented | Inferred |
|---|---|---|
| Project format | Drafts are folders on disk under the CapCut drafts directory | The JSON inside is undocumented; community tools reverse-engineered it, and it changes between versions |
| Colour | Adjust panel controls, filters, LUT support varies by version | No published colour pipeline or working colour space; assume Rec.709 display-referred processing, so grade log footage with a conversion LUT first |
| Scaling and interpolation | Not described | Unknown algorithms; check slow motion and heavy zooms at 200% |
| Encoding | Bitrate modes and codecs above | Hardware encoders are likely used where available; compare file sizes and quality rather than trusting the setting name |

## Official sources

- CapCut desktop tutorial (CapCut's own guide): https://www.capcut.com/resource/capcut-desktop-tutorial
- Export in 2K and 4K: https://www.capcut.com/help/export-videos-in-capcut
- Missing 2K or 4K export option: https://www.capcut.com/help/no-2k-or-4k-option-for-export
- Update CapCut on PC: https://www.capcut.com/help/update-capcut-pc-for-latest-version

Menus move between CapCut versions. If a step doesn't match, ask for a screenshot rather than guessing.
