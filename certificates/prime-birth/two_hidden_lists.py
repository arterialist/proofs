"""Exact finite examples for 'When the same zeros allow opposite gaps'.

Python 3.10+. Run from any directory, for example
    python3 two_hidden_lists.py 1048576

Labels are integer multiples of 1/1000. Product enumeration, prefix errors
of the block count and the gap tests are exact. Distinct exponent vectors
count separately. No cancellation using floating point logs occurs in the
enumeration. The slope and errors against the fitted reference are descriptive
floating point outputs. The finite altered list is completed by ordinary
primes for this slope. A continuous random law is used in the asymptotic
proof, which is independent of these finite examples.
"""
from array import array
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from itertools import accumulate
from math import exp, fsum, isqrt, log1p, sqrt
from random import Random
from sys import argv

DEN = 1000


def primes(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[:2] = b"\0\0"
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p*p::p] = b"\0" * ((n - p*p)//p + 1)
    return [i for i, value in enumerate(sieve) if value]


def examples(n, seed=20261216):
    """Keep 2 and 3, then use two different placements for the odd primes."""
    old = primes(n + 32)
    # End outside the requested range, after a complete pair.
    while old[-2] <= n + 4:
        old = primes(2*old[-1])
    if len(old) % 2:
        old.pop()
    rng = Random(seed)
    ordinary = [p * DEN for p in old]
    separated = ordinary[:2]
    paired = ordinary[:2]
    i = 2
    while i < len(old):
        sign = rng.choice((-1, 1))
        separated.append(ordinary[i] + sign * rng.randint(350, 450))
        if i + 1 < len(old) and old[i+1] - old[i] == 2:
            separated.append(ordinary[i+1] - sign * rng.randint(350, 450))
            i += 1
        i += 1
    for i in range(2, len(old), 2):
        z = ordinary[i + rng.randrange(2)] + rng.randint(-100, 100)
        paired += [z - DEN, z + DEN]
    return ordinary, separated, sorted(paired)


def maximum_prefix_difference(old, new):
    diff = Counter(old)
    diff.subtract(new)
    assert sum(diff.values()) == 0
    return max(map(abs, accumulate(diff[t] for t in sorted(diff))))


def gap_counts(labels, cutoff):
    entries = labels[2:bisect_right(labels, cutoff * DEN)]
    seen = Counter(entries)
    exact = sum(seen[t] * seen[t+2*DEN] for t in seen)
    lo = hi = 0
    near = 0
    for t in entries:
        while lo < len(entries) and entries[lo] < t + 1500:
            lo += 1
        while hi < len(entries) and entries[hi] <= t + 2500:
            hi += 1
        near += hi - lo
    return len(entries), exact, near


def product_histogram(labels, n):
    """One visit per exponent vector in nondecreasing factor-index order."""
    hist = array("Q", [0]) * (n + 1)

    def visit(start, numerator, denominator):
        hist[(numerator + denominator - 1)//denominator] += 1
        den = denominator * DEN
        stop = bisect_right(labels, (n*den)//numerator, lo=start)
        for j in range(start, stop):
            visit(j, numerator * labels[j], den)

    visit(0, 1, 1)
    return hist


def independent_small(labels, n):
    """Multiply the finite geometric series one at a time with exact rationals."""
    values = [Fraction(1)]
    for label in labels:
        if label > DEN * n:
            break
        q = Fraction(label, DEN)
        tail = []
        for v in values:
            while v*q <= n:
                v *= q
                tail.append(v)
        values += tail
    counts = [0] * (n + 1)
    for u in values:
        counts[-(-u.numerator//u.denominator)] += 1
    return counts


def check(n):
    assert 128 <= n <= 2**24
    base, away, pairs = examples(n)
    for name, labels in (("ordinary", base), ("away", away), ("pairs", pairs)):
        assert labels == sorted(labels)
        discrepancy = maximum_prefix_difference(base, labels)
        assert discrepancy <= 1
        count, exact, near = gap_counts(labels, n)
        if name == "away":
            assert near == exact == 0
        if name == "pairs":
            assert exact >= count//2 - 2
        hist = product_histogram(labels, n)
        m = min(1500, n)
        assert list(hist[:m+1]) == independent_small(labels, m)
        if name == "ordinary":
            assert all(b == 1 for b in hist[1:])
        # This is the limiting density for the *finite* modification.
        a = exp(fsum(log1p(-DEN/p) - log1p(-DEN/q)
                     for p, q in zip(base, labels)))
        error = []
        total = 0
        for j, inc in enumerate(hist):
            total += inc
            if n//2 < j <= n:
                error.append(total - a*j)
        print(f"{name:8s} labels_above_3={count} discrepancy={discrepancy} "
              f"gap_2={exact} band_1.5_to_2.5={near}")
        print(f"         products={total} slope={a:.10f} "
              f"rms={sqrt(fsum(e*e for e in error)/len(error)):.5f} "
              f"max_abs={max(map(abs,error)):.5f}")


if __name__ == "__main__":
    check(int(argv[1]) if len(argv) > 1 else 2**20)
