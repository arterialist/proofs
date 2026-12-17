#!/usr/bin/env python3
"""Measure the sixth-moment sign change specified in the accompanying plan."""
import csv
from math import log, pi
import sys

import numpy as np
from scipy.signal import fftconvolve

from close_prime_products import primes, sample
from gap_forecast import NORMAL, profile, shape

BANDS = ((.25, .64), (.30, .72), (.33, .775), (.35, .77),
         (.40, .75), (.40, .85), (.48, .94), (.30, .97))


def profiles(band, n):
    u = np.arange(n)/n
    w = shape(u, *band)
    v = np.sum(u*w*w)/n
    c2 = fftconvolve(w, w)/n
    c3 = fftconvolve(c2, w)/n

    def corr(h):
        return fftconvolve(h, w[::-1])[n-1:]/n

    def extend(x):
        out = np.zeros_like(c3)
        out[:len(x)] = x
        return out

    c = extend(c2)
    return np.arange(len(c3))/n, np.array([
        c*c/v**2, c3**2/v**3,
        (c3**2-6*c*corr(c3)+9*extend(corr(c2))**2)/v**3
    ])/n


def forecasts(band, lim, models, n):
    y, _, curve = models
    t, terms = profiles(band, n)
    z = (t-1)*lim
    r = (np.arange(2048)+.5)/2048
    shifts = np.log1p(r)
    weight = NORMAL*np.sin(pi*r)**16/len(r)
    prefix = np.r_[0., np.cumsum(weight)]
    average = np.r_[0., np.cumsum(weight*shifts)]
    idx = np.searchsorted(shifts, z)
    adjust = (z*prefix[idx]-average[idx])/lim
    arithmetic = np.interp(z, y, curve, left=0)/lim
    kernels = [np.maximum(t-1, 0), adjust,
               np.where(z <= 6, arithmetic, adjust),
               np.where(z <= 7, arithmetic, adjust)]
    return np.array([np.sum(terms*k, axis=1) for k in kernels])


def measure(table, j, band, coarse, fine):
    height = 2**j
    lim = log(height/(2*pi))
    p = primes()
    omega = np.log(p)
    u = omega/lim
    keep = (u > band[0]) & (u < band[1])
    c = (u*shape(u, *band)/np.sqrt(p))[keep]
    c /= np.linalg.norm(c)
    omega = omega[keep]
    base, n0, e0 = sample(height, lim, omega, c, band, 1., sixth=True)
    refined, n1, e1 = sample(height, lim, omega, c, band, 1.4, sixth=True)
    assert n1 > n0
    grid = np.max(abs(base-refined))
    assert max(e0, e1, grid) < 1e-5
    r4, r6 = np.sum(c**4), np.sum(c**6)
    d2 = 2-r4-base[1]
    d3 = 6-9*r4+4*r6-base[2]
    z = d3-9*d2
    first = forecasts(band, lim, coarse, 2**15)
    second = forecasts(band, lim, fine, 2**16)
    err = np.max(abs(first-second))
    assert err < 1e-4
    out = []
    for d, raw, remainder in second[:3]:
        out.extend((d, 9*d+remainder, remainder, raw))
    switch = max(abs(second[2]-second[3]))
    table.writerow((j, *band, len(c), n0, n1,
                    *[f"{x:.10f}" for x in (*base, r4, r6, d2, d3, z, *out)],
                    *[f"{x:.3e}" for x in (max(e0, e1), grid, err, switch)]))
    print(j, band, round(z, 6), np.round(second[:, 2], 6), file=sys.stderr)
    sys.stdout.flush()


def run():
    coarse = profile(256, 32, 7)
    fine = profile(512, 48, 7)
    table = csv.writer(sys.stdout, lineterminator="\n")
    labels = [a+"_"+b for a in ("limit", "density", "gap")
              for b in ("D2", "D3", "Z", "raw")]
    table.writerow(("power", "lower", "upper", "primes", "sites", "refined",
                    "second", "fourth", "sixth", "r4", "r6", "D2", "D3", "Z",
                    *labels, "sample_error", "grid_error", "model_error", "switch_error"))
    for j in (18, 20, 22):
        for band in BANDS:
            measure(table, j, band, coarse, fine)


if __name__ == "__main__":
    run()
