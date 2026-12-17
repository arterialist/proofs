#!/usr/bin/env python3
"""Predicted energy changes with particle losses and constrained mixture test.

See two-predictions-for-imperfect-counts.md. NumPy and Numba. All detector
response polynomials are computed with rational coefficients before conversion.
"""
from fractions import Fraction as Q
from itertools import combinations
import csv
import sys

import numpy as np

from changing_ring import B, COUNTS, positions, harmonics, calibrated, add_noise, inverse
from ring_reader import rng, baseline, reader, energy, first_modes, reflection

FIRST = int(COUNTS[0])+1
LAST = int(COUNTS[-1])+1
ORDER = 2*LAST
ONE = {0: Q(1)}


def add(a, b, sign=1):
    result = a.copy()
    for k, v in b.items():
        result[k] = result.get(k, 0)+sign*v
        if not result[k]:
            del result[k]
    return result


def mul(a, b):
    result = {}
    for i, x in a.items():
        for j, y in b.items():
            if i+j <= ORDER:
                result[i+j] = result.get(i+j, 0)+x*y
    return {k: v for k, v in result.items() if v}


def reciprocal(p):
    assert p[0] == 1
    result = ONE.copy()
    for j in range(1, ORDER+1):
        t = -sum(v*result[j-i] for i, v in p.items() if i and j-i in result)
        if t:
            result[j] = t
    return result


def response(q):
    """Formal Toeplitz determinant by symmetric elimination.

    Polynomial ring is Q[x]/x^(2*LAST+1). Every pivot has constant term 1.
    """
    q = Q(str(q))
    c = [Q(1)]
    for m in range(1, ORDER+1):
        c.append(-sum(c[-B:])/m)
    diagonals = []
    for d in range(LAST):
        poly = {2*l+d: q*c[l]*c[l+d] for l in range((ORDER-d)//2+1)
                if c[l]*c[l+d]}
        if d == 0:
            poly[0] += 1-q
        diagonals.append(poly)
    # Leading minors from the Levinson recursion for symmetric Toeplitz matrices.
    error = diagonals[0]
    coefs = [ONE]
    det = error
    columns = []
    for n in range(1, LAST):
        if n in COUNTS:
            assert all(j % 2 == 0 for j in det)
            columns.append([det.get(2*j, 0)-det.get(2*(j-1), 0)
                            for j in range(FIRST, LAST+1)])
        if n == LAST-1:
            break
        tail = {}
        for j in range(n):
            tail = add(tail, mul(coefs[j], diagonals[n-j]))
        k = mul(reciprocal(error), add({}, tail, -1))
        coefs = [ONE]+[add(coefs[j], mul(k, coefs[n-j]))
                        for j in range(1, n)]+[k]
        error = mul(error, add(ONE, mul(k, k), -1))
        det = mul(det, error)
    return np.asarray(columns, dtype=float).T


def triangular():
    p = baseline(B, LAST, 0.)
    a = np.zeros((len(COUNTS), len(COUNTS)))
    for i, m in enumerate(range(FIRST, LAST+1)):
        d = p[m-1]-p[m]
        a[i, i] = p[m]**2
        a[i, :i] = -2*p[m]*d+(m-COUNTS[:i]-2)*d*d
    return a


def fit_simplex(a, y):
    # Test the least squares solution on every nonempty face. Five candidates.
    best = np.inf
    result = None
    for size in range(1, len(COUNTS)+1):
        for face in combinations(range(len(COUNTS)), size):
            b = a[:, face]
            z = np.linalg.lstsq(b[:, :-1]-b[:, -1:], y-b[:, -1], rcond=None)[0]
            weights = np.r_[z, 1-np.sum(z)]
            if min(weights) < -1e-12:
                continue
            err = np.linalg.norm(b@weights-y)
            if err < best:
                best = err
                result = np.zeros(len(COUNTS))
                result[list(face)] = weights
    assert result is not None
    return result


def loss_trials(writer):
    design = triangular()
    no_loss = np.diff(baseline(B, LAST, 0.)[FIRST-1:])[:, None]-design
    assert np.max(abs(response(1.)-no_loss)) < 1e-12
    models = {q: response(q) for q in (.99, .95, .90)}
    print("checked lossless determinant against every candidate", file=sys.stderr)
    for i, n in enumerate(np.repeat(COUNTS, 4)):
        source = rng(310000+2*i)
        marks = rng(310001+2*i)
        blocks = {q: [] for q in models}
        for points in positions(source, n, 8192):
            traces = harmonics(points)
            v = marks.random(points.shape)
            for q, values in blocks.items():
                values.append(np.sum(traces*(v < q)[:, :, None], axis=1))
        for q, values in blocks.items():
            y = np.vstack(values)
            tests = reader(y, 0.)
            simpler = calibrated(y, q)
            e = energy(y, LAST)
            for (shots, original, _), by_power in zip(tests, simpler):
                if shots not in (512, 8192):
                    continue
                observed = np.diff(e[:shots, FIRST-1:].mean(axis=0))
                scores = np.linalg.norm(models[q]-observed[:, None], axis=0)
                predicted = COUNTS[np.argmin(scores)]
                response_error = scores[n-COUNTS[0]]/np.sqrt(len(observed))
                writer.writerow(("loss", i, n, shots, q, original, by_power, predicted,
                                 f"{response_error:.9f}", "", "", "", ""))
        sys.stdout.flush()


def mixture_trials(writer):
    design = triangular()
    weights = rng(318000)
    size = 65536
    for i in range(12):
        target = weights.dirichlet(np.full(len(COUNTS), 1. if i < 6 else .3))
        labels, src, noise = [rng(320000+3*i+j) for j in range(3)]
        counts = labels.choice(COUNTS, size, p=target)
        clean = np.zeros((size, B), complex)
        for n in COUNTS:
            rows = np.flatnonzero(counts == n)
            if len(rows):
                clean[rows] = first_modes(reflection(src, n, len(rows)), B)
        for sigma, y in ((0., clean), (.20, add_noise(clean, noise))):
            raw = inverse(y, sigma)
            # The raw triangular solution solves design @ raw = observed.
            constrained = fit_simplex(design, design @ raw)
            for n, t, x, z in zip(COUNTS, target, raw, constrained):
                writer.writerow(("mixture", i, n, size, "", "", "", "", "",
                                 sigma, f"{t:.10f}", f"{x:.10f}", f"{z:.10f}"))
        sys.stdout.flush()


def run():
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("case", "id", "N", "shots", "detection", "original", "by_power",
                    "by_model", "response_rmse", "noise", "probability", "raw", "constrained"))
    loss_trials(table)
    mixture_trials(table)


if __name__ == "__main__":
    run()
