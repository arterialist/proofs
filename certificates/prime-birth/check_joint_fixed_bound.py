#!/usr/bin/env python3
"""Exact small-group check using only multiplication tables; no group library."""
import csv
from itertools import permutations, product
from math import prod
import sys


def members(mask):
    while mask:
        first = mask & -mask
        yield first.bit_length()-1
        mask ^= first


def group(items, multiply):
    items = tuple(items)
    idx = {x: i for i, x in enumerate(items)}
    mul = tuple(tuple(idx[multiply(x, y)] for y in items) for x in items)
    assert mul[0] == tuple(range(len(items)))
    assert all(len(set(a)) == len(mul) for a in mul)
    return mul


def abelian(*qs, inverted=False):
    sign = 2 if inverted else 1
    items = product(range(sign), *(range(q) for q in qs))

    def multiply(x, y):
        return ((x[0]+y[0]) % sign,
                *((u+(-1)**x[0]*v) % q for q, u, v in zip(qs, x[1:], y[1:])))

    return group(items, multiply)


def symmetric(n, even=False):
    def parity(x):
        return sum(a > b for j, a in enumerate(x) for b in x[j+1:]) % 2
    return group((x for x in permutations(range(n)) if not even or parity(x) == 0),
                 lambda x, y: tuple(x[j] for j in y))


def quaternion(extra):
    # i^a j^b with i^4=1, j^2=i^2, ji=i^(-1)j, times elementary factors.
    return group(product(range(4), range(2), range(2**extra)),
                 lambda x, y: ((x[0]+(-1)**x[1]*y[0]+2*x[1]*y[1]) % 4,
                               x[1] ^ y[1], x[2] ^ y[2]))


def subgroups(mul):
    # Breadth-first by generators. For each H and new element g, enumerate
    # the closure by adding whole H-cosets on the left of words in g.
    whole = (1 << len(mul))-1
    rank = {1: 0}
    todo = [1]
    for h in todo:
        if h == whole:
            continue
        unseen = whole ^ h
        inside = list(members(h))
        coset = {}

        def extend(k):
            if k not in coset:
                coset[k] = sum(1 << mul[a][k] for a in inside)
            return coset[k]

        while unseen:
            g = (unseen & -unseen).bit_length()-1
            unseen &= ~extend(g)
            mask = h
            queue = [g]
            while queue:
                k = queue.pop()
                if (mask >> k) & 1:
                    continue
                block = extend(k)
                mask |= block
                queue.extend(mul[g][v] for v in members(block) if not (mask >> mul[g][v]) & 1)
            if mask not in rank:
                rank[mask] = rank[h]+1
                todo.append(mask)
    return rank, rank[whole]


def mass(mul):
    rank, d = subgroups(mul)
    mu = {}
    for h in sorted(rank, key=int.bit_count, reverse=True):
        mu[h] = 1 if not mu else -sum(v for k, v in mu.items() if k & h == h)
    assert len(mu) == len(rank) and sum(mu.values()) == 0
    return d, len(mu), sum(abs(v) for v in mu.values())


def examples():
    for exp in range(1, 7):
        yield f"C2^{exp}", abelian(*([2]*exp))
    for qs in ((6,), (25,), (2, 4), (2, 2, 4), (4, 4, 4), (2, 3, 6), (3, 3), (3, 3, 3)):
        yield "x".join(f"C{q}" for q in qs), abelian(*qs)
    for e in range(3):
        yield f"Q8xC2^{e}", quaternion(e)
    for qs in ((4,), (5,), (3, 3), (3, 3, 3), (3, 3, 3, 3)):
        yield "Dih("+"x".join(str(q) for q in qs)+")", abelian(*qs, inverted=True)
    for n in range(3, 6):
        yield f"S{n}", symmetric(n)
        if n >= 4:
            yield f"A{n}", symmetric(n, True)


def run():
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("group", "order", "generators", "subgroups", "mass", "lower", "equality"))
    for name, mul in examples():
        d, count, m = mass(mul)
        bound = prod(1+2**i for i in range(d))
        assert m >= bound
        order = len(mul)
        if d >= 2:
            assert (m == bound) == (order & (order-1) == 0)
        out.writerow((name, order, d, count, m, bound, int(m == bound)))


if __name__ == "__main__":
    run()
