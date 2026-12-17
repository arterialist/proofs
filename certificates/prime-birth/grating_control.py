#!/usr/bin/env python3
"""High threshold, equal numbers of openings, calibration with one reference field."""

import csv
import sys
from argparse import ArgumentParser
from math import sqrt
from pathlib import Path

import numpy as np
from binary_apertures import HIGH, RATE, X, combinations, fields, masks, matrix
from scipy.fft import rfft


def patterns():
    prime, random = masks(X)
    n = len(prime)
    assert n == 140336
    yield "prime", prime
    yield "random", random
    yield "spaced", np.arange(n, dtype=np.int64) * X // n
    for d in (128, 1024, 8192, 65536):
        period = X // d
        rng = np.random.default_rng(260620 + d)
        order = rng.permutation(period)
        columns, last = divmod(n, d)
        full = (np.arange(d)[:, None] * period + order[None, :columns]).ravel()
        partial = rng.choice(d, size=last, replace=False) * period + order[columns]
        yield "repeat_" + str(d), np.sort(np.r_[full, partial])
    live = np.ones(X, dtype=bool)
    for p in range(2, 252):
        if any(p % d == 0 for d in range(2, int(sqrt(p)) + 1)):
            continue
        live[-X % p :: p] = False
        if p in [31, 127, 251]:
            subset = np.random.default_rng(260620 + p).choice(
                np.flatnonzero(live), size=n, replace=False
            )
            yield "sift_" + str(p), np.sort(subset)


def intensities(mask, v):
    sample = np.zeros(X)
    sample[mask] = sqrt(X) * v / len(mask)
    power = np.abs(rfft(sample, n=RATE * X)) ** 2
    return power


def hits(y):
    hot = y > HIGH
    return 2 * int(hot.sum()) - int(hot[0]) - int(hot[-1])


def calibration(mask):
    template = np.sin(np.pi * mask / X) ** 10
    energy = np.mean(np.sin(np.pi * np.arange(1024) / 1024) ** 20)
    y = intensities(mask, template / sqrt(energy))
    levels = np.arange(-160, 65) / 16
    cut = HIGH * 2 ** (-levels)
    # Discard bins failing even the smallest threshold before sorting.
    bright = np.sort(y[y > cut[-1]])
    n = 2 * (len(bright) - np.searchsorted(bright, cut, side="right"))
    n -= (y[0] > cut).astype(int)
    n -= (y[-1] > cut).astype(int)
    assert np.all(np.diff(n) >= 0)
    assert n[160] == hits(y)
    bins, which, count = np.unique(n, return_inverse=True, return_counts=True)
    power = np.bincount(which, levels) / count
    return bins, power, n


def run(calibration_file):
    grid = fields(np.arange(4096) / 4096)
    reference = {k: np.mean((v @ grid) ** 2) for k, v in combinations()}
    m = matrix(reference)
    table = csv.writer(sys.stdout, lineterminator="\n")
    raw = {}
    with Path(__file__).with_name("binary_aperture_tests.csv").open() as f:
        for row in csv.DictReader(f):
            if row["rule"] == "high":
                raw[row["mask"], row["signal"]] = int(row["hits"])
    table.writerow(
        (
            "mask",
            "composites",
            "signal",
            "energy",
            "hits",
            "estimated",
            "calibrated",
            "outside_calibration",
        )
    )
    rows = []
    prime, _ = masks(X)
    prime_set = np.zeros(X, dtype=bool)
    prime_set[prime] = True
    for name, mask in patterns():
        assert len(mask) == len(prime) and np.all(np.diff(mask) > 0)
        assert mask[0] >= 0 and mask[-1] < X
        bad = len(mask) - np.count_nonzero(prime_set[mask])
        bins, levels, counts = calibration(mask)
        rows.append((name, *counts.tolist()))
        body = fields(mask / X)
        simple, cal = {}, {}
        for k, v in combinations():
            h = hits(intensities(mask, v @ body))
            if name in ("prime", "random"):
                assert h == raw.pop((name, k))
            simple[k] = 2 * HIGH * h / (RATE * X)
            cal[k] = 2 ** np.interp(h, bins, levels)
            table.writerow(
                (
                    name,
                    bad,
                    k,
                    f"{reference[k]:.11g}",
                    h,
                    f"{simple[k]:.11g}",
                    f"{cal[k]:.11g}",
                    int(h < bins[0] or h > bins[-1]),
                )
            )
        sys.stdout.flush()
        metrics = []
        for d in (simple, cal):
            metrics.append(
                [
                    float(np.median([abs(d[k] / reference[k] - 1) for k in d])),
                    np.linalg.norm(matrix(d) - m) / np.linalg.norm(m),
                ]
            )
        print(name, bad, np.round(np.ravel(metrics), 6), file=sys.stderr, flush=True)
    assert not raw
    with calibration_file.open("w") as f:
        tab = csv.writer(f, lineterminator="\n")
        tab.writerow(("log2_energy", *(row[0] for row in rows)))
        for index, row in enumerate(list(zip(*rows))[1:]):
            tab.writerow(((index - 160) / 16, *row))


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--calibration", type=Path, required=True)
    run(p.parse_args().calibration)
