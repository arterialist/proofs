#!/usr/bin/env python3
"""Compute forecasts from continuous weights and congruence counts.

No measured product moment or zero data enter this calculation.
"""
from math import ceil, comb, exp, log, pi
import csv
import sys

import numpy as np
from scipy.signal import fftconvolve

from same_pitch import NORMAL, shape

CASES = [
    (2, 21, [(.26, .68), (.30, .73), (.34, .74), (.43, .73), (.50, .71)]),
    (3, 25, [(.18, .48), (.195, .495), (.23, .49), (.275, .49), (.325, .48)]),
    (4, 33, [(.155, .327), (.175, .331), (.19, .32), (.214, .33), (.24, .327)]),
]
C2 = 0.6601618158468695739


def series(count):
    """Return S(2),...,S(2*count) by sieving over odd primes."""
    weight = np.full(count, 2*C2)
    good = np.ones(count+1, bool)
    for p in range(3, count+1, 2):
        if good[p]:
            good[p*p::2*p] = False
            weight[p-1::p] *= (p-1)/(p-2)
    return weight


def kernel(x):
    # Product formula away from small integers. In their neighborhood
    # use the nonsingular Fourier expansion.
    result = np.sinc(x)
    near = (x <= 8.01) & (x >= .99) & (abs(x-np.rint(x)) < .01)
    z = x[near]
    sub = result[near]
    with np.errstate(divide="ignore"):
        for j in range(1, 9):
            result *= (j*j)/((j+x)*(j-x))
            sub += comb(16, 8+j)/comb(16, 8)*(np.sinc(z+j)+np.sinc(z-j))
    result[near] = sub
    return np.cos(3*pi*x)*result


def profile(resolution, cutoff, maximum):
    y = np.arange(-4*resolution, ceil(maximum*resolution)+1)/resolution
    count = ceil(exp(y[-1])*cutoff/2)
    even = np.arange(2, 2*count+1, 2, dtype=float)
    weights = series(count)
    odd_omitted = np.zeros(len(y))
    all_primes = np.zeros(len(y))
    for j, a in enumerate(y):
        n = int(exp(a)*cutoff/2)
        if n:
            v = kernel(even[:n]*exp(-a))
            odd_omitted[j] = -4*np.sum(v)
            all_primes[j] = -2*np.sum(v*weights[:n])
    return y, odd_omitted, all_primes


def forecasts(k, j, band, profiles, n):
    a, b = band
    lim = log(2**j/(2*pi))
    u = np.arange(n)/n
    w = shape(u, a, b)
    var = np.sum(u*w*w)/n
    conv = w
    for _ in range(k-1):
        conv = fftconvolve(conv, w)/n
    s = np.arange(len(conv))/n
    v = conv**2/(n*var**k)
    z = (s-1)*lim
    pos = np.maximum(z, 0)
    ramp = np.sum(pos*v)/lim
    tail = np.cumsum(v[::-1])[::-1]
    total = np.cumsum((z*v)[::-1])[::-1]
    r = (np.arange(2048)+.5)/2048
    shift = np.log1p(r)
    idx = np.ceil((1+shift/lim)*n).astype(int)
    adjust = np.mean(NORMAL*np.sin(pi*r)**16*(total[idx]-shift*tail[idx]))/lim
    y, parity, full = profiles
    assert y[-1] >= (k*b-1)*lim
    models = [np.sum(v*np.interp(z, y, curve, left=0, right=0))/lim
              for curve in (parity, full)]
    return np.array([ramp, adjust, *models])


def run():
    maximum = max((k*b-1)*log(2**j/(2*pi)) for k, j, bands in CASES for a, b in bands)
    coarse = profile(256, 32, maximum)
    fine = profile(512, 48, maximum)
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("k", "power", "lower", "upper", "limit", "adjusted",
                    "even_gaps", "all_congruences", "refinement"))
    for k, j, bands in CASES:
        for band in bands:
            first = forecasts(k, j, band, coarse, 2**15)
            second = forecasts(k, j, band, fine, 2**16)
            err = max(abs(first-second))
            assert err < 5e-6
            table.writerow((k, j, *band, *[f"{v:.10f}" for v in second], f"{err:.3e}"))


if __name__ == "__main__":
    run()
