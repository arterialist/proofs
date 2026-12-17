#!/usr/bin/env python3
"""Estimate energies and inner products from thresholded coherent diffraction.

Use the plan in can-an-on-off-detector-measure-wave-power.md.
Fields and data are synthetic. The finite area prediction uses the true
field, while the energy estimates get only hit counts and calibration.
"""

import csv
import sys
from math import gcd, log, pi, sqrt

import numpy as np
from check_brightness import totient_list
from scipy.fft import rfft
from scipy.integrate import simpson
from zero_diffraction import von_mangoldt

X = 2**21
HIGH = 2048
RATE = 8
LOW = [1.0, 0.2]


def raw_fields(z):
    a = np.array(
        [
            1 + z,
            0.42 + np.sin(4 * pi * z),
            0.2 + np.sin(8 * pi * z - 0.4) + 0.25 * np.cos(14 * pi * z),
        ]
    )
    return a * np.sin(pi * z) ** 10


def fields(z):
    reference = raw_fields(np.arange(1024) / 1024)
    scales = np.sqrt([0.04, 0.45, 2.7]) / np.sqrt(np.mean(reference**2, axis=1))
    return raw_fields(z) * scales[:, None]


def combinations():
    e = np.eye(3)
    for i in range(3):
        yield str(i + 1), e[i]
    for i in range(3):
        for j in range(i + 1, 3):
            for name, s in (("+", 1), ("-", -1)):
                yield f"{i + 1}{name}{j + 1}", (e[i] + s * e[j]) / sqrt(2)


def matrix(data):
    out = np.diag([data[str(j)] for j in (1, 2, 3)])
    for i in range(3):
        for j in range(i + 1, 3):
            out[j, i] = out[i, j] = (data[f"{i + 1}+{j + 1}"] - data[f"{i + 1}-{j + 1}"]) / 2
    return out


def masks(x):
    _, prime = von_mangoldt(x)
    first = np.flatnonzero(prime)
    rng = np.random.default_rng(260618)
    second = 2 * rng.choice(x // 2, len(first), replace=False) + 1
    return (first, np.sort(second))


def selected(x, r):
    """All requested reduced directions. Return full grid indices."""
    bound = 2 * sqrt(x / HIGH)
    pieces = []
    for q in range(1, int(2 * bound**2) + 1):
        if any(q % (p * p) == 0 for p in range(2, int(sqrt(q)) + 1)):
            continue
        residues = [a for a in range(q) if gcd(a, q) == 1]
        if len(residues) > bound:
            continue
        for a in residues:
            floor, rem = divmod(x * r * a, q)
            pieces.append(np.arange(floor - 14 * r + int(rem > 0), floor + 14 * r + 1))
    return np.unique(np.concatenate(pieces) % (r * x))


def predict(v, kappa, grid):
    n = 512
    z = np.arange(n) / n
    signal = (v @ fields(z)) * kappa / np.log(X * (1 + z))
    high = np.linalg.norm(signal) / sqrt(n) * sqrt(X / HIGH)
    phi = totient_list(high)
    y = abs(rfft(signal, n=grid * n)[: 32 * grid + 1] / n) ** 2
    assert abs(2 * simpson(y, dx=1 / grid) - np.mean(signal**2)) < 1e-10
    total = 0.0
    for p in set(phi):
        level = p * p * HIGH / X
        mask = y > level
        assert not mask[-1]
        j = np.flatnonzero(mask[:-1] != mask[1:])
        a, b = y[j], y[j + 1]
        width = (
            (mask[:-1] & mask[1:]).sum() + np.sum((np.maximum(a, b) - level) / abs(a - b))
        ) / grid
        total += 2 * p * np.count_nonzero(phi == p) * width
    return total / X


def scale(i, threshold):
    f = float(i)
    if threshold == "high":
        return 2 * HIGH * f
    if f == 0:
        return 0.0
    if f == 1:
        return float("inf")
    return -float(threshold) / log(f)


def score(vectors, mask, kind, v, kappa, read):
    n = RATE * X
    x = np.zeros(X)
    x[mask] = (v @ vectors) * kappa / sqrt(X)
    spectrum = rfft(x, n=n)
    power = np.abs(spectrum) ** 2
    del spectrum
    idx = np.minimum(read, n - read)
    for tau in ["high"] if kind == "prime" else ["high", *LOW]:
        threshold = HIGH if tau == "high" else tau * (kappa - 2)
        seen = power > threshold
        hits = 2 * int(seen.sum()) - int(seen[0]) - int(seen[-1])
        coarse = 2 * int(seen[::2].sum()) - int(seen[0]) - int(seen[-1])
        limited = int(seen[idx].sum())
        value = scale(hits / n, tau)
        delta = value - scale(2 * coarse / n, tau)
        sub = scale(limited / (n if kind == "prime" else len(read)), tau)
        yield kind, tau, threshold, hits, limited, value, sub, delta


def run():
    prime, random = masks(X)
    chosen = selected(X, RATE)
    control = np.random.default_rng(260619).choice(X * RATE, len(chosen), replace=False)
    kappa = X / len(prime)
    fields1, fields2 = fields(prime / X), fields(random / X)
    truth = fields(np.arange(4096) / 4096)
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(
        (
            "signal",
            "mask",
            "rule",
            "X",
            "open",
            "pixels",
            "selected",
            "threshold",
            "energy",
            "hits",
            "selected_hits",
            "estimate",
            "selected_estimate",
            "difference_from_coarser",
            "limit_fraction",
            "finite_fraction",
            "finite_grid_change",
        )
    )
    for label, v in combinations():
        energy = np.mean((v @ truth) ** 2)
        high, low = predict(v, kappa, 2048), predict(v, kappa, 1024)
        for a, b, name, read in (
            (fields1, prime, "prime", chosen),
            (fields2, random, "random", control),
        ):
            for kind, tau, t, h, s, val, sub, change in score(a, b, name, v, kappa, read):
                model = [energy / (2 * HIGH), high, high - low] if kind == "prime" else [None] * 3
                table.writerow(
                    (
                        label,
                        kind,
                        tau,
                        X,
                        len(prime),
                        X * RATE,
                        len(chosen),
                        f"{t:.11g}",
                        f"{energy:.11g}",
                        h,
                        s,
                        *("" if w is None else f"{w:.11g}" for w in [val, sub, change, *model]),
                    )
                )
        sys.stdout.flush()


if __name__ == "__main__":
    run()
