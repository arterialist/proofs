#!/usr/bin/env python3
"""Validate the two shifted grids and compare with finite rational peak areas."""

import csv
import sys
from math import gcd
from pathlib import Path

import numpy as np
from prime_brightness import ORDERS, RADIUS, arcs, coefficients, sample
from scipy.fft import fft
from scipy.integrate import simpson
from zero_diffraction import von_mangoldt, window


def brute(x, r):
    weights, mask = von_mangoldt(x)
    # Rebuild prime weights by trial divisibility, without using the sieve.
    ref = []
    for n in range(x, 2 * x):
        p = next((d for d in range(2, int(n**0.5) + 1) if n % d == 0), n)
        assert mask[n - x] == (p == n)
        while n % p == 0:
            n //= p
        ref.append(np.log(p) if n == 1 else 0.0)
    np.testing.assert_allclose(weights, ref, atol=1e-15, rtol=1e-15)

    limit, pairs, _, _ = arcs(x)
    count = r * x
    indices = np.arange(count)
    weight = np.zeros(count)
    for q in range(1, limit + 1):
        for a in range(q):
            if gcd(a, q) > 1:
                continue
            distance = abs(
                ((indices * q - a * count + count * q // 2) % (count * q)) - count * q // 2
            )
            weight += 0.5 * (
                (distance <= r * q * RADIUS).astype(float) + (distance < r * q * RADIUS)
            )
    assert np.isclose(weight.mean(), pairs.shape[1] * 2 * RADIUS / x)
    err = 0.0
    for name in ("log", "split", "control"):
        c = coefficients(np.array(ref), name)
        signal = fft(c, n=count)
        y = abs(signal) ** 2 / x
        z = np.mean(y * weight * np.cos(4 * np.pi * indices / count))
        actual = [y.mean(), (weight * y).mean(), z, *(x**b * np.mean(y > x**b) for b in ORDERS)]
        two, predicted, _ = sample(c, x, pairs, r)
        err = max(
            err,
            abs(two - np.mean(y * np.cos(4 * np.pi * indices / count))),
            np.max(np.abs(predicted - actual)),
        )
    assert err < 1e-10
    print(
        "Largest difference from a full Fourier transform and literal arc masks",
        err,
        file=sys.stderr,
    )


def totient_list(high):
    # phi(q)^2 >= q/2. Unit L2 norm on a unit interval implies |g_hat| <= 1.
    last = int(2 * high * high) + 1
    live = np.ones(last + 1, bool)
    phi = np.arange(last + 1)
    for p in range(2, last + 1):
        if phi[p] == p:
            phi[p::p] -= phi[p::p] // p
            live[p * p :: p * p] = False
    live[0] = False
    return phi[live & (phi <= high)]


def peak_grid(kind, grid):
    # zero-pad the taper in u. Use a linear interpolation of the level
    # crossings of its Fourier power. Retain offsets up to 32 in either direction.
    n = 256
    c = window(1 + np.arange(n) / n, kind)
    transform = abs(fft(c, n=grid * n)[: 32 * grid + 1] / n) ** 2
    assert abs(2 * simpson(transform, dx=1 / grid) - 1) < 1e-10
    return transform


def area(y, grid, x, b):
    phi = totient_list(x ** ((1 - b) / 2))
    unique, multiplicity = np.unique(phi, return_counts=True)
    ans = 0.0
    for p, group in zip(unique, multiplicity):
        level = p * p * x ** (b - 1)
        use = y > level
        assert not use[-1]
        steps = (use[:-1] & use[1:]).sum()
        changes = np.flatnonzero(use[:-1] != use[1:])
        a, bm = y[changes], y[changes + 1]
        steps += float(np.sum((np.maximum(a, bm) - level) / abs(a - bm)))
        ans += p * group * steps
    return ans * (2 / grid) * x ** (b - 1)


def run():
    brute(8192, 16)
    grids = {(g, r): peak_grid(g, r) for g in ("log", "split") for r in (512, 1024)}
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(
        (
            "power",
            "window",
            "exponent",
            "tail",
            "finite_area",
            "model_grid_change",
            "tail_minus_model",
        )
    )
    with Path(__file__).with_name("prime_brightness.csv").open() as f:
        for row in csv.DictReader(f):
            if row["window"] == "control":
                continue
            kind = row["window"]
            x = 2 ** int(row["power"])
            for b in ORDERS:
                v = float(row["tail_" + str(b)])
                a1, a2 = [area(grids[kind, r], r, x, b) for r in (512, 1024)]
                table.writerow(
                    (row["power"], kind, b, v, *(f"{z:.10g}" for z in (a2, a2 - a1, v - a2)))
                )


if __name__ == "__main__":
    run()
