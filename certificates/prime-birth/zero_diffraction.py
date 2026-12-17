#!/usr/bin/env python3
"""Recover a whole period of diffraction and 64 weighted pair counts.

The zero-side computation only uses X, the window shape and Odlyzko's zeros1.gz.
The scoring path separately sieves the integers. No zero data are redistributed.
"""

import csv
import sys
from argparse import ArgumentParser
from math import log, pi
from pathlib import Path

import numpy as np
from one_projection import load, scrambled
from scipy.fft import fft
from scipy.integrate import quad


def raw(u, kind):
    if kind == "log":
        return np.sin(pi * np.log2(u)) ** 8
    if kind == "split":
        return np.sin(pi * (u - 1)) ** 8 * np.cos(6 * pi * (u - 1))
    raise ValueError("unknown window")


def norm(kind):
    area, error = quad(lambda u: raw(u, kind) ** 2, 1, 2, epsabs=1e-14, epsrel=1e-13)
    assert error < 1e-12
    return float(np.sqrt(area))


def window(u, kind):
    return raw(u, kind) / norm(kind)


def uniform(angles, weights, count):
    """Sum weights * exp(i k angle) for k=0,..,count-1.

    Round the phase increment to a Fourier bin, center the remaining
    drift in the requested range and use its degree-17 Taylor polynomial.
    """
    length = 2 * count
    half = (count - 1) / 2
    slots = np.rint(angles * (length / (2 * pi))).astype(np.int64)
    drift = (angles - (2 * pi / length) * slots) * half
    assert np.max(np.abs(drift)) < pi / 4
    bins = (-slots) % length
    coeff = weights * np.exp(1j * drift)
    x = np.arange(count) / half - 1
    value = np.zeros(count, dtype=complex)
    power = np.ones(count)
    for j in range(18):
        group = np.bincount(bins, coeff.real, minlength=length) + 1j * np.bincount(
            bins, coeff.imag, minlength=length
        )
        value += power * fft(group)[:count]
        power *= x
        coeff *= drift * (1j / (j + 1))
    return value


def zero_signal(x, ordinates, grid, oversampling, direct=False):
    """Evaluate Z_X(1+k/(X*oversampling)) in the plan."""
    gamma = ordinates[(ordinates >= pi * x) & (ordinates <= 10 * pi * x)]
    m = grid * x
    dz = log(2) / m
    z = np.arange(m) * dz
    u = np.exp(z)
    a = uniform(gamma * dz, np.exp(1j * log(x) * gamma), m)
    amp = -dz * np.sqrt(u) * window(u, "log") * a
    result = uniform(-2 * pi / oversampling * u, amp * np.exp(-2j * pi * x * u), oversampling * x)
    err = []
    if direct:
        for i in (0, 17, m // 5, m // 2, m - 1):
            err.append(abs(np.exp(1j * gamma * (log(x) + z[i])).sum() - a[i]))
        for j in (0, 13, x, oversampling * x - 1):
            sample = (amp * np.exp(-2j * pi * (x + j / oversampling) * u)).sum()
            err.append(abs(sample - result[j]))
    return result, len(gamma), max(err, default=0.0)


def von_mangoldt(x):
    """Lambda(x),...,Lambda(2*x-1)."""
    limit = 2 * x
    sieve = np.ones(limit, dtype=bool)
    sieve[:2] = False
    for d in range(2, int(np.sqrt(limit - 1)) + 1):
        if sieve[d]:
            sieve[d * d :: d] = False
    values = np.zeros(x)
    p = np.flatnonzero(sieve[x:])
    values[p] = np.log(x + p)
    for base in np.flatnonzero(sieve[: int(np.sqrt(limit - 1)) + 1]):
        n = int(base) ** 2
        while n < limit:
            if n >= x:
                values[n - x] = log(base)
            n *= int(base)
    return values, sieve[x:].copy()


def check(x, estimate, oversampling):
    c, prime = von_mangoldt(x)
    c *= window(1 + np.arange(x) / x, "log") / np.sqrt(x)
    exact = fft(c, n=x * oversampling) * np.exp(
        -2j * pi * np.arange(x * oversampling) / oversampling
    )
    diff = estimate - exact
    freq = fft(np.abs(estimate) ** 2, norm="forward")
    target = np.array([np.sum(c[:-k] * c[k:]) for k in range(1, 65)])
    p = c * prime
    return [
        np.max(np.abs(diff)),
        np.sqrt(np.mean(np.abs(diff) ** 2)),
        np.max(np.abs(freq[1:65] - target)),
        freq[2].real,
        target[1],
        np.sum(p[:-2] * p[2:]),
        freq[0].real,
        np.sum(c * c),
    ]


def run(path):
    omega = load(path)
    assert omega[-1] > 2048 * 10 * pi
    control = scrambled(omega, 260617)
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(
        (
            "X",
            "input",
            "zeros",
            "bins",
            "max_amplitude_error",
            "rms_amplitude_error",
            "max_harmonic_error",
            "second_harmonic",
            "expected_with_powers",
            "primes_only",
            "power",
            "expected_power",
            "quadrature_change",
            "direct_check",
        )
    )
    oversampling = 8
    for x in (128, 256, 512, 1024, 2048):
        for name, ordinates in (("zeros", omega), ("scrambled", control)):
            coarse, count, _ = zero_signal(x, ordinates, 16, oversampling)
            estimate, _, err = zero_signal(x, ordinates, 32, oversampling, True)
            result = check(x, estimate, oversampling) + [np.max(np.abs(coarse - estimate)), err]
            table.writerow((x, name, count, len(estimate), *(f"{a:.10g}" for a in result)))
        sys.stdout.flush()


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("zeros", type=Path)
    run(parser.parse_args().zeros)
