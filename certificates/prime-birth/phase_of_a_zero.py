#!/usr/bin/env python3
"""Direct stationary phase comparison. No quadrature or nonuniform FFT on the zero side."""

import csv
import sys
from argparse import ArgumentParser
from math import log, pi
from pathlib import Path

import numpy as np
from one_projection import load
from zero_diffraction import check, norm


def signals(x, omega, v):
    g0 = norm("log")
    out = np.zeros((2, len(v)), dtype=complex)
    k = pi / log(2)
    gamma = omega[(omega > 2 * pi * x) & (omega < 8 * pi * x)]
    phased = np.log(gamma / (2 * pi)) - 1
    for start in range(0, len(v), 16):
        w = v[start : start + 16, None]
        i, j = np.searchsorted(gamma, [2 * pi * x * w.min(), 4 * pi * x * w.max()])
        h = gamma[None, i:j]
        u = h / (2 * pi * x * w)
        t = k * np.log(np.clip(u, 1.0, 2.0))
        si = np.sin(t)
        envelope = si**8 / g0
        second = k**2 * (56 * si**6 - 64 * si**8) / g0
        phase = (phased[None, i:j] - np.log(w)) * h - pi / 4
        c = -np.exp(1j * phase) / np.sqrt(x * w)
        base = (c * envelope).sum(axis=1)
        correction = (c * (envelope / 24 - second / 2) / h).sum(axis=1)
        out[0, start : start + len(w)] = base
        out[1, start : start + len(w)] = base + 1j * correction
    return out


def run(path, grid):
    omega = load(path)
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(
        (
            "X",
            "terms",
            "samples",
            "max_amplitude_error",
            "rms_amplitude_error",
            "max_harmonic_error",
            "second_harmonic",
            "expected_with_powers",
            "primes_only",
            "power",
            "expected_power",
        )
    )
    for x in (128, 256, 512, 1024, 2048):
        v = 1 + np.arange(x * grid) / (x * grid)
        for j, s in enumerate(signals(x, omega, v), 1):
            row = check(x, s, grid)
            table.writerow((x, j, len(v), *(f"{a:.10g}" for a in row)))
        sys.stdout.flush()


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("zeros", type=Path)
    p.add_argument("--grid", type=int, default=4)
    options = p.parse_args()
    run(options.zeros, options.grid)
