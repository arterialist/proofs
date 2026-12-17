#!/usr/bin/env python3
"""Paired comparison specified in when-the-echo-falls-between-samples.md.

Use Python 3.10+, NumPy and SciPy with assertions enabled. Arithmetic
labels are created separately and used only after the scores/decisions.
"""

import argparse
import csv
from math import asin, log, pi
from pathlib import Path
import sys

import numpy as np
from scipy.fft import irfft, rfft

import one_projection as base
import read_bends

SEED = 20281217
H = base.H
J = base.J
LIMIT = base.RANGES[-1]
LEFT = np.floor(base.DELAYS).astype(int)
LAGS = np.array([LEFT, LEFT+1])
U = np.abs(base.DELAYS-LAGS)
P = 2/3-U**2+U**3/2
FACTOR = np.sqrt(base.STEPS)/np.log(base.STEPS)
R = 2/pi*asin(1/4)
Q = 2*R/(1+2*R**2)
W = P-Q*P[::-1]
HARD = (base.STEPS >= 129) & (base.OFFSET >= .4)
OTHER = (base.STEPS >= 129) & ~HARD


def measurements(bits):
    signs = np.where(bits, 1., -1.)
    left = np.zeros_like(signs)
    left[:J] = signs[:J]
    b = rfft(signs, base.SIZE)
    fixed = irfft(np.conj(rfft(left, base.SIZE))*b, base.SIZE)[LAGS]
    # The full-overlap version needs zero padding to avoid circular wraparound.
    c = rfft(signs, 2*base.SIZE)
    full = irfft(np.conj(c)*c, 2*base.SIZE)[LAGS]
    assert np.max(np.abs(fixed-np.rint(fixed))) < 1e-7
    assert np.max(np.abs(full-np.rint(full))) < 1e-7
    z = -read_bends.SCALE*np.sin(pi/2*np.rint(fixed)/J)
    extra = -read_bends.SCALE*np.sin(pi/2*np.rint(full)/(len(signs)-LAGS))
    t = LAGS*H
    extra += H*(np.exp(t/2)-np.exp(-t/2)/np.expm1(2*t))
    return {"A": FACTOR*np.where(U[0] <= .5, z[0]/P[0], z[1]/P[1]),
            "B": FACTOR*np.sum(z*P, axis=0)/np.sum(P**2, axis=0),
            "C": FACTOR*np.sum(z*W, axis=0)/np.sum(P*W, axis=0),
            "D": FACTOR*np.sum(extra*W, axis=0)/np.sum(P*W, axis=0)}


def verify(bits, estimates):
    raw = np.packbits(bits, bitorder="little").tobytes()
    x = np.array([row[1] for row in read_bends.recover(raw)])
    assert np.max(np.abs(x-estimates["A"])) < 1e-10
    # Check full-overlap calculation by directly counting unlike signs.
    for j in (0, 6, 107, 265, 510, 870, 1022):
        answers = []
        for k in LAGS[:, j]:
            diff = np.count_nonzero(bits[:-k] != bits[k:])
            val = -read_bends.SCALE*np.sin(pi/2*(1-2*diff/(len(bits)-k)))
            val += H*(np.exp(k*H/2)-np.exp(-k*H/2)/np.expm1(2*k*H))
            answers.append(val)
        check = FACTOR[j]*(W[:, j]@answers)/(W[:, j]@P[:, j])
        assert abs(check-estimates["D"][j]) < 1e-10


def targets():
    primes = base.truth()
    x = np.zeros(LIMIT-1)
    for p in base.STEPS[primes]:
        q = int(p)
        while q <= LIMIT:
            x[q-2] = log(p)/log(q)
            q *= int(p)
    return x, primes


def run(path, out):
    omega = base.load(path)
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(["seed", "method", "hard_sse", "other_sse", "sse109"]
                   + [f"{test}_{limit}" for limit in base.RANGES
                      for test in ("direct_fp", "direct_fn", "repeats_fp", "repeats_fn")])
    example = csv.writer(out, lineterminator="\n")
    example.writerow(("n", "offset", "A", "B", "C", "D", "target"))
    print("Grid groups:", HARD.sum(), OTHER.sum(), file=sys.stderr)
    for i in range(256):
        seed = SEED+i
        z, _ = base.synthesize(omega, seed)
        bits = np.diff(z, n=2) >= 0
        estimates = measurements(bits)
        calls = {method: base.decisions(x) for method, x in estimates.items()}
        if i % 32 == 0:
            verify(bits, estimates)
        truth, primes = targets()
        if not i:
            for j, n in enumerate(base.STEPS):
                data = [base.OFFSET[j], *(a[j] for a in estimates.values()), truth[j]]
                example.writerow([n, *(f"{a:.8f}" for a in data)])
        for method, score in estimates.items():
            sse = (score-truth)**2
            values = (sse[HARD].sum(), sse[OTHER].sum(), sse[107])
            errors = []
            for limit in base.RANGES:
                for called in calls[method]:
                    fp = np.count_nonzero((called & ~primes)[:limit-1])
                    fn = np.count_nonzero((~called & primes)[:limit-1])
                    errors.extend([fp, fn])
            table.writerow([seed, method, *(f"{v:.10f}" for v in values), *errors])
        sys.stdout.flush()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zeros", type=Path)
    parser.add_argument("--example", type=Path, required=True)
    args = parser.parse_args()
    with args.example.open("w", newline="") as out:
        run(args.zeros, out)
