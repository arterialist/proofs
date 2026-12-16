#!/usr/bin/env python3
"""Locate interiors and estimate the common height in the NIST AFM examples.

Supply a directory containing the six text files listed below. With --fetch,
obtain any missing files directly from the pinned NIST repository. Nothing in
the download is executed. The detector itself takes only one height profile.
"""
from pathlib import Path
import argparse
import csv
from hashlib import sha256
import sys
from urllib.request import urlopen

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.signal import find_peaks

BASE = ("https://raw.githubusercontent.com/usnistgov/AFM-Staircase/"
        "8be9b873a1235f2d37fc7234bd1d5c23a91b3eae/")
DIGESTS = {name: digest for digest, name in (line.split() for line in """
b24c927a0f60fb9290f446caeda50c8da64364a9f86b20c6033fe492e9a96e91  SiC_A_0005_Retrace.txt
8aef9bbb1edf070cbc0123114b1db6c88af3325fac6d1db24b59aa91c8437de7  SiC_A_0005_Trace.txt
c1f01aa223241b95b23fa18c04b8d031093219c38b4d962d6d7c77aed613d792  SiC_B_0013_Retrace.txt
b3593658edcb3b7ed1493bb477723913df0f238b64fcc155c5f78616f9924dbb  SiC_B_0013_Trace.txt
4486c3d6bd83ba72a9a5fcfe30c21980d6a1dd3ed0278cd33903fefc0043fb79  crossing_points_indices_saved_A_0005.txt
2faa3c7ad86825b037c189147dca4b89a9878af1c89890697f4c11e7273547c5  crossing_points_indices_saved_B_0013.txt
""".strip().splitlines())}


def read_data(directory, name, fetch=False):
    path = directory / name
    if not path.is_file() and fetch:
        directory.mkdir(parents=True, exist_ok=True)
        with urlopen(BASE + name, timeout=60) as response:
            raw = response.read()
        if sha256(raw).hexdigest() != DIGESTS[name]:
            raise ValueError(f"Download digest mismatch for {name}")
        with path.open("xb") as out:
            out.write(raw)
    if sha256(path.read_bytes()).hexdigest() != DIGESTS[name]:
        raise ValueError(f"File digest mismatch for {name}")
    return np.loadtxt(path)


def images(directory, example, fetch=False):
    """Follow NIST's documented input orientation and units for each instrument."""
    data = np.stack([read_data(directory, f"SiC_{example}_{side}.txt", fetch)
                     for side in ("Trace", "Retrace")])
    if data.shape != (2, 512, 512) or not np.all(np.isfinite(data)):
        raise ValueError("Invalid measurement array")
    return data.transpose(0, 2, 1)*1e9 if example == 'A_0005' else data


def estimate(profile, trim=.30, fixed=False):
    """Detect transitions solely from a profile and fit heights on the interiors."""
    x = np.arange(len(profile))
    trend = np.polynomial.Polynomial.fit(x, profile, 2)
    h = profile-trend(x)
    spectrum = abs(np.fft.rfft(h))
    k = 4 + np.argmax(spectrum[4:len(x)//10])

    def harmonic(cycles):
        return np.mean(h * np.exp(-2j*np.pi*cycles*x/len(x)))

    peak = minimize_scalar(lambda u: -abs(harmonic(u)),
                           bounds=(k-.5, k+.5), method='bounded')
    period = len(x)/peak.x
    d = np.diff(h)
    contrast = np.quantile(d, .95)+np.quantile(d, .05)-2*np.median(d)
    sign = 1 if contrast > 0 else -1
    sharp = sign*(d-np.median(d))
    peaks, _ = find_peaks(sharp, distance=.53*period,
                          height=.37*np.quantile(sharp, .977))
    if fixed:
        # An upward sawtooth reset has a positive sine fundamental.
        angle = np.angle(1j*sign*harmonic(peak.x))
        start = ((-angle/(2*np.pi))%1)*period
        e = np.arange(start, x[-1], period)
    else:
        e = peaks+.5
    if len(e) < 3:
        raise ValueError("No train of steps")
    edges = e.copy()
    if e[0] >= .55*period:
        e = np.r_[e[0]-period, e]
    if x[-1]-e[-1] >= .55*period:
        e = np.r_[e, e[-1]+period]
    groups = []
    for start, end in zip(e[:-1], e[1:]):
        pad = trim*(end-start)
        inside = x[(x >= start+pad) & (x <= end-pad)]
        if len(inside) < 3:
            raise ValueError("Too few interior pixels")
        groups.append(inside)
    slopes = [np.polyfit(g, h[g], 1)[0] for g in groups]
    level = sign*(h-np.mean(slopes)*x)
    heights = np.array([np.mean(level[g]) for g in groups])
    jump = np.polyfit(np.arange(len(groups)), heights, 1)[0]
    return jump, period, sign, edges, groups, heights


def score(profile, trim, fixed, marked, nominal):
    height, pitch, sign, edges, groups, levels = estimate(profile, trim, fixed)
    centers = np.array([v.mean() for v in groups])
    # The labelled intervals are disjoint. Count at most one hit per label.
    hit = ((marked[:, 0, None] <= centers) & (marked[:, 1, None] >= centers))
    hits = int(hit.any(axis=1).sum())
    variation = np.std(np.diff(levels))
    return (len(edges), len(groups), hits, sign, f"{pitch:.5f}", f"{height:.8f}",
            f"{100*abs(height/nominal-1):.5f}", f"{variation:.7f}")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory", type=Path)
    p.add_argument("--fetch", action="store_true")
    p.add_argument("--only", choices=("A", "B"))
    args = p.parse_args()
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("example", "input", "rule", "trim", "label_count", "edge_count",
                    "centers", "hits", "sign", "pitch_px", "height_nm", "abs_pct",
                    "sd_adjacent_nm"))
    for lab, nominal in (("A_0005", .75576), ("B_0013", 1.51151)):
        if args.only and args.only != lab[0]:
            continue
        pair = images(args.directory, lab, args.fetch).mean(axis=1)
        marks = read_data(args.directory, f"crossing_points_indices_saved_{lab}.txt",
                          args.fetch).reshape(-1, 2)
        if not (np.all(marks[:, 0] < marks[:, 1]) and
                np.all(marks[:-1, 1] < marks[1:, 0])):
            raise ValueError("Expected disjoint reference interiors")
        for source, v in zip(("Combined", "Trace", "Retrace"), (pair.mean(axis=0), *pair)):
            for rule in ("local", "regular"):
                for trim in (.30, .25, .35):
                    row = (lab, source, rule, f"{trim:.2f}", len(marks))
                    try:
                        result = score(v, trim, rule == "regular", marks, nominal)
                    except ValueError as error:
                        print(*row, error, file=sys.stderr)
                        result = ("FAIL",)*8
                    table.writerow(row + result)


if __name__ == "__main__":
    main()
