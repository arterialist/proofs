#!/usr/bin/env python3
"""Exhaustive finite checks for the formulas in probe_uncertainty.py."""

from itertools import combinations, product
import numpy as np
from probe_uncertainty import (bands, cover, design, best_regular, probe,
                               validate, worst_pair)


def subsets(n):
    for k in range(n+1):
        yield from combinations(range(n), k)


def test_bounds(seed=819):
    rng = np.random.default_rng(seed)
    n, m = 4, 5
    worlds = np.array(list(product(range(4), repeat=n)), dtype=np.int64)
    lo, hi = np.zeros(n, dtype=np.int64), np.full(n, 3, dtype=np.int64)
    cases = pairchecks = 0
    for _ in range(100):
        # Arbitrary directed graph and potentials, allowing negative distances.
        edge = rng.integers(1, 6, (n, n))
        np.fill_diagonal(edge, 0)
        for k in range(n):
            edge = np.minimum(edge, edge[:, k, None]+edge[k, None, :])
        potential = rng.integers(0, 4, n)
        dist = edge+potential[None, :]-potential[:, None]
        legal = np.all(worlds[:, None, :]-worlds[:, :, None] <= dist, axis=(1, 2))
        before = worlds[legal]
        old = rng.integers(-2, 5, (3, n))
        measured = probe(before[rng.integers(len(before))], old)
        lower = measured-rng.integers(0, 3, 3)
        upper = measured+rng.integers(0, 3, 3)
        signals = (before[:, None, :]-old[None, :, :]).max(axis=2)
        ok = np.all((signals >= lower) & (signals <= upper), axis=1)
        feasible = before[ok]
        a, h = bands(dist, old, lower, upper, lo, hi)
        assert np.array_equal(feasible.min(axis=0), a)
        assert np.array_equal(feasible.max(axis=0), h)
        # Compare the best consistent reporting radius using half-integer
        # surfaces. For integer data the derived optimum is a half-integer.
        need = max(int((h-a).max()), 0)
        for level, row in zip(lower, old):
            allowed = h >= row+level
            need = max(need, int(2*(level-(a-row)[allowed].max())))
        for rad in {need, need-1}:
            best = np.minimum(2*h, 2*a+rad)
            works = (np.all(best >= 2*h-rad) and np.all(best >= 2*lo)
                     and np.all(probe(best, 2*old) >= 2*lower))
            assert works == (rad == need)

        new = rng.integers(-3, 6, (m, n))
        noise = rng.integers(0, 2, m)
        mat = design(dist, new, a, h, noise)
        future = (feasible[:, None, :]-new[None, :, :]).max(axis=2)
        delta = np.abs(feasible[:, None, :]-feasible[None, :, :])
        mismatch = np.abs(future[:, None, :]-future[None, :, :]) > 2*noise
        for selected in subsets(m):
            errors = mismatch[:, :, selected].sum(axis=2)
            for f in (0, 1, 2):
                bound = (h-a if len(selected) <= 2*f
                         else np.sort(mat[:, selected], axis=1)[:, 2*f])
                actual = delta[errors <= 2*f].max(axis=0)
                assert np.array_equal(actual, bound)
                cases += n
        for i in range(n):
            for f in (0, 1):
                width = np.sort(mat[i])[2*f]
                left, right = worst_pair(i, width, a, h, dist)
                for v in (left, right):
                    validate(v, dist, old, lower, upper)
                    assert np.all((v >= lo) & (v <= hi))
                err = probe(right, new)-probe(left, new)
                assert np.sum(err > 2*noise) <= 2*f and right[i]-left[i] == width
                pairchecks += 1
    print("Pointwise optima, explicit worst pairs:", cases, pairchecks)


def test_cover(seed=422):
    rng = np.random.default_rng(seed)
    count = regular = 0
    for n in range(2, 10):
        all_sets = list(subsets(n))
        for _ in range(50):
            intervals = np.sort(rng.integers(n, size=(6, 2)), axis=1)
            x = np.arange(n)
            accepted = (x >= intervals[:, :1]) & (x <= intervals[:, 1:])
            a = (~accepted).astype(int)
            for f in (0, 1, 2):
                got = cover(a, 0, f)
                best = next((s for s in all_sets
                             if np.all(accepted[:, s].sum(axis=1) > 2*f)), None)
                assert (got is None) == (best is None)
                if got is not None:
                    assert len(got) == len(best)
                    assert np.all(accepted[:, got].sum(axis=1) > 2*f)
                count += 1
            uniform = best_regular(a, 0)
            brute = next(k for k in range(1, n+1) for t in range(n)
                         if np.all(accepted[:, (np.arange(k)*n+t)//k].any(axis=1)))
            assert len(uniform) == brute
            regular += 1
    print("Optimal multicover checks, regular-grid checks:", count, regular)


if __name__ == "__main__":
    test_bounds()
    test_cover()
