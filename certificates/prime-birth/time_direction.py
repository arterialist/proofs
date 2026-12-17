#!/usr/bin/env python3
"""Test a directed two-bin statistic on Fermi GBM TTE data.

Python 3.10+, standard library, no -O. See the prospective protocol in
building-blocks/successor-and-division/can-we-tell-which-way-the-recording-runs.md
"""

import argparse
from collections import Counter
import csv
from itertools import groupby
import math
from pathlib import Path
from random import Random
from struct import iter_unpack
import sys

import time_tag_readout as first
import paired_time_tags as second

THIRD_BASE = ("https://heasarc.gsfc.nasa.gov/FTP/fermi/data/gbm/bursts/"
              "2021/bn211211549/current/")
THIRD = {name: digest for digest, name in (line.split() for line in """
3ff6f9ca28e0f5718a1cc0ca3a2b5d8ff7e41611d729484bb9c61db1962dfb94  glg_tte_n1_bn211211549_v00.fit
65b401452c84c1d2caaf31b1f691fc1f02039d8d2ec60adb92b6478ed7aa933a  glg_tte_n2_bn211211549_v00.fit
3a51add428a3c0176a16b530d50c996709188cf62cd703ea3ebbb5afc9d43d5d  glg_tte_n5_bn211211549_v00.fit
""".strip().splitlines())}
FILES = (("170817529", first.BASE, first.DIGESTS),
         ("090510016", second.SECOND_BASE, second.SECOND),
         ("211211549", THIRD_BASE, THIRD))
WIDTHS = (2, 1, 4, 8, 16, 32, 64)
FRAME = 16384
LABELS = 128


def records(raw, burst):
    """Read the EVENTS part of these nine hash-checked files only."""
    assert raw[14400:14408] == b"XTENSION"
    spec = {}
    for i in range(14400, 20160, 80):
        card = raw[i:i+80].decode("ascii")
        if card.startswith("END "):
            break
        if card[8:10] == "= ":
            spec[card[:8].strip()] = card[10:].split("/")[0].strip().strip("'").strip()
    assert spec["EXTNAME"] == "EVENTS" and spec["OBJECT"] == "GRB"+burst
    assert spec["TTYPE1"] == "TIME" and spec["TUNIT1"] == "s"
    assert spec["TZERO1"] == spec["TRIGTIME"] and "TSCAL1" not in spec
    assert spec["TFORM1"] == "1D" and spec["TFORM2"] == "1I"
    assert spec["TTYPE2"] == "PHA" and int(spec["NAXIS1"]) == 10
    assert float(spec.get("TSCAL2", 1)) == 1 and float(spec.get("TZERO2", 0)) == 0
    n = int(spec["NAXIS2"])
    rows, largest = [], 0.
    for t, channel in iter_unpack(">dh", raw[20160:20160+10*n]):
        x = t * 500000
        tick = round(x)
        largest = max(largest, abs(tick-x))
        assert 0 <= channel < LABELS
        assert not rows or rows[-1][0] <= tick
        rows.append((tick, channel))
    assert len(rows) == n and largest < 0.1
    return rows, largest


def anonymize(rows, width, mapping, shuffle):
    """Discard within-bin order and the original category names.

    A count of m is represented by m copies of a (bin, category) pair.
    Rows must be chronological. Any control shuffle preserves frame counts.
    """
    bins = []
    rng = Random(211211549)
    for _, group in groupby(rows, lambda x: x[0]//FRAME):
        times, labels = zip(*group)
        if shuffle:
            labels = list(labels)
            rng.shuffle(labels)
        bins.extend(sorted((t//width, mapping[x]) for t, x in zip(times, labels)))
    return bins


def statistics(bins, span):
    """Both directions, all categories. Input lacks original tick and PHA."""
    occupied = {b for b, _ in bins}
    means = [[Counter() for _ in range(LABELS)] for _ in range(2)]
    counts = [[0]*LABELS for _ in range(2)]
    for _, group in groupby(bins, lambda x: x[0]//span):
        cats = Counter()
        k = [0, 0]
        n = 0
        for b, a in group:
            n += 1
            cats[a] += 1
            if b+1 in occupied:
                k[0] += 1
                counts[0][a] += 1
            if b-1 in occupied:
                k[1] += 1
                counts[1][a] += 1
        for j in range(2):
            if k[j]:
                for a, m in cats.items():
                    means[j][a][n] += k[j]*m
    results = []
    for j, sign in enumerate((1, -1)):
        for a, vals in enumerate(means[j]):
            mu = math.fsum(v/n for n, v in sorted(vals.items()))
            s = counts[j][a]
            d = mu if s == 0 else mu-s+s*math.log(s/mu) if s < mu else 0.
            results.append((d, sign, a, s, mu))
    return results


def decision(rows, mapping, width, shuffle, check_reverse):
    bins = anonymize(rows, width, mapping, shuffle)
    scores = statistics(bins, FRAME//width)
    if check_reverse:
        # Scores must swap direction exactly, including every losing one.
        backwards = [(-b-1, a) for b, a in reversed(bins)]
        rev = statistics(backwards, FRAME//width)
        assert sorted(scores) == sorted((d, -j, a, s, m) for d, j, a, s, m in rev)
    scores.sort(reverse=True)
    d, sign, a, s, mu = scores[0]
    tied = math.isclose(d, scores[1][0], rel_tol=1e-12, abs_tol=1e-12)
    original = mapping.index(a)
    info = {j: (obs, exp) for _, j, i, obs, exp in scores if i == mapping[127]}
    return (width, int(shuffle), original if not tied else -1, sign if not tied else 0,
            f"{d:.10f}", f"{scores[1][0]:.10f}", s, f"{mu:.10f}",
            info[1][0], f"{info[1][1]:.10f}", info[-1][0], f"{info[-1][1]:.10f}",
            int(not tied and original == 127 and sign == 1), int(d > math.log(76800)))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("--fetch", action="store_true")
    p.add_argument("--primary-only", action="store_true")
    args = p.parse_args()
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("burst", "detector", "events", "max_tick_rounding", "overflow_channel",
                    "ticks_per_bin", "shuffled", "winner", "direction", "score",
                    "next_score", "observed", "expected", "after_127", "expected_after",
                    "before_127", "expected_before", "correct", "over_threshold"))
    for burst, base, bundles in FILES:
        for name in bundles:
            raw = first.get_data(args.folder, name, args.fetch, base=base, digests=bundles)
            rows, rounding = records(raw, burst)
            key = (burst, name.split("_")[2], len(rows), f"{rounding:.9f}",
                   sum(c == 127 for _, c in rows))
            mapping = list(range(LABELS))
            Random(name).shuffle(mapping)
            for w in WIDTHS[:1] if args.primary_only else WIDTHS:
                table.writerow(key+decision(rows, mapping, w, False, w == 2))
                sys.stdout.flush()
            if not args.primary_only:
                table.writerow(key+decision(rows, mapping, 2, True, False))
                sys.stdout.flush()


if __name__ == "__main__":
    main()
