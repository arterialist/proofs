#!/usr/bin/env python3
"""Two lattice counts, plus the unrestricted singular series as a diagnostic.

Needs NumPy, Numba, and mpmath for real constants. No zero data are used.
"""
import csv
from math import exp, floor, fsum, log, pi, isqrt
import sys

import mpmath as mp
import numpy as np
from numba import njit

from remainder_frequencies import EULER, TWIN, staircase


@njit
def flags(n):
    # Mask 3 means square-free, 2 means cube-free only, 0 means neither.
    result = np.full(n+1, 3, np.uint8)
    j = 2
    while j*j <= n:
        for k in range(j*j, n+1, j*j):
            result[k] &= 2
        for k in range(j*j*j, n+1, j*j*j):
            result[k] = 0
        j += 1
    return result


@njit
def count(x, mask):
    a = b = erra = errb = 0.
    for c in range(1, int(x)+1):
        if mask[c]:
            val = staircase(x/c)/c
            if mask[c] == 3:
                v = val-erra
                h = a+v
                erra = (h-a)-v
                a = h
            v = val-errb
            h = b+v
            errb = (h-b)-v
            b = h
    return a, b


@njit
def odd_divisors(n):
    # b_c = 1/prod_{p|c}(p-2) for odd square-free c, otherwise zero.
    out = np.ones(n+1)
    out[::2] = 0.
    prime = np.ones(n+1, np.uint8)
    for p in range(3, n+1, 2):
        if prime[p]:
            for k in range(p*p, n+1, 2*p):
                prime[k] = 0
            for k in range(p, n+1, 2*p):
                out[k] /= p-2
            for k in range(p*p, n+1, 2*p*p):
                out[k] = 0.
    return out


@njit
def gaps(x, div):
    s = err = 0.
    for c in range(1, int(x/2)+1, 2):
        if div[c]:
            y = div[c]*staircase(x/(2*c))-err
            t = s+y
            err = (t-s)-y
            s = t
    return 2*TWIN*s


def direct(n, d):
    return sum(1 for c in range(1, n+1) if n % c == 0
               and all(c % (p**d) for p in range(2, isqrt(c)+1))
               for _ in range(n//c))


def verify():
    # Enumerate all admissible Hermite normal forms at small index.
    mask = flags(512)
    worst = 0.
    for d in (2, 3):
        values = [direct(n, d)/n for n in range(1, 513)]
        for x in (7., 33.25, 100., 256.75, 512.):
            ref = -2*fsum(values[n-1]*(1-n/x)**2*(1-4*n/x)
                          for n in range(1, floor(x)+1))
            worst = max(worst, abs(ref-count(x, mask)[d-2]))
    assert worst < 1e-10
    print("largest grid enumeration discrepancy", worst, file=sys.stderr)


def run():
    verify()
    base = EULER+log(2*pi)-1-(1+.5+1/3)
    with mp.workdps(35):
        z = [float(mp.zeta(d)) for d in (2, 3)]
        center = [base-float(d*mp.zeta(d, derivative=1)/mp.zeta(d)) for d in (2, 3)]
    axis = np.arange(4*64, 18*64+1)/64
    mask = flags(int(exp(18)))
    results = []
    for y in axis:
        x = exp(y)
        pair = count(x, mask)
        results.append([exp(y*(1-1/(2*d)))*(a*(s+1/x)-y-h)
                        for d, a, s, h in zip((2, 3), z, pair, center)])
    del mask
    div = odd_divisors(int(exp(18)/2))
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("log_x", "square", "cube", "all_gaps"))
    for y, pair in zip(axis, results):
        extra = exp(y*.75)*(gaps(exp(y), div)-y-base)
        table.writerow((y, *[f"{v:.11f}" for v in (*pair, extra)]))


if __name__ == "__main__":
    run()
