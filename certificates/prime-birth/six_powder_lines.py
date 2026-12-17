#!/usr/bin/env python3
"""Radial metric recovery for a reference fcc cell with one marked site in eight.

Use --ranks for exact subset tests. Default runs the noise plan. This is a
geometry and counting model, without real intensities or measured data.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
import csv
from itertools import combinations, product
from math import gcd, isqrt
import sys

import numpy as np

from supercell_probes import adj, det, dot, mul

P = ((0, 1, 1), (1, 0, 1), (1, 1, 0))
H = ((2, 1, 0), (0, 2, 1), (0, 0, 2))
LIMIT = 140


def reference():
    """All nonzero reciprocal vectors up to length squared 140, one per sign."""
    a = mul(P, H)
    assert det(a) == 16
    # v = adj(A)^T h, hence h_i = A_i . v / 16 for column A_i.
    b = adj(a)
    limit = [isqrt(dot(c, c)*LIMIT)//16 for c in zip(*a)]
    shells = defaultdict(list)
    for h in product(*(range(-m, m+1) for m in limit)):
        v = tuple(dot(col, h) for col in zip(*b))
        k = dot(v, v)
        if 0 < k <= LIMIT and next(i for i in v if i) > 0:
            shells[k].append(v)
    lengths = sorted(shells)
    assert lengths[:6] == [35, 44, 48, 59, 75, 76] and lengths[12] == 140
    assert all(len(shells[k]) == 1 for k in lengths[:12])
    return np.array([shells[k][0] for k in lengths[:12]], dtype=np.int64)


def design(v):
    x, y, z = np.asarray(v, dtype=np.int64).T
    return np.stack([x*x, y*y, z*z, 2*x*y, 2*x*z, 2*y*z], axis=1)


def rank_int(rows):
    """Exact rank by integer row elimination in six columns."""
    pivots = {}
    for row in rows:
        v = list(map(int, row))
        for j in range(6):
            if v[j] == 0:
                continue
            if j not in pivots:
                pivots[j] = v
                break
            u = pivots[j]
            v = [u[j]*a-v[j]*b for a, b in zip(v, u)]
            d = gcd(*v)
            if d:
                v = [x//d for x in v]
    return len(pivots)


def determinant(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**j*x*determinant([row[:j]+row[j+1:] for row in a[1:]])
               for j, x in enumerate(a[0]))


def tensor(rows):
    a, b, c, d, e, f = rows.T
    return np.array([[a, d, e], [d, b, f], [e, f, c]]).transpose(2, 0, 1)


def norms(rows):
    return np.linalg.norm(tensor(rows), axis=(1, 2))


def metrics(rng, trials):
    z = rng.standard_normal((trials, 3, 3))
    a = z+z.transpose(0, 2, 1)
    return .0025*a/np.linalg.norm(a, ord=2, axis=(1, 2))[:, None, None]


def rank_report(table, v):
    mat = design(v)
    k = (v*v).sum(axis=1)
    x = mat/k[:, None]
    print("First six determinant", determinant(mat[:6].tolist()), file=sys.stderr)
    for s in (6, 12):
        print("Condition", s, np.linalg.cond(x[:s]), file=sys.stderr)
    corners = np.array(list(product((-1, 1), repeat=6)))
    gain = max(norms(corners @ np.linalg.inv(x[:6]).T))
    print("Worst Frobenius gain for per-line relative shifts", gain, file=sys.stderr)
    print("Squared lengths and one vector per pair", list(zip(k.tolist(), v.tolist())),
          file=sys.stderr)
    table.writerow(("deleted", "tested", "rank6", "rank5", "rank4", "rank3", "rank2", "rank1",
                    "rank0", "first_failure_deleted_lengths"))
    for size in range(13):
        counts, first = Counter(), None
        for deleted in combinations(range(12), size):
            rank = rank_int(np.delete(mat, deleted, axis=0))
            counts[rank] += 1
            if rank < 6 and first is None:
                first = " ".join(str(k[i]) for i in deleted)
        table.writerow((size, sum(counts.values()), *(counts[j] for j in range(6, -1, -1)), first))


def scores(table, label, seed, obs, target, x, threshold):
    estimate = (obs-1) @ np.linalg.inv(x).T
    error = np.linalg.norm(tensor(estimate)-target, axis=(1, 2))
    good = np.isfinite(error)
    q = np.quantile(error[good], [.5, .95, 1]) if any(good) else [np.nan]*3
    table.writerow((label, seed, len(error), int(good.sum()), threshold, int((error < threshold).sum()),
                    *(f"{u:.10g}" for u in q)))


def experiment(table, v):
    k = (v*v).sum(axis=1)
    x = design(v)/k[:, None]
    table.writerow(("test", "seed", "trials", "valid", "threshold", "passed", "median",
                    "p95", "max_finite"))
    rng = np.random.default_rng(170626)
    m = metrics(rng, 10000)
    exact = k+np.einsum("ji,tik,jk->tj", v, m, v)
    obs = exact*(1+rng.uniform(-1e-4, 1e-4, size=exact.shape))
    rng.permuted(obs, axis=1, out=obs)
    scores(table, "positions", 170626, np.sort(obs, axis=1)/k, m, x, .0008)
    for seed, sigma in [(170627, .08), (170628, .5)]:
        rng = np.random.default_rng(seed)
        m = metrics(rng, 512)
        centers = k+np.einsum("ji,tik,jk->tj", v, m, v)
        area = rng.uniform(400, 600, size=centers.shape)
        bins = np.arange(1600, 4001)/50
        expected = np.full((len(m), len(bins)), 3.)
        for j in range(len(k)):
            density = np.exp(-.5*((bins-centers[:, j:j+1])/sigma)**2)
            expected += density*(area[:, j]/density.sum(axis=1))[:, None]
        signal = rng.poisson(expected)-3.
        means = []
        for nominal in k:
            use = abs(bins-nominal) <= .45
            signal_sum = signal[:, use].sum(axis=1)
            means.append((signal[:, use] @ bins[use])/np.where(signal_sum > 0, signal_sum, np.nan))
        obs = np.stack(means, axis=1)
        scores(table, f"width_{sigma}", seed, obs/k, m, x, .001)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--ranks", action="store_true")
    args = parser.parse_args()
    table = csv.writer(sys.stdout, lineterminator="\n")
    v = reference()
    if args.ranks:
        rank_report(table, v)
    else:
        experiment(table, v[:6])
