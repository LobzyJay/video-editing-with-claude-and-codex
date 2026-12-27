#!/usr/bin/env python3
"""Find the beat grid of a music track so cuts can land on the beat.

Decodes the audio with ffmpeg, builds an onset envelope (spectral flux),
estimates the tempo by autocorrelation, picks the beat phase, and writes a
CSV of beats with their time and frame number at the film's frame rate.
Every fourth beat from the phase with the heaviest low end is marked as a
likely bar start. The grid is extended to the start and end of the track.

    python3 beat_grid.py music.wav --fps 25 --out beats.csv
    python3 beat_grid.py music.wav --fps 24 --bpm-min 70 --bpm-max 140

Needs ffmpeg on PATH and numpy. Check the result by ear or against the
waveform: tempo can come out at half or double the felt beat.
"""
import argparse
import csv
import shutil
import subprocess
import sys

import numpy as np

SR = 22050
HOP = 512
NFFT = 2048


def decode(path):
    p = subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", path,
         "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
        capture_output=True)
    if p.returncode != 0:
        sys.exit(f"ffmpeg could not decode {path}: {p.stderr.decode().strip()}")
    return np.frombuffer(p.stdout, dtype=np.float32)


def onset_envelope(y, low_hz=None):
    if len(y) < NFFT:
        sys.exit("audio too short")
    # centre each frame on its hop so frame i sits at i * HOP / SR seconds
    y = np.concatenate([np.zeros(NFFT // 2, np.float32), y, np.zeros(NFFT // 2, np.float32)])
    frames = 1 + (len(y) - NFFT) // HOP
    idx = np.arange(NFFT)[None, :] + HOP * np.arange(frames)[:, None]
    win = np.hanning(NFFT).astype(np.float32)
    mag = np.abs(np.fft.rfft(y[idx] * win, axis=1))
    if low_hz:
        mag = mag[:, : int(low_hz * NFFT / SR) + 1]
    logmag = np.log1p(100 * mag)
    flux = np.maximum(np.diff(logmag, axis=0), 0).sum(axis=1)
    flux = np.concatenate([[0.0], flux])
    # remove slow trend so quiet and loud sections weigh alike
    k = max(1, int(SR / HOP))
    trend = np.convolve(flux, np.ones(k) / k, mode="same")
    env = np.maximum(flux - trend, 0)
    return env / (env.max() or 1.0)


def tempo(env, bpm_min, bpm_max):
    fr = SR / HOP
    ac = np.correlate(env, env, mode="full")[len(env) - 1:]
    lags = np.arange(len(ac))
    lo, hi = int(fr * 60 / bpm_max), int(fr * 60 / bpm_min)
    hi = min(hi, len(ac) - 1)
    if lo >= hi:
        sys.exit("track too short for this tempo range")
    # weight toward 120 bpm, the usual perceptual centre, to settle octave errors
    bpm = 60 * fr / np.maximum(lags[lo:hi], 1)
    weight = np.exp(-0.5 * (np.log2(bpm / 120.0) / 0.9) ** 2)
    best = lo + int(np.argmax(ac[lo:hi] * weight))
    # refine the period with a parabola through the peak
    if 0 < best < len(ac) - 1:
        a, b, c = ac[best - 1], ac[best], ac[best + 1]
        denom = a - 2 * b + c
        shift = 0.5 * (a - c) / denom if denom else 0.0
    else:
        shift = 0.0
    period = best + shift
    return 60 * fr / period, period


def beat_track(env, period):
    """Dynamic programming beat tracker: reward onsets, punish tempo drift."""
    n = len(env)
    score = env.copy()
    back = np.full(n, -1)
    tight = 100.0
    lo, hi = int(round(period * 0.5)), int(round(period * 2))
    for i in range(n):
        start, end = max(0, i - hi), i - lo
        if end <= start:
            continue
        prev = np.arange(start, end)
        penalty = -tight * (np.log((i - prev) / period)) ** 2
        cand = score[prev] + penalty
        j = int(np.argmax(cand))
        if cand[j] > 0:
            score[i] += cand[j]
            back[i] = prev[j]
    # start from the best-scoring frame in the last beat period
    tail = max(0, n - int(period * 1.5))
    i = tail + int(np.argmax(score[tail:]))
    beats = []
    while i >= 0:
        beats.append(i)
        i = back[i]
    return np.array(beats[::-1])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("audio")
    ap.add_argument("--fps", type=float, default=25.0)
    ap.add_argument("--out", default="beats.csv")
    ap.add_argument("--bpm-min", type=float, default=60.0)
    ap.add_argument("--bpm-max", type=float, default=180.0)
    a = ap.parse_args()
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg not found on PATH")

    y = decode(a.audio)
    env = onset_envelope(y)
    bpm, period = tempo(env, a.bpm_min, a.bpm_max)
    beats = beat_track(env, period)
    # Bright off-beat hits (hi-hats, shakers) can pull the grid half a beat out.
    # The kick and bass usually mark the beat, so if the low end hits harder
    # half a beat later, shift the grid there.
    low = onset_envelope(y, low_hz=200)
    half = int(round(period / 2))
    on = low[beats].mean() if len(beats) else 0
    mids = beats + half
    mids = mids[mids < len(low)]
    off = low[mids].mean() if len(mids) else 0
    if off > on * 1.2:
        beats = mids
    # the tracker can miss the first or last beat; extend the grid to the edges
    head = []
    b = beats[0] - period if len(beats) else -1
    while b >= 0:
        head.append(int(round(b)))
        b -= period
    tail = []
    b = beats[-1] + period if len(beats) else len(env)
    while b < len(env) - 1:
        tail.append(int(round(b)))
        b += period
    beats = np.concatenate([head[::-1], beats, tail]).astype(int)
    # strength per beat: full-band and low-end onsets together, peak within one hop
    both = env / (env.max() or 1) + low / (low.max() or 1)
    peak = np.maximum.reduce([both, np.roll(both, 1), np.roll(both, -1)])
    times = beats * HOP / SR

    # bar starts: the phase of 4 whose beats carry the most onset energy
    lowpeak = np.maximum.reduce([low, np.roll(low, 1), np.roll(low, -1), np.roll(low, 2)])
    strength = [lowpeak[beats[p::4]].mean() for p in range(min(4, len(beats)))]
    bar_phase = int(np.argmax(strength)) if strength else 0

    with open(a.out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["beat", "time_s", "frame", "timecode", "strength", "bar_start"])
        for k, (b, t) in enumerate(zip(beats, times)):
            frame = int(round(t * a.fps))
            fps_i = int(round(a.fps))
            tc = "%02d:%02d:%02d:%02d" % (frame // (3600 * fps_i), (frame // (60 * fps_i)) % 60,
                                          (frame // fps_i) % 60, frame % fps_i)
            w.writerow([k + 1, f"{t:.3f}", frame, tc, f"{peak[b]:.2f}", "yes" if k % 4 == bar_phase else ""])
    gaps = np.diff(times)
    print(f"tempo about {bpm:.1f} bpm ({60 / bpm:.3f} s per beat, {a.fps * 60 / bpm:.2f} frames at {a.fps:g} fps)")
    print(f"{len(beats)} beats, first at {times[0]:.3f} s" if len(beats) else "no beats found")
    if len(gaps):
        print(f"beat spacing {gaps.min():.3f} to {gaps.max():.3f} s")
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
