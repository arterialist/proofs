#!/usr/bin/env python3
"""Generate, pack and score the previously specified one-bit experiments.

Use Python 3.10+, NumPy and SciPy with assertions enabled. See
building-blocks/successor-and-division/a-test-using-one-bit-at-a-time.md.
"""

import argparse
import csv
from pathlib import Path
import sys

import numpy as np
from scipy.fft import irfft, rfft

import one_projection as projection
import read_bends as decoder

START = 20271217


def evaluate(label, seed, bits, table, first):
    raw = np.packbits(bits, bitorder="little").tobytes()
    rows = list(decoder.recover(raw))
    _, scores, direct, repeats = map(np.array, zip(*rows))
    # Separate numerical implementation with FFTs instead of XOR/popcount.
    if seed == START:
        signs = 2.*bits-1
        left = np.zeros_like(signs)
        left[:projection.J] = signs[:projection.J]
        length = projection.SIZE
        values = irfft(np.conj(rfft(left, length))*rfft(signs, length), length)
        correlations = values[projection.LAGS]/projection.J
        alt = (-np.sqrt(projection.STEPS)/np.log(projection.STEPS)*decoder.SCALE
               /projection.SPLINE*np.sin(np.pi*correlations/2))
        assert np.max(np.abs(alt-scores)) < 1e-10
    truth = projection.truth()
    if seed == START:
        for (n, v, a, b), c in zip(rows, truth):
            first.writerow([label, n, f"{v:.8f}", int(a), int(b), int(c)])
    for limit in projection.RANGES:
        errors = []
        for calls in (direct, repeats):
            fp = np.count_nonzero((calls & ~truth)[:limit-1])
            fn = np.count_nonzero((~calls & truth)[:limit-1])
            errors.extend((fp, fn))
        table.writerow([label, seed, limit, *errors])
    return raw


def generate(omega, seed):
    z, err = projection.synthesize(omega, seed)
    return np.diff(z, n=2) >= 0, err


def run(args, out):
    omega = projection.load(args.zeros)
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("input", "seed", "limit", "direct_fp", "direct_fn",
                    "repeats_fp", "repeats_fn"))
    first = csv.writer(out, lineterminator="\n")
    first.writerow(("input", "n", "score", "direct", "repeats", "prime"))
    worst = 0.
    for i in range(128):
        seed = START+i
        bits, err = generate(omega, seed)
        worst = max(err, worst)
        raw = evaluate("zeta", seed, bits, table, first)
        if i == 0:
            args.record.write_bytes(raw)
        rng = np.random.Generator(np.random.PCG64(seed+2*10**6))
        flips = rng.random(len(bits))
        for percent in (1, 5):
            corrupt = bits ^ (flips < percent/100)
            evaluate(f"flip{percent}", seed, corrupt, table, first)
        if i < 16:
            test, err = generate(projection.scrambled(omega, seed), seed)
            worst = max(err, worst)
            evaluate("control", seed, test, table, first)
        sys.stdout.flush()
    print("Largest synthesis discrepancy at test points:", worst, file=sys.stderr)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zeros", type=Path)
    parser.add_argument("--example", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True)
    args = parser.parse_args()
    with args.example.open("w", newline="") as out:
        run(args, out)
