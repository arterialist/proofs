#!/usr/bin/env python3
"""A single random linear view of 100,000 rotations.

Run with assertions, NumPy and SciPy. Uses only Odlyzko's zeros1.gz.
The synthesis and the decoder do not access the scoring labels.
Plan: building-blocks/successor-and-division/a-test-of-one-random-view.md.
"""

import argparse
import csv
from gzip import decompress
from hashlib import sha256
from math import floor, isqrt, log
from pathlib import Path
import sys

import numpy as np
from scipy.fft import irfft, rfft

ODLYZKO = "0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0"
H = 1/8192
SIZE = 131072
J = floor(log(1/H)/H)
SEED = 20261217
RANGES = (128, 256, 512, 1024)
STEPS = np.arange(2, RANGES[-1]+1)
DELAYS = np.log(STEPS)/H
LAGS = np.rint(DELAYS).astype(int)
OFFSET = np.abs(LAGS-DELAYS)
SPLINE = 2/3-OFFSET**2+OFFSET**3/2
assert J+LAGS[-1]+2 <= SIZE


def load(path):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != ODLYZKO:
        raise ValueError("Supply the cited zeros1.gz file")
    omega = np.fromstring(decompress(raw).decode("ascii"), sep=" ")
    assert len(omega) == 100000 and omega[0] > 14 and omega[-1] < 74921
    return omega


def scrambled(omega, seed):
    lower = 128*np.floor(omega/128)
    rng = np.random.Generator(np.random.PCG64(seed+10**6))
    result = rng.uniform(np.maximum(lower, 14), np.minimum(lower+128, 74921))
    assert np.array_equal(128*np.floor(result/128), lower)
    return result


def synthesize(omega, seed):
    """Uniform time grid, arbitrary frequencies. FFT plus a local Taylor series."""
    rng = np.random.Generator(np.random.PCG64(seed))
    a = rng.standard_normal(len(omega))
    b = rng.standard_normal(len(omega))
    v = np.sqrt(2)*(a-1j*b)/omega**2
    length = 2*SIZE
    mid = (SIZE-1)/2
    k = np.rint(omega*H*length/(2*np.pi)).astype(int)
    delta = (omega*H-k*(2*np.pi/length))*mid
    assert np.max(np.abs(delta)) <= np.pi/4
    k %= length
    sign = np.where(k <= SIZE, 1, -1)
    index = np.minimum(k, length-k)
    positions = np.arange(SIZE)/mid-1
    # Each value is the real part of a Fourier sum. Fold negative bins and
    # use the real inverse FFT with its two endpoint weights adjusted.
    coeff = v*np.exp(1j*delta)
    z, power = np.zeros(SIZE), np.ones(SIZE)
    for j in range(17):
        bins = (np.bincount(index, coeff.real, minlength=SIZE+1)
                + 1j*np.bincount(index, sign*coeff.imag, minlength=SIZE+1))
        bins[[0, SIZE]] *= 2
        z += power*irfft(bins, n=length, norm="forward")[:SIZE]/2
        coeff *= (1j/(j+1))*delta
        power *= positions
    # Spot checks at endpoints and interior starts against the original sum.
    err = 0.
    for j in (0, 1, 19, SIZE//3, SIZE//2, J-1, SIZE-2, SIZE-1):
        direct = (v*np.exp((1j*j*H)*omega)).real.sum()
        err = max(err, abs(z[j]-direct))
    assert err < 2e-13
    return z, err


def statistics(z, direct=False):
    """Input contains only one sequence of scalar values on the fixed grid."""
    y = np.diff(z, n=2)/H
    left = np.zeros_like(y)
    left[:J] = y[:J]
    # All requested overlaps fit, so no wrapped terms occur in these entries.
    size = len(z)
    products = irfft(np.conj(rfft(left, size))*rfft(y, size), size)[LAGS]
    if direct:
        for k, value in zip(LAGS, products):
            check = np.sum(y[:J]*y[k:k+J])
            assert abs(value-check) < 1e-10
    return -np.sqrt(STEPS)*products/(J*H*SPLINE*np.log(STEPS))


def decisions(score):
    fresh = score > .75
    repeated = np.zeros(len(score), dtype=bool)
    marked = set()
    for i, v in enumerate(score):
        n = i+2
        if n not in marked and v > .5:
            repeated[i] = True
            j = n*n
            while j <= RANGES[-1]:
                marked.add(j)
                j *= n
    return fresh, repeated


def truth():
    def prime(n):
        return all(n % d for d in range(2, isqrt(n)+1))
    return np.array([prime(int(n)) for n in STEPS])


def score_run(key, z, table, example):
    label, seed, bits = key
    if bits:
        z = np.rint(z*2**bits)/2**bits
    v = statistics(z, direct=(seed == SEED and bits == 26))
    p, q = decisions(v)
    expected = truth()
    if seed == SEED and bits == 26:
        for n, value, a, b, c in zip(STEPS, v, p, q, expected):
            example.writerow([label, n, f"{value:.8f}", int(a), int(b), int(c)])
    for limit in RANGES:
        top = limit-1
        errors = []
        for guess in (p, q):
            fp = np.count_nonzero(guess[:top] & ~expected[:top])
            fn = np.count_nonzero(~guess[:top] & expected[:top])
            errors.extend((fp, fn))
        table.writerow([*key, limit, *errors])


def run(path, out):
    omega = load(path)
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("input", "seed", "fraction_bits_0_means_unrounded", "limit",
                    "direct_fp", "direct_fn", "repeats_fp", "repeats_fn"))
    example = csv.writer(out, lineterminator="\n")
    example.writerow(("input", "n", "score", "direct", "repeats", "prime"))
    check = 0.
    for trial in range(64):
        seed = SEED+trial
        z, err = synthesize(omega, seed)
        check = max(err, check)
        for bits in (26, 22, 18, 0):
            score_run(("zeta", seed, bits), z, table, example)
        if trial < 16:
            z, err = synthesize(scrambled(omega, seed), seed)
            check = max(err, check)
            score_run(("control", seed, 26), z, table, example)
        sys.stdout.flush()
    print("Largest synthesis discrepancy in spot checks:", check, file=sys.stderr)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zeros", type=Path)
    parser.add_argument("--example", required=True, type=Path)
    args = parser.parse_args()
    with args.example.open("w", newline="") as out:
        run(args.zeros, out)
