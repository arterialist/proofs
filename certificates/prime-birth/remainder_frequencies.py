#!/usr/bin/env python3
"""Compute a gap signal using remainder weights. No zeros or prime table as input.

See can-remainder-counts-reveal-the-zero-frequencies.md. NumPy and Numba.
"""
import csv
from math import exp, floor, log, pi
import sys

import numpy as np
from numba import njit


TWIN = 0.6601618158468695739278121100145557
EULER = 0.5772156649015328606065120900824024
OFFSET = EULER+log(2*pi)-1-(1+.5+1/3)-.75*log(5.)


@njit
def sieve(n):
    # The gap is 10*k. Its factors 2 and 5 have already been included.
    prime = np.ones(n+1, np.uint8)
    weight = np.ones(n+1)
    divisor = np.ones(n+1)
    for p in range(2, n+1):
        if not prime[p]:
            continue
        for j in range(p*p, n+1, p):
            prime[j] = 0
        if p == 2 or p == 5:
            for j in range(p, n+1, p):
                divisor[j] = 0.
            continue
        for j in range(p, n+1, p):
            weight[j] *= (p-1)/(p-2)
            divisor[j] /= p-2
        for j in range(p*p, n+1, p*p):
            divisor[j] = 0.
    return weight, divisor


@njit
def staircase(y):
    # Exact algebraic form for -2 sum_{j<=y} K(j/y).
    f = y-floor(y)
    a, b = 1-2*f, f*f-f
    return 1-1/y+a*b/(y*y)+2*b*b/(y*y*y)


@njit
def compare(x, data, div):
    # Use both a direct kernel and its divisor expansion. Compensate both sums.
    z = x/10
    first = second = e1 = e2 = 0.
    for j in range(1, 1+int(z)):
        t = j/z
        v = (-2*data[j]*(1-t)*(1-t)*(1-4*t))-e1
        a = first+v
        e1 = (a-first)-v
        first = a
        if div[j]:
            v = div[j]*staircase(z/j)-e2
            a = second+v
            e2 = (a-second)-v
            second = a
    return first*(8*TWIN/3), second*(8*TWIN/3)


def run():
    data, div = sieve(int(exp(18)/10))
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("log_x", "main", "direct", "by_divisors", "signal", "control",
                    "scaled_discrepancy"))
    largest = 0.
    for index in range(14*64+1):
        y = 4+index/64
        x = exp(y)
        main = y+OFFSET
        direct, check = compare(x, data, div)
        scale = exp(.75*y)
        value = scale*(check-main)
        control = 2.5*scale*(staircase(x/10)-1)
        err = scale*abs(direct-check)
        largest = max(largest, err)
        table.writerow((y, f"{main:.13f}", f"{direct:.13f}", f"{check:.13f}",
                        f"{value:.11f}", f"{control:.11f}", f"{err:.4e}"))
    print("largest scaled discrepancy", largest, file=sys.stderr)
    assert largest < .002


if __name__ == "__main__":
    run()
