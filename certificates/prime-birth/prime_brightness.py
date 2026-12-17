#!/usr/bin/env python3
"""Bright rational directions and the estimated tail of prime diffraction.

Use shifted Fourier grids to integrate one period with modest peak memory.
No zeta ordinates are used. The arithmetic weights include prime powers.
"""

import csv
import sys
from argparse import ArgumentParser
from math import gcd, log, pi

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.fft import fft
from scipy.integrate import quad
from zero_diffraction import von_mangoldt, window

RADIUS = 6
ORDERS = (0.56, 0.60, 0.65)


def arcs(x):
    qmax = int(np.sqrt(x) / log(x))
    assert 2 * RADIUS * qmax * qmax < x
    mu = [0] * (qmax + 1)
    mu[1] = 1
    pairs = []
    mass = 0.0
    two = 0.0
    for q in range(1, qmax + 1):
        for j in range(q + q, qmax + 1, q):
            mu[j] -= mu[q]
        reduced = [a for a in range(q) if gcd(a, q) == 1]
        pairs.extend((a, q) for a in reduced)
        if mu[q]:
            mass += 1 / len(reduced)
            two += (mu[q // 2] if q % 2 == 0 else mu[q]) / len(reduced) ** 2
    return qmax, np.array(pairs, dtype=np.int64).T, mass, two


def model(kind, x):
    nodes, weight = leggauss(128)
    u = 1.5 + nodes * 0.5
    w = window(u, kind) * weight * 0.5

    def at(t):
        return float(abs(w @ np.exp(-2j * pi * u * t)) ** 2)

    values = []
    for k in (0, 2):
        value, error = quad(
            lambda t, k=k: 2 * np.cos(2 * pi * k * t / x) * at(t),
            0,
            RADIUS,
            epsabs=2e-13,
            epsrel=2e-13,
        )
        assert error < 1e-11
        values.append(value)
    return values


def measure(power, x, pairs, k, r):
    """Average one shifted grid. Endpoints of rational intervals have weight 1/2."""
    a, q = pairs
    base, rest = np.divmod((x * r) * a - k * q, r * q)
    start = base[:, None] + np.arange(-RADIUS, RADIUS + 1)
    idx = start % x
    y = power[idx]
    y[:, 0] *= 0.5 * (rest == 0)
    y[:, -1] *= np.where(rest == 0, 0.5, 1.0)
    main = np.sum(y) / x
    coeff = np.sum(y * np.cos((4 * pi / x) * (idx + k / r))) / x
    return np.array(
        [
            np.mean(power),
            main,
            coeff,
            *(np.count_nonzero(power > x**b) * x ** (b - 1) for b in ORDERS),
        ]
    )


def sample(current, x, pairs, r):
    n = np.arange(x, dtype=float)
    amplitudes = current / np.sqrt(x)
    total = np.sum(amplitudes**2)
    pair_two = np.sum(amplitudes[2:] * amplitudes[:-2])
    sums = np.zeros((2, 3 + len(ORDERS)))
    for k in range(r // 2 + 1):
        # Since the coefficients are real the two opposite shifts have equal integrals.
        spectrum = np.empty(x, dtype=complex)
        spectrum.real = 0.0
        spectrum.imag = n * (-2 * pi * k / (r * x))
        np.exp(spectrum, out=spectrum)
        spectrum *= amplitudes
        spectrum = fft(spectrum, overwrite_x=True)
        intensity = np.abs(spectrum)
        del spectrum
        np.square(intensity, out=intensity)
        row = measure(intensity, x, pairs, k, r)
        del intensity
        weight = 1 if k in (0, r // 2) else 2
        sums[0] += weight * row
        if k % 2 == 0:
            sums[1] += 2 * weight * row
    sums /= r
    assert np.max(abs(sums[:, 0] - total)) < 1e-10
    return pair_two, sums[0], sums[0] - sums[1]


def coefficients(values, kind):
    x = len(values)
    data = values.copy()
    if kind == "control":
        np.random.default_rng(260617).shuffle(data[1::2])
        kind = "log"
    for start in range(0, x, 2**19):
        top = min(x, start + 2**19)
        data[start:top] *= window(1 + np.arange(start, top) / x, kind)
    return data


def run(powers, r):
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(
        (
            "power",
            "window",
            "samples_per_unit",
            "denominator",
            "arc_fraction",
            "power_total",
            "rational_power",
            "rational_fraction",
            "model_power",
            "relative_error",
            "actual_gap2",
            "rational_gap2",
            "model_gap2",
            "outside_gap2",
            *("tail_" + str(b) for b in ORDERS),
            "rational_grid_change",
            "gap2_grid_change",
            "max_tail_grid_change",
        )
    )
    for j in powers:
        x = 2**j
        qmax, pairs, mass, two = arcs(x)
        values, _ = von_mangoldt(x)
        for kind in ("log", "split", "control") if j == 24 else ("log", "split"):
            data = coefficients(values, kind)
            c, t, d = sample(data, x, pairs, r)
            total, m, u = t[:3]
            if kind != "control":
                power, h2 = model(kind, x)
                model_mass = power * mass
                rel = abs(m / model_mass - 1)
                coeff = h2 * two
            else:
                model_mass = rel = coeff = None
            rest = (
                2 * RADIUS * pairs.shape[1] / x,
                total,
                m,
                m / total,
                model_mass,
                rel,
                c,
                u,
                coeff,
                c - u,
                *t[3:],
                d[1],
                d[2],
                max(abs(d[3:])),
            )
            table.writerow((j, kind, r, qmax, *("" if v is None else f"{v:.10g}" for v in rest)))
            sys.stdout.flush()
        del data, values


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--powers", type=int, nargs="+", default=[18, 20, 22, 24])
    p.add_argument("--grid", type=int, default=16)
    args = p.parse_args()
    if not (0 < args.grid and args.grid % 4 == 0):
        p.error("choose a positive multiple of four")
    run(args.powers, args.grid)
