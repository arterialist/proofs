#!/usr/bin/env python3
"""Exact CUE comparisons using alternants, Schur losses and finite differences.

No numerical matrix samples or zeta data. Uses standard-library integers.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb, factorial


def partitions(size, top):
    if size == 0:
        yield ()
    for j in range(min(top, size), 0, -1):
        for rest in partitions(size-j, j):
            yield (j,)+rest


def characters(parts):
    """Schur coordinates of a power-sum monomial via column shifts."""
    n = sum(parts)
    current = {tuple(range(n)): 1}
    for step in parts:
        new = Counter()
        for state, coefficient in current.items():
            for j, y in enumerate(state):
                moved = y+step
                if moved in state:
                    continue
                sign = (-1)**sum(y < t < moved for t in state)
                nxt = tuple(sorted((*state[:j], moved, *state[j+1:])))
                new[nxt] += coefficient*sign
        current = {s: v for s, v in new.items() if v}
    # Return the transpose of the indexing partition.
    out = {}
    for s, v in current.items():
        rows = [j-x for x, j in enumerate(s)]
        out[tuple(sum(r >= k for r in rows) for k in range(1, max(rows)+1))] = v
    return out


@lru_cache(maxsize=None)
def differences(free, t):
    if t <= 0:
        return 0
    if not free:
        return t
    a = free[0]
    return differences(free[1:], t)-differences(free[1:], t-a)


def partial_match(left, right, excess):
    """Choose any pairs of equal parts and difference the unmatched parts."""
    keys = sorted(set(left+right))
    pairs = [(a, left.count(a), right.count(a)) for a in keys]
    total = 0
    for choices in product(*(range(1+min(x, y)) for a, x, y in pairs)):
        t = excess
        weight = 1
        free = []
        for (a, x, y), j in zip(pairs, choices):
            t -= j*a
            weight *= comb(x, j)*comb(y, j)*factorial(j)*a**j
            free.extend([a]*(x+y-2*j))
        total += weight*differences(tuple(free), t)
    return (-1)**(len(left)+len(right))*total


def next_region(left, right, excess):
    a = max(excess, 0)-sum(max(excess-v, 0) for v in left+right)
    for x in left:
        for y in right:
            a += max(excess-x-y, 0)
            if x == y:
                a += x*max(excess-x, 0)
    return (-1)**(len(left)+len(right))*a


def cross_check():
    tests = Counter()
    for size in range(1, 13):
        labels = list(partitions(size, size))
        vectors = {parts: characters(parts) for parts in labels}
        for left, right in combinations_with_replacement(labels, 2):
            terms = [(shape, c*vectors[right].get(shape, 0))
                     for shape, c in vectors[left].items() if shape in vectors[right]]
            for n in range(1, size+1):
                t = size-n
                defect = sum(c for shape, c in terms if shape[0] > n)
                one = sum(c*sum(v-j > n for j, v in enumerate(shape))
                          for shape, c in terms)
                assert one == partial_match(left, right, t)
                tests["one occupied site"] += 1
                ok = all(sum(a)-sum(a[-2:]) <= n and a[0] <= n for a in (left, right))
                if ok:
                    assert one == defect == next_region(left, right, t)
                    tests["next region"] += 1
                if min(left+right) >= t:
                    assert defect == (-1)**(len(left)+len(right))*t
                    tests["rank one"] += 1
                if size < 2*(n+2):
                    assert one == defect
                    tests["below second threshold"] += 1
                if left == right:
                    assert one >= defect >= 0
                    tests["one-site bound"] += 1
    for k, v in tests.items():
        print(k, v)


if __name__ == "__main__":
    cross_check()
