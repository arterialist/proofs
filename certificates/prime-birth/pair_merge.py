#!/usr/bin/env python3
"""Decode pair lags from bin merges, test the algebra and replay a NASA file set.

Python 3.10+, standard library only, with assertions enabled. The C++ encoder
is needed only for the Fermi replay. This is an additional analysis of the three
already examined 2021 records. See what-division-can-recover-about-time.md.
"""

import argparse
from collections import Counter
import csv
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, prod
from pathlib import Path
from random import Random
import subprocess
import sys

import time_direction as data


def edges(D, cap=None):
    for k in range(2, D+1):
        for h in range(1, k):
            if k % h == 0 and (cap is None or k//h <= cap):
                yield h, k


def tree(D):
    return [(k//next(p for p in range(2, k+1) if k % p == 0), k)
            for k in range(2, D+1)]


def lag_histogram(rows, D):
    """Independent direct count. First row for a mark at the earlier time."""
    left, right = [0]*D, [0]*D
    for i, (a, u) in enumerate(rows):
        for j in range(i+1, len(rows)):
            b, v = rows[j]
            d = b-a
            if d >= D:
                break
            if d:
                left[d] += u
                right[d] += v
    return left, right


def potentials(P):
    """F_0=F_1=0. P[0] is unused."""
    a = [0, 0]
    for v in P[1:]:
        a.append(v + 2*a[-1]-a[-2])
    return a


def invert(a):
    return [0]+[a[i+1]-2*a[i]+a[i-1] for i in range(1, len(a)-1)]


def numerators(P, graph):
    a = potentials(P)
    return [a[k]-(k//h)*a[h] for h, k in graph]


def decode(D, values, *, grid=None, modulus=None):
    """The only inputs carrying signal information are the D-1 integers."""
    assert len(values) == D-1
    assert grid is None or modulus is None
    a = [0, 0]
    for (h, k), value in zip(tree(D), values):
        if grid is not None:
            value = round(F(k*value, grid))
        t = value+(k//h)*a[h]
        a.append(t % modulus if modulus is not None else t)
    recovered = invert(a)
    return [p % modulus for p in recovered] if modulus else recovered


def encode_grid(D, values):
    return [round(F(D*v, k)) for k, v in enumerate(values, 2)]


def bins(rows, h, k):
    """Literal separate histogram for each alignment, including negative ticks."""
    results = []
    for a in range(k):
        child = Counter((t+a)//h for t, _ in rows)
        marked = Counter((t+a)//h for t, u in rows if u)
        first = last = 0
        for i, j in combinations(sorted(child), 2):
            if i//(k//h) == j//(k//h):
                first += marked[i]*child[j]
                last += child[i]*marked[j]
        results.append((first, last))
    return tuple(map(sum, zip(*results)))


def components(D, graph):
    adj = [set() for _ in range(D+1)]
    for h, k in graph:
        adj[h].add(k)
        adj[k].add(h)
    cls = {}
    for i in range(1, D+1):
        if i in cls:
            continue
        stack = [i]
        while stack:
            u = stack.pop()
            if u not in cls:
                cls[u] = i
                stack.extend(adj[u])
    return cls


def rough(k, cap):
    for j in range(2, cap+1):
        while k % j == 0:
            k //= j
    return k


def graph_tests():
    D = 8
    graph = list(edges(D))
    observed = 0
    for mask in range(1 << len(graph)):
        sub = [(h, k) for i, (h, k) in enumerate(graph) if mask >> i & 1]
        cls = components(D, sub)
        groups = [[k for k in cls if cls[k] == c] for c in set(cls.values())]
        # Test fractional ambiguity component by component on the full grid.
        den = lcm(*range(1, D+1))
        actual = prod(sum(all((v*k) % den == 0 for k in C) for v in range(den))
                      for C in groups)
        expected = prod(gcd(*C) for C in groups)
        assert actual == expected
        # All allowable real null directions from individual components.
        shifts = []
        for C in groups:
            if 1 not in C:
                a = [j if j in C else 0 for j in range(D+1)]
                delta = invert(a)
                assert numerators(delta, sub) == [0]*len(sub)
                shifts.append(delta)
        for j in range(1, D):
            adjacent = {cls[k] for k in (j-1, j, j+1) if k}
            assert all(x[j] == 0 for x in shifts) == (len(adjacent) == 1)
        observed += 1
    for D in range(2, 65):
        for cap in range(1, D+1):
            roots = components(D, list(edges(D, cap)))
            assert all(roots[k] == rough(k, cap) for k in roots)
    print("All", observed, "subgraphs through 8 and all merge caps through 64.",
          file=sys.stderr)


def checks():
    rng = Random(20261217)
    D = 8
    graph = list(edges(D))
    sets = 0
    for labels in product(range(3), repeat=6):
        rows = [(j-3, a-1) for j, a in enumerate(labels) if a]
        if sets % 7 == 0:
            rows.extend([(-2, 1), (-2, 0), (3, 1)])
            rows.sort()
        literal = [bins(rows, h, k) for h, k in graph]
        for side, P in enumerate(lag_histogram(rows, D)):
            assert [s[side] for s in literal] == numerators(P, graph)
        sets += 1
    for D in range(2, 74):
        for _ in range(25):
            P = [0]+[rng.randrange(2**23) for _ in range(D-1)]
            v = numerators(P, tree(D))
            assert decode(D, v) == P
            assert decode(D, encode_grid(D, v), grid=D) == P
            assert decode(D, [s % 2**23 for s in v], modulus=2**23) == P
        for k in range(2, D+1):
            assert all(round(F(k, D)*round(F(D*r, k))) == r for r in range(k))
    print("Checked", sets, "histories with positive and negative times, and",
          25*72, "integer vectors through D=73.", file=sys.stderr)
    graph_tests()


def run_encoder(exe, rows, D):
    start = rows[0][0] if rows else 0
    request = f"{D} {len(rows)}\n"+"".join(f"{t-start} {u}\n" for t, u in rows)
    raw = subprocess.run([str(exe.resolve())], input=request, text=True,
                         stdout=subprocess.PIPE, check=True)
    answers = [list(map(int, line.split())) for line in raw.stdout.splitlines()]
    assert [(h, k) for h, k, _, _ in answers] == tree(D)
    return [[a[2+i] for a in answers] for i in (0, 1)]


def replay(args):
    D = 64
    rng = Random(951)
    for _ in range(10):
        trial = sorted((rng.randrange(-20, 20), rng.randrange(2)) for _ in range(23))
        raw = run_encoder(args.exe, trial, 12)
        assert raw == [list(a) for a in zip(*(bins(trial, h, k) for h, k in tree(12)))]
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("detector", "direction", "lag_ticks", "child", "parent",
                    "offset_sum", "grid_64_integer", "residue_8_bit", "decoded",
                    "direct"))
    for name in data.THIRD:
        key = name.split("_")[2]
        raw = data.first.get_data(args.folder, name, args.fetch, base=data.THIRD_BASE,
                                  digests=data.THIRD)
        events, _ = data.records(raw, "211211549")
        rows = [(t, int(c == 127)) for t, c in events]
        del events
        readings = run_encoder(args.exe, rows, D)
        for side, P in enumerate(lag_histogram(rows, D)):
            direction = ("after", "before")[side]
            v = readings[side]
            assert numerators(P, tree(D)) == v
            rounded = encode_grid(D, v)
            wrapped = [s % 256 for s in v]
            decoded = decode(D, rounded, grid=D)
            assert decoded == P == decode(D, wrapped, modulus=256)
            assert decoded == decode(D, v)
            print(key, direction, "sum", sum(P), "max", max(P), "largest sum over",
                  "alignments", max(v), "first lags", P[1:11], file=sys.stderr)
            for j, (h, k) in enumerate(tree(D), 1):
                table.writerow((key, direction, j, h, k, v[j-1], rounded[j-1],
                                wrapped[j-1], decoded[j], P[j]))
        sys.stdout.flush()


if __name__ == "__main__":
    opts = argparse.ArgumentParser(description=__doc__)
    opts.add_argument("folder", nargs="?", type=Path, help="NASA file cache")
    opts.add_argument("--fetch", action="store_true")
    opts.add_argument("--exe", type=Path, help="Executable built from merge_bins.cpp")
    args = opts.parse_args()
    if bool(args.folder) != bool(args.exe):
        opts.error("Specify both a data directory and an encoder, or neither")
    checks()
    if args.folder:
        replay(args)
