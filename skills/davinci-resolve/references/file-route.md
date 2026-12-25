# Resolve file route (no setup)

## Import a cut from the timing table

1. Make the EDL: `python3 ../post-production/tools/timing_to_edl.py timing.csv --fps 25 -o cut.edl`
2. In Resolve: File > Import > Timeline, pick `cut.edl`.
3. Untick "Automatically import source clips into media pool" only if the clips are already there; otherwise point it at the footage folder.
4. Set the project frame rate to the film's rate before importing. Resolve locks the project timeline frame rate once timelines exist.

FCP 7 XML (`.xml`), FCPXML, AAF and OTIO import the same way and carry more tracks.

## Captions

File > Import > Subtitle, pick the `.srt`, drag it onto the timeline. Style it in the Inspector (Track style applies to every caption). Burn in on the Deliver page under Subtitle Settings > Export Subtitle > Burn into video.

## LUTs

Put `.cube` files in Resolve's LUT folder (Project Settings > Color Management > Open LUT Folder), then Update Lists. Apply on a node: right-click > LUT.

## Lua console snippets (works on Free)

Workspace > Console > Lua. These follow Resolve's documented scripting API but were not run against a live Resolve while writing this kit, so try them on a test project first. Read-only and safe to paste:

```lua
local resolve = Resolve()
local pm = resolve:GetProjectManager()
local proj = pm:GetCurrentProject()
local tl = proj:GetCurrentTimeline()
print(proj:GetName(), tl and tl:GetName(), proj:GetSetting("timelineFrameRate"))
for i = 1, proj:GetTimelineCount() do print(i, proj:GetTimelineByIndex(i):GetName()) end
```

Add markers from review notes (changes the timeline; save first):

```lua
local tl = Resolve():GetProjectManager():GetCurrentProject():GetCurrentTimeline()
-- frame offsets from the timeline start, at the timeline frame rate
tl:AddMarker(112, "Red", "FIX 1", "Logo too small", 1)
tl:AddMarker(300, "Red", "FIX 2", "Music dips here", 1)
```

## Render presets

On the Deliver page, start from the H.264 Master or YouTube preset, set resolution and frame rate to match the deliverables matrix, then Save as New Preset named for the job. Ask before pressing Render All.
