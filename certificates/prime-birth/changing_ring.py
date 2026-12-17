#!/usr/bin/env python3
"""Second source, missed detections, and blind inversion of count mixtures.

See when-the-number-of-particles-changes.md. Requires NumPy and Numba.
"""
import csv
import sys

import numpy as np

from ring_reader import PREFIXES, baseline, energy, reader, rng

B = 8
COUNTS = np.arange(16, 21)
MODES = np.arange(1, B+1)
MIXTURES = [[.30, 0., .45, 0., .25], [.10, .20, .35, .20, .15]]


def positions(source, n, shots):
    # Mezzadri construction of Haar U(n), diagonal of R made positive.
    for start in range(0, shots, 512):
        size = min(512, shots-start)
        x = source.standard_normal((size, n, n, 2))
        q, r = np.linalg.qr(x[:, :, :, 0] + 1j*x[:, :, :, 1])
        d = np.diagonal(r, axis1=-2, axis2=-1)
        q *= (d/abs(d))[:, None, :]
        points = np.linalg.eigvals(q)
        assert np.max(abs(abs(points)-1)) < 1e-10
        # Ordering stabilizes which point receives each detection mark.
        yield points[np.arange(size)[:, None], np.argsort(np.angle(points), axis=1)]


def harmonics(points):
    return np.cumprod(np.broadcast_to(points[:, :, None],
                                      (*points.shape, B)), axis=2)


def add_noise(y, sample):
    v = sample.standard_normal(y.shape+(2,))
    return y+(.20/np.sqrt(2))*(v[:, :, 0]+1j*v[:, :, 1])


def calibrated(y, q):
    weight = (q*q*MODES+18*q*(1-q))**-2
    total = np.cumsum(abs(y)**2, axis=0)
    answers = []
    for shots in PREFIXES:
        values = (total[shots-1]/shots-q*q*MODES)/(q*(1-q))
        n = np.average(values, weights=weight)
        answers.append(int(np.clip(np.rint(n), COUNTS[0], COUNTS[-1])))
    return answers


def fixed_cases(table):
    for i, n in enumerate(np.repeat(COUNTS, 4)):
        source, noise, marks = [rng(143000+3*i+j) for j in range(3)]
        blocks = {1.: [], .99: [], .95: [], .90: []}
        for points in positions(source, n, PREFIXES[-1]):
            values = harmonics(points)
            u = marks.random(points.shape)
            for q, rows in blocks.items():
                rows.append(np.sum(values*(u < q)[:, :, None], axis=1))
        for q, rows in blocks.items():
            y = np.vstack(rows)
            for level in ((0., .20) if q == 1 else (0.,)):
                observed = add_noise(y, noise) if level else y
                linear = calibrated(observed, q) if q < 1 else [""]*len(PREFIXES)
                for ix, (shots, diff, raw) in enumerate(reader(observed, level)):
                    table.writerow(("fixed", i, n, q, level, shots, diff, raw,
                                    linear[ix], "", "", ""))
        sys.stdout.flush()


def inverse(y, noise):
    # This routine sees the possible range, but no latent counts or weights.
    first, last = int(COUNTS[0]+1), int(COUNTS[-1]+1)
    p = baseline(B, last, 0.)
    h = baseline(B, last, noise)
    observed = h-np.mean(energy(y, last), axis=0)
    g = np.zeros(len(COUNTS))
    g[0] = 1.
    for j in range(1, len(g)):
        g[j] = -noise**2*sum(g[j-i]/i for i in range(1, min(j, B)+1))/j
    delta = np.convolve(g, np.diff(observed[first-1:]))[:len(g)]
    estimate = np.zeros(len(g))
    for i, m in enumerate(range(first, last+1)):
        d = p[m-1]-p[m]
        earlier = -2*p[m]*d+(m-COUNTS[:i]-2)*d*d
        estimate[i] = (delta[i]-estimate[:i]@earlier)/p[m]**2
    return estimate


def changing_cases(table):
    shots = 65536
    for i, mixture in enumerate(MIXTURES):
        labels, source, noise = [rng(157000+3*i+j) for j in range(3)]
        draws = labels.choice(COUNTS, shots, p=mixture)
        clean = np.zeros((shots, B), complex)
        for n in COUNTS:
            rows = np.flatnonzero(draws == n)
            if not len(rows):
                continue
            clean[rows] = np.vstack([np.sum(harmonics(z), axis=1)
                                    for z in positions(source, n, len(rows))])
        for level, y in ((0., clean), (.20, add_noise(clean, noise))):
            estimate = inverse(y, level)
            for n, target, outcome in zip(COUNTS, mixture, estimate):
                table.writerow(("mixture", i, n, 1., level, shots, "", "", "",
                                target, f"{np.mean(draws == n):.9f}", f"{outcome:.9f}"))
            print("mixture", i, level, estimate, file=sys.stderr)
        sys.stdout.flush()


def run():
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("case", "id", "N", "detection", "noise", "shots", "difference",
                    "raw", "calibrated", "probability", "fraction", "estimate"))
    fixed_cases(table)
    changing_cases(table)


if __name__ == "__main__":
    run()
