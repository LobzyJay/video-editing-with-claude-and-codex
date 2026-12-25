# Faster and sharper

Marks: **[Ade]** from Ade's own jobs. **[Research]** from `sources.md`.

## Faster

- **Plan, then test small.** Render 2 seconds of the hardest shot before the whole film [Research, Ade].
- **Find cuts automatically.** PySceneDetect lists shot changes and saves a still per scene, which makes contact sheets and selects fast: `scenedetect -i in.mp4 detect-adaptive list-scenes save-images` [Research].
- **Talking heads:** Auto-Editor cuts silences with a margin (`auto-editor in.mp4 --margin 0.2sec`). Review every cut; it doesn't know a pause for effect [Research].
- **Proxies for building, originals for the final.** Build the edit on 1080p or 720p proxies, then relink to the originals for the master [Research, Ade].
- **One filtergraph, one encode** for trims, scaling, overlays and audio [Ade].
- **Render in chunks** in parallel only if memory allows. On a small cloud box run one heavy process at a time and stream frames [Ade].
- **Keep music on its own track** and each section as its own render, so a change only re-renders what changed [Ade].
- **Write the handoff once** when work splits across sessions (see `delivery-and-handoff.md`) [Ade].

## Sharper

- **Start from the sharpest source.** Camera originals or the original export, never a chat or WhatsApp copy. Re-encoding a soft copy can't add detail [Ade].
- **Reframe from 4K** rather than enlarging 1080p [Ade].
- **Scale with Lanczos and accurate rounding**: `scale=1080:1920:flags=lanczos+accurate_rnd+full_chroma_int` [Research, Ade].
- **Sharpen luminance only, small radius, clamped**, after stabilising and before graphics. A large radius makes halos on leaves and edges [Ade].
- **Denoise before sharpening.** Motion-compensated temporal denoise from neighbouring frames beats spatial denoise on skin [Ade].
- **Measure focus inside a face box**, normalised by contrast, before deciding a shot needs restoring [Ade].
- **Pick the sharpest frame** for any freeze (Laplacian variance on the subject) [Ade].
- **Masters at high bitrate** (about 40 Mbps at 1080p for web, ProRes for TV) and compress once, at the end, checked with SSIM [Ade].
