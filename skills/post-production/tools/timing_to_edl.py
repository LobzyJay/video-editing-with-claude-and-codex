#!/usr/bin/env python3
"""Turn a timing table (CSV) into a CMX3600 EDL for DaVinci Resolve or Premiere Pro.

Usage:
  python3 timing_to_edl.py timing.csv --fps 25 --title "MyAd v03" -o myad_v03.edl

CSV columns: event,reel,source_file,src_in,src_out,rec_in,track,note
Timecodes are HH:MM:SS:FF. rec_in may be empty: events are then placed back to back
from --start (default 00:00:00:00). Only rows on one video track (default V1) are written,
because a CMX3600 EDL holds one video track.
"""
import argparse
import csv
import sys


def tc_to_frames(tc, fps):
    parts = tc.strip().replace(";", ":").split(":")
    if len(parts) != 4:
        raise ValueError(f"bad timecode {tc!r}, expected HH:MM:SS:FF")
    h, m, s, f = (int(p) for p in parts)
    if f >= fps:
        raise ValueError(f"frame {f} too high for {fps} fps in {tc!r}")
    return ((h * 60 + m) * 60 + s) * fps + f


def frames_to_tc(n, fps):
    f = n % fps
    s = n // fps
    return f"{s // 3600:02d}:{s // 60 % 60:02d}:{s % 60:02d}:{f:02d}"


def reel_name(raw, source_file):
    name = (raw or source_file or "AX").strip()
    if "." in name and not raw:
        name = name.rsplit(".", 1)[0]
    clean = "".join(c for c in name if c.isalnum() or c == "_")
    return (clean or "AX")[:8].upper()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--fps", type=int, required=True, help="integer timebase, e.g. 24, 25, 30, 50")
    ap.add_argument("--title", default="TIMELINE")
    ap.add_argument("--track", default="V1", help="which track column value to export")
    ap.add_argument("--start", default="00:00:00:00", help="record start when rec_in is empty")
    ap.add_argument("-o", "--output", help="EDL path (default: print)")
    args = ap.parse_args()

    fps = args.fps
    out = [f"TITLE: {args.title}", "FCM: NON-DROP FRAME", ""]
    rec = tc_to_frames(args.start, fps)
    count = 0
    with open(args.csv, newline="", encoding="utf-8-sig") as fh:
        for row_no, row in enumerate(csv.DictReader(fh), start=2):
            track = (row.get("track") or "V1").strip().upper()
            if track != args.track.upper():
                continue
            try:
                s_in = tc_to_frames(row["src_in"], fps)
                s_out = tc_to_frames(row["src_out"], fps)
                if (row.get("rec_in") or "").strip():
                    rec = tc_to_frames(row["rec_in"], fps)
            except (KeyError, ValueError) as e:
                sys.exit(f"row {row_no}: {e}")
            if s_out <= s_in:
                sys.exit(f"row {row_no}: src_out must be after src_in")
            length = s_out - s_in
            count += 1
            reel = reel_name(row.get("reel"), row.get("source_file"))
            out.append(
                f"{count:03d}  {reel:<8} V     C        "
                f"{frames_to_tc(s_in, fps)} {frames_to_tc(s_out, fps)} "
                f"{frames_to_tc(rec, fps)} {frames_to_tc(rec + length, fps)}"
            )
            if (row.get("source_file") or "").strip():
                out.append(f"* FROM CLIP NAME: {row['source_file'].strip()}")
            if (row.get("note") or "").strip():
                out.append(f"* COMMENT: {row['note'].strip()}")
            out.append("")
            rec += length
    if count == 0:
        sys.exit(f"no rows on track {args.track}")
    text = "\n".join(out)
    if args.output:
        with open(args.output, "w", encoding="utf-8", newline="\r\n") as fh:
            fh.write(text + "\n")
        print(f"wrote {count} events, total {frames_to_tc(rec - tc_to_frames(args.start, fps), fps)}, to {args.output}")
    else:
        print(text)


if __name__ == "__main__":
    main()
