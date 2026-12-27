#!/usr/bin/env python3
"""Measured QC for a finished video, so the agent can check its own export.

Runs ffprobe, black, freeze and silence detection, loudness, cut detection,
flash-frame and short-shot checks, and saves first/last frames, a contact
sheet, a phone-size strip and before/after pairs at every cut. Writes
<out>/qc_report.md and exits 1 if any hard check fails.

    python3 qc_check.py final.mp4 --out qc --expect-duration 15 --fps 24 \
        --size 1080x1920 --lufs -14

Needs ffmpeg and ffprobe on PATH. Python standard library only.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def probe(path):
    code, out, err = run([
        "ffprobe", "-v", "error", "-print_format", "json",
        "-show_format", "-show_streams", str(path)])
    if code != 0:
        sys.exit(f"ffprobe failed: {err.strip()}")
    return json.loads(out)


def count_frames(path):
    code, out, _ = run([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets",
        "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(path)])
    try:
        return int(out.strip().split(",")[0])
    except ValueError:
        return None


def ratio(s):
    if not s or s == "0/0":
        return None
    n, d = s.split("/")
    return float(n) / float(d) if float(d) else None


def filter_log(path, vf=None, af=None):
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path)]
    if vf:
        cmd += ["-vf", vf]
    else:
        cmd += ["-vn"]
    if af:
        cmd += ["-af", af]
    else:
        cmd += ["-an"]
    cmd += ["-f", "null", "-"]
    _, _, err = run(cmd)
    return err


def spans(log, key):
    """Collect start/end pairs from blackdetect, freezedetect or silencedetect logs."""
    out = []
    if key == "black":
        for m in re.finditer(r"black_start:([\d.]+) black_end:([\d.]+)", log):
            out.append((float(m.group(1)), float(m.group(2))))
        return out
    starts = [float(x) for x in re.findall(rf"{key}_start: ?([\d.]+)", log)]
    ends = [float(x) for x in re.findall(rf"{key}_end: ?([\d.]+)", log)]
    for i, s in enumerate(starts):
        out.append((s, ends[i] if i < len(ends) else None))
    return out


def loudness(path):
    log = filter_log(path, af="ebur128=peak=true")
    summary = log[log.rfind("Summary:"):] if "Summary:" in log else ""
    def grab(pat):
        m = re.search(pat, summary)
        return float(m.group(1)) if m else None
    return {
        "integrated": grab(r"I:\s+(-?[\d.]+) LUFS"),
        "lra": grab(r"LRA:\s+(-?[\d.]+) LU"),
        "true_peak": grab(r"Peak:\s+(-?[\d.]+) dBFS"),
    }


def cuts(path, threshold):
    log = filter_log(path, vf=f"select='gt(scene,{threshold})',showinfo")
    return [float(t) for t in re.findall(r"pts_time:([\d.]+)", log)]


def grab_frame(path, t, dest, width=None):
    vf = ["scale=%d:-2" % width] if width else []
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{max(t, 0):.4f}",
           "-i", str(path), "-frames:v", "1"]
    if vf:
        cmd += ["-vf", ",".join(vf)]
    cmd.append(str(dest))
    run(cmd)
    return Path(dest).exists()


def last_frame(path, dest):
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-sseof", "-0.5",
         "-i", str(path), "-update", "1", "-q:v", "2", str(dest)])
    return Path(dest).exists()


def contact_sheet(path, dest, duration, cols, rows, width):
    n = cols * rows
    step = max(duration / n, 0.04)
    vf = (f"fps=1/{step:.4f},scale={width}:-2,"
          f"drawtext=text='%{{pts\\:hms}}':x=6:y=6:fontsize=14:fontcolor=white:box=1:boxcolor=black@0.6,"
          f"tile={cols}x{rows}")
    code, _, err = run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(path),
                        "-vf", vf, "-frames:v", "1", str(dest)])
    if code != 0 or not Path(dest).exists():
        # drawtext needs a font build; fall back to a sheet without timecodes
        vf = f"fps=1/{step:.4f},scale={width}:-2,tile={cols}x{rows}"
        run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(path),
             "-vf", vf, "-frames:v", "1", str(dest)])
    return Path(dest).exists()


def cut_pair(path, t, fps, dest, width=480):
    before = max(t - 1.0 / fps, 0)
    a, b = Path(str(dest) + ".a.png"), Path(str(dest) + ".b.png")
    grab_frame(path, before, a, width)
    grab_frame(path, t + 0.5 / fps, b, width)
    if a.exists() and b.exists():
        run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(a), "-i", str(b),
             "-filter_complex", "hstack=inputs=2", str(dest)])
    for f in (a, b):
        f.unlink(missing_ok=True)
    return Path(dest).exists()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--out", default="qc")
    ap.add_argument("--expect-duration", type=float, help="seconds")
    ap.add_argument("--fps", type=float, help="expected frame rate")
    ap.add_argument("--size", help="expected WxH, e.g. 1080x1920")
    ap.add_argument("--lufs", type=float, help="target integrated loudness, e.g. -14")
    ap.add_argument("--lufs-tolerance", type=float, default=1.0)
    ap.add_argument("--max-true-peak", type=float, default=-1.0)
    ap.add_argument("--scene", type=float, default=0.3, help="cut detection threshold 0-1")
    ap.add_argument("--min-shot", type=float, default=0.5, help="flag shots shorter than this, seconds")
    ap.add_argument("--max-shot", type=float, default=0, help="flag shots longer than this, seconds (0 = off)")
    ap.add_argument("--max-pairs", type=int, default=40)
    a = ap.parse_args()

    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            sys.exit(f"{tool} not found on PATH")
    src = Path(a.video)
    if not src.exists():
        sys.exit(f"no such file: {src}")
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("cut_*.png"):
        old.unlink()

    info = probe(src)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    au = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    if not v:
        sys.exit("no video stream")
    duration = float(info["format"].get("duration", 0))
    fps = ratio(v.get("avg_frame_rate")) or ratio(v.get("r_frame_rate")) or 25.0
    frames = count_frames(src)

    fails, warns, notes = [], [], []

    # specs
    if a.expect_duration is not None:
        diff = abs(duration - a.expect_duration)
        (fails if diff > 1.5 / fps else notes).append(
            f"Duration {duration:.3f} s, expected {a.expect_duration:.3f} s (off by {diff:.3f} s)")
    if a.fps and abs(fps - a.fps) > 0.01:
        fails.append(f"Frame rate {fps:.3f}, expected {a.fps}")
    if a.size:
        w, h = (int(x) for x in a.size.lower().split("x"))
        if (v["width"], v["height"]) != (w, h):
            fails.append(f"Size {v['width']}x{v['height']}, expected {w}x{h}")
    if v.get("pix_fmt") not in ("yuv420p", "yuvj420p", None):
        warns.append(f"Pixel format {v.get('pix_fmt')}: many phones and players want yuv420p")
    if v.get("color_primaries") in (None, "unknown"):
        warns.append("No colour tags: tag BT.709 so players don't guess")

    # picture problems
    black = spans(filter_log(src, vf="blackdetect=d=0.08:pix_th=0.10"), "black")
    for s, e in black:
        where = "head" if s < 0.05 else ("tail" if e and e > duration - 0.1 else "middle")
        (warns if where != "middle" else fails).append(f"Black {s:.2f}-{e:.2f} s ({where})")
    freeze = spans(filter_log(src, vf="freezedetect=n=-60dB:d=0.5"), "freeze")
    for s, e in freeze:
        warns.append(f"Frozen picture {s:.2f}-{(e if e else duration):.2f} s: intended hold or a stuck frame?")

    # audio
    loud = {}
    if au:
        loud = loudness(src)
        silence = spans(filter_log(src, af="silencedetect=n=-50dB:d=0.4"), "silence")
        for s, e in silence:
            e = e if e is not None else duration
            if e - s > 0.4:
                warns.append(f"Silence {s:.2f}-{e:.2f} s: intended?")
        if a.lufs is not None and loud.get("integrated") is not None:
            if abs(loud["integrated"] - a.lufs) > a.lufs_tolerance:
                fails.append(f"Loudness {loud['integrated']} LUFS, target {a.lufs}")
        if loud.get("true_peak") is not None and loud["true_peak"] > a.max_true_peak:
            fails.append(f"True peak {loud['true_peak']} dBTP, limit {a.max_true_peak}")
    else:
        warns.append("No audio stream")

    # cuts, flash frames, shot lengths
    cut_times = cuts(src, a.scene)
    bounds = [0.0] + cut_times + [duration]
    shots = [(bounds[i], bounds[i + 1]) for i in range(len(bounds) - 1)]
    for s, e in shots:
        length = e - s
        nfr = round(length * fps)
        if nfr <= 2 and 0 < s < duration - 0.1:
            fails.append(f"Flash frame: {nfr} frame shot at {s:.3f} s")
        elif length < a.min_shot and 0 < s:
            warns.append(f"Short shot {length:.2f} s at {s:.2f} s")
        if a.max_shot and length > a.max_shot:
            warns.append(f"Long shot {length:.2f} s at {s:.2f} s: check where attention drifts")

    # images
    grab_frame(src, 0, out / "first_frame.png")
    last_frame(src, out / "last_frame.png")
    contact_sheet(src, out / "contact_sheet.png", duration, 6, 4, 320)
    contact_sheet(src, out / "phone_360.png", duration, 8, 1, 360 // 2)
    grab_frame(src, duration / 2, out / "mid_frame_360w.png", 360)
    pairs = 0
    for i, t in enumerate(cut_times[: a.max_pairs]):
        if cut_pair(src, t, fps, out / f"cut_{i + 1:02d}_{t:07.3f}s.png"):
            pairs += 1

    status = "FAIL" if fails else "PASS"
    lines = [
        f"# QC report: {src.name}",
        "",
        f"**Result: {status}** ({len(fails)} fail, {len(warns)} to look at)",
        "",
        "## Measured",
        "",
        "| Item | Value |",
        "|---|---|",
        f"| Duration | {duration:.3f} s |",
        f"| Frames | {frames if frames is not None else 'unknown'} |",
        f"| Frame rate | {fps:.3f} |",
        f"| Size | {v['width']}x{v['height']} |",
        f"| Video codec | {v.get('codec_name')} {v.get('pix_fmt')} |",
        f"| Colour | {v.get('color_primaries')}/{v.get('color_transfer')}/{v.get('color_space')} |",
        f"| Audio | {au.get('codec_name') + ' ' + str(au.get('sample_rate')) + ' Hz ' + str(au.get('channels')) + ' ch' if au else 'none'} |",
        f"| Loudness | {loud.get('integrated')} LUFS, LRA {loud.get('lra')} LU, true peak {loud.get('true_peak')} dBTP |",
        f"| Cuts found | {len(cut_times)} (scene threshold {a.scene}) |",
        "",
    ]
    if fails:
        lines += ["## Fail", ""] + [f"- {x}" for x in fails] + [""]
    if warns:
        lines += ["## Look at", ""] + [f"- {x}" for x in warns] + [""]
    if notes:
        lines += ["## Notes", ""] + [f"- {x}" for x in notes] + [""]
    lines += [
        "## Shots",
        "",
        "| # | Start | End | Length | Frames |",
        "|---|---|---|---|---|",
    ] + [f"| {i + 1} | {s:.3f} | {e:.3f} | {e - s:.3f} | {round((e - s) * fps)} |" for i, (s, e) in enumerate(shots)] + [
        "",
        "## Images to look at",
        "",
        "- `first_frame.png`, `last_frame.png`: intended first and last picture, no flash or black unless asked",
        "- `contact_sheet.png`: the whole film in 24 stills with timecodes",
        "- `phone_360.png`, `mid_frame_360w.png`: phone size; text and subject must still read",
        f"- `cut_NN_*.png`: {pairs} before/after pairs, one per cut; check eyeline, light, direction and jumps",
        "",
        "Not checked by this tool: how it sounds, whether the story works, spelling of on-screen text. "
        "Read frames for text and re-transcribe the audio (see `references/self-review.md`).",
    ]
    (out / "qc_report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:4]))
    print(f"report: {out / 'qc_report.md'}")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
