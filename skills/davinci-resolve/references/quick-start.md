# Resolve quick start (first edit in an hour)

For someone who has never opened Resolve. It follows the order Blackmagic's own free Beginner's Guide teaches (project, media, cut, edit, colour, sound, deliver), written in this kit's own words. When you want the full course, download that book (link at the end).

## 1. Make a project (2 minutes)

1. Open Resolve. The Project Manager appears. Click **New Project**, name it, open it.
2. Before importing anything: gear icon bottom right (Project Settings) > **Master Settings**. Set **Timeline resolution** and **Timeline frame rate** to match your footage or delivery (for example 1920x1080 at 25). Resolve locks the frame rate once you have timelines, so do this first.

## 2. Bring in footage (5 minutes)

1. Click **Media** at the bottom (Shift 2).
2. Find your footage folder in the browser at top left and drag the clips into the **Media Pool**. If Resolve asks to change the project frame rate to match, say yes only if that's the rate you want.
3. Right-click in the Media Pool > **New Bin** to make folders: Footage, Audio, Music, Graphics.

## 3. Rough assembly on the Cut page (15 minutes)

1. Click **Cut** (Shift 3). It's built for speed.
2. Double-click a clip to view it. Press **I** at the start of the good part and **O** at the end.
3. Press **F12** (Place on top) or drag it to the timeline. Repeat for each shot in order.
4. Tip from the community, consistent with the Beginner's Guide: the Cut page's Source Tape view shows every clip as one long tape, which is quick for picking selects.

## 4. Tidy on the Edit page (15 minutes)

1. Click **Edit** (Shift 4).
2. Learn five keys: **J K L** to play backwards, stop, forwards; **I / O** to mark; **B** for the blade (cut) tool and **A** to go back to the pointer; **Cmd/Ctrl B** to cut at the playhead.
3. Delete a clip and close the gap: select it and press **Shift Delete** (ripple delete). Plain **Delete** leaves a gap.
4. Trim: press **T** for trim mode and drag a cut point. Dragging the cut itself (roll) changes timing without changing length.
5. Music: drag the track onto an audio track below. Drag the line through the audio clip up or down to change its level.
6. Titles: open **Effects** (top left) > **Titles** > drag **Text+** above your video. Type in the Inspector (top right).

## 5. Simple colour (10 minutes)

1. Click **Color** (Shift 6).
2. Open the scopes (the waveform icon) so you aren't judging by eye alone.
3. In the **Primaries** wheels, use **Lift** for shadows, **Gamma** for midtones, **Gain** for highlights. Or start with the **Auto** button (the "A" icon) and adjust from there.
4. Make one clip right, then copy it to others: select the target clip, middle-click the graded one (or right-click > Apply Grade).

## 6. Check the sound (5 minutes)

On the Edit or Fairlight page, play the whole thing and watch the meters on the right. Voices should peak around -12 to -6 dB and never hit the top. For a measured loudness target, see the post-production skill.

## 7. Export (5 minutes)

1. Click **Deliver** (Shift 8).
2. Pick the **YouTube** or **H.264 Master** preset at top left.
3. Set the file name and location, then **Add to Render Queue**.
4. Click **Render All** on the right.

## Next steps

- Free official course: The Beginner's Guide to DaVinci Resolve 20, with lesson files: https://www.blackmagicdesign.com/products/davinciresolve/training
- More free official books on the same page: editing, colour, Fairlight audio and Fusion.
- Ask Claude: "Use the davinci-resolve skill. I'm editing by hand. How do I <task>?"
