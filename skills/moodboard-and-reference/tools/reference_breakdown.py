#!/usr/bin/env python3
"""Measure a reference video: cut times, shot lengths, contact sheet and palette.

Usage:
  python3 reference_breakdown.py reference.mp4 -o refs/R03
  python3 reference_breakdown.py film.mov -o refs/R07 --start 600 --minutes 10 --threshold 0.4

Writes cuts.csv, summary.txt, sheet.jpg and palette.png into the output folder.
Needs ffmpeg and ffprobe on PATH. Cut detection uses FFmpeg's scene score, so it
misses dissolves and can fire on flashes. Spot-check a few cuts.
"""
import argparse
import os
import re
import statistics
import subprocess
import sys


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(path):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height,r_frame_rate:format=duration",
             "-of", "default=nw=1", path])
    if r.returncode != 0:
        sys.exit(f"ffprobe failed: {r.stderr.strip()}")
    info = dict(line.split("=", 1) for line in r.stdout.strip().splitlines() if "=" in line)
    num, _, den = info.get("r_frame_rate", "0/1").partition("/")
    fps = float(num) / float(den or 1) if float(den or 1) else 0.0
    return int(info.get("width", 0)), int(info.get("height", 0)), fps, float(info.get("duration", 0) or 0)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("-o", "--out", required=True, help="output folder (created if missing)")
    ap.add_argument("--threshold", type=float, default=0.3, help="scene score for a cut, 0 to 1 (default 0.3)")
    ap.add_argument("--start", type=float, default=0.0, help="start at this many seconds")
    ap.add_argument("--minutes", type=float, default=0.0, help="analyse only this many minutes (0 = to the end)")
    ap.add_argument("--frames", type=int, default=24, help="frames on the contact sheet (default 24)")
    args = ap.parse_args()

    if not os.path.isfile(args.video):
        sys.exit(f"no such file: {args.video}")
    os.makedirs(args.out, exist_ok=True)
    w, h, fps, total = probe(args.video)
    span = total - args.start
    if args.minutes > 0:
        span = min(span, args.minutes * 60)
    if span <= 0:
        sys.exit("nothing to analyse: check --start against the file length")

    seek = ["-ss", f"{args.start:.3f}", "-t", f"{span:.3f}"]

    # Cuts: scene score on a small copy of each frame, which is much faster on big files.
    r = run(["ffmpeg", "-hide_banner", "-nostats", *seek, "-i", args.video, "-an",
             "-vf", f"scale=320:-2,select='gt(scene,{args.threshold})',showinfo",
             "-f", "null", "-"])
    cuts = [float(m) for m in re.findall(r"pts_time:([0-9.]+)", r.stderr)]
    bounds = [0.0] + [c for c in cuts if 0.0 < c < span] + [span]
    shots = [b - a for a, b in zip(bounds, bounds[1:]) if b - a > 0]

    with open(os.path.join(args.out, "cuts.csv"), "w", encoding="utf-8") as fh:
        fh.write("shot,start_s,end_s,length_s\n")
        for i, (a, b) in enumerate(zip(bounds, bounds[1:]), start=1):
            fh.write(f"{i},{args.start + a:.3f},{args.start + b:.3f},{b - a:.3f}\n")

    # Contact sheet: evenly spaced frames across the analysed span.
    cols = 6
    rows = max(1, -(-args.frames // cols))
    rate = args.frames / span
    run(["ffmpeg", "-hide_banner", "-v", "error", "-y", *seek, "-i", args.video,
         "-vf", f"fps={rate:.6f},scale=320:-2,tile={cols}x{rows}:padding=4:color=0x111111",
         "-frames:v", "1", os.path.join(args.out, "sheet.jpg")])

    # Palette: 8 main colours, drawn as a strip of swatches.
    pal = os.path.join(args.out, "_palette_raw.png")
    run(["ffmpeg", "-hide_banner", "-v", "error", "-y", *seek, "-i", args.video,
         "-vf", "fps=1,scale=160:-2,palettegen=max_colors=8:reserve_transparent=0:stats_mode=full",
         "-frames:v", "1", pal])
    if os.path.isfile(pal):
        run(["ffmpeg", "-hide_banner", "-v", "error", "-y", "-i", pal,
             "-vf", "scale=640:80:flags=neighbor", os.path.join(args.out, "palette.png")])
        os.remove(pal)

    mean = statistics.mean(shots)
    median = statistics.median(shots)
    lines = [
        f"file: {os.path.basename(args.video)}",
        f"frame: {w}x{h} at {fps:.3f} fps, file length {total:.2f} s",
        f"analysed: {span:.2f} s starting at {args.start:.2f} s, threshold {args.threshold}",
        f"cuts detected: {len(shots) - 1}",
        f"shots: {len(shots)}",
        f"average shot length: {mean:.2f} s",
        f"median shot length: {median:.2f} s",
        f"cuts per minute: {(len(shots) - 1) / (span / 60):.1f}",
        f"shortest shot: {min(shots):.2f} s, longest shot: {max(shots):.2f} s",
        "note: measured with FFmpeg's scene score; dissolves are missed and flashes can add false cuts",
    ]
    with open(os.path.join(args.out, "summary.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    print(f"wrote cuts.csv, summary.txt, sheet.jpg, palette.png to {args.out}")


if __name__ == "__main__":
    main()
