#!/usr/bin/env python3
"""Exact finite checks for equal-prime-counts-different-integer-errors.md.

Enumerates all boundary orientations on small artificial rational profiles.
All probabilities are Fractions. The analytic limiting statements are separate.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def segments(lengths):
    cells = [{} for _ in range(int(sum(lengths)))]
    start = F(0)
    for p, q in enumerate(lengths):
        end = start + q
        assert 0 < q <= F(1, 8)
        for j in range(int(start), int(end) + 1):
            part = min(j + 1, end) - max(j, start)
            if part:
                cells[j][p] = part
        start = end
    assert start == len(cells)
    return cells


def assignments(lengths):
    """Yield exact conditional cell laws and probabilities."""
    cells = segments(lengths)
    boundaries = []
    for j in range(1, len(cells)):
        overlap = cells[j - 1].keys() & cells[j].keys()
        assert len(overlap) <= 1
        boundaries.extend((p, j) for p in overlap)
    for signs in product((0, 1), repeat=len(boundaries)):
        directed = {p: j - sign for (p, j), sign in zip(boundaries, signs)}
        law = []
        for j, parts in enumerate(cells):
            fixed = {p: 2 * w for p, w in parts.items() if directed.get(p) == j}
            free = {p: w for p, w in parts.items() if p not in directed}
            assert sum(fixed.values()) <= F(1, 2)
            assert sum(free.values()) >= F(3, 4)
            scale = (1 - sum(fixed.values())) / sum(free.values())
            law.append({**fixed, **{p: w * scale for p, w in free.items()}})
            assert sum(law[-1].values()) == 1
        assert sorted(p for cell in law for p in cell) == list(range(len(lengths)))
        yield law, F(1, 2 ** len(boundaries))


def check_profile(weights):
    cells = segments(weights)
    index = {p: min(j for j, c in enumerate(cells) if p in c)
             for p in range(len(weights))}
    choices = list(assignments(weights))
    conditional = []
    for law, probability in choices:
        sources = {p: (j, v) for j, c in enumerate(law) for p, v in c.items()}
        assert all(0 < v <= 2 * weights[p] for p, (_, v) in sources.items())
        conditional.append((sources, probability))
        # All possible choices are bounded between these two extremal counts.
        total = 0
        for p, w in enumerate(weights):
            total += w
            low = sum(max(c) <= p for c in law)
            high = sum(min(c) <= p for c in law)
            assert abs(low - total) < 1 and abs(high - total) < 1
    assert sum(prob for _, prob in conditional) == 1
    count = independent = 0
    for k in (1, 2, 3):
        for event in combinations(range(len(weights)), k):
            mass = sum(prob * prod(src[p][1] for p in event)
                       for src, prob in conditional
                       if len({src[p][0] for p in event}) == k)
            ref = prod(weights[p] for p in event)
            assert mass <= 2**k * ref
            if all(index[v] - index[u] >= 3 for u, v in zip(event, event[1:])):
                assert mass == ref
                independent += 1
            count += 1
    print(f"{len(weights)} entries, {len(cells)} cells, {len(choices)} orientations, "
          f"{count} probability bounds, {independent} exact products")


def convolution():
    """Directly compare the difference of halves in (5) on every subset."""
    primes = (2, 3, 5, 7, 11, 13)
    qs = dict(zip(primes, map(F, ('1', '0', '1/3', '1/5', '1/8', '1/12'))))
    nmax = 180
    G = [F(0)]
    for n in range(1, nmax + 1):
        G.append(G[-1] + prod(1 - qs[p] for p in primes if n % p == 0))
    W = [v - 2 * G[j // 2] for j, v in enumerate(G)]
    for bits in product((0, 1), repeat=len(primes)):
        X = dict(zip(primes, bits))
        N, Y = [0], [0]
        for n in range(1, nmax + 1):
            N.append(N[-1] + all(n % p for p in primes if X[p]))
            d, y = n, F(1)
            for p in primes:
                if d % p == 0:
                    d //= p
                    y *= qs[p] - X[p]
                    while d % p == 0:
                        d //= p
                        y *= qs[p]
            Y.append(y if d == 1 else F(0))
            rhs = sum(Y[k] * W[n // k] for k in range(1, n + 1) if Y[k])
            assert rhs == N[n] - 2 * N[n // 2]
    print(f"{2 ** len(primes) * nmax} exact convolution checks")


if __name__ == "__main__":
    check_profile([F(1, 8)] * 32)
    check_profile([F(2, 17)] * 34)
    check_profile([F(3, 25)] * 41 + [F(2, 25)])
    check_profile([F(5, 41)] * 41)
    convolution()
