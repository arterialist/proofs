#!/usr/bin/env python3
"""Check cyclic balance, the count criterion and small shortest schedules.

The no-go test enumerates all single-clock patterns and compares projections.
Supply --span-exe with check_clock_span.cpp compiled to check shortest spans.
Python >= 3.10, no external libraries. Do not use -O.
"""

import argparse
import csv
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import gcd, isqrt, lcm
from pathlib import Path
from subprocess import check_output
import sys


def criterion(D, n):
    return all(n % k == 0 or gcd(n, k) == 1 for k in range(2, D+1))


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))


def generate(D, n):
    """A common integer schedule, with multiplicity if necessary."""
    uniform = lcm(*(k for k in range(2, D+1) if not n % k))
    other = lcm(*(k for k in range(2, D+1) if n % k))
    if gcd(n, other) != 1:
        raise ValueError("Incompatible requirements")
    assert gcd(uniform, other) == 1
    step = 1 + uniform * ((-pow(n, -1, other)-1) * pow(uniform, -1, other) % other)
    return [i*step % (uniform*other) for i in range(n)]


def histogram(ts, k):
    bins = [0]*k
    for t in ts:
        bins[t % k] += 1
    return tuple(bins)


def discrepancy(bins):
    """Maximum absolute deviation over all circular intervals."""
    k, n = len(bins), sum(bins)
    total = low = high = 0
    for c in bins:
        total += c*k-n
        high, low = max(high, total), min(low, total)
    assert not total
    return Fraction(high-low, k)


def width(ts, D):
    return max(discrepancy(histogram(ts, k)) for k in range(1, D+1))


@lru_cache(maxsize=None)
def patterns(k, r):
    """Independent of the congruence criterion and the prefix-sum method."""
    # The integer part of n/k is a constant added to all counts.
    out = []
    for extra in combinations(range(k), r):
        h = tuple(int(i in extra) for i in range(k))
        twice = h+h
        if all(abs(k*sum(twice[i:i+w])-w*r) < k
               for i in range(k) for w in range(1, k+1)):
            out.append(h)
    return out


def histogram_obstruction(k, n):
    """Check each proper divisor for consistency of all candidate patterns."""
    for d in range(2, k):
        if k % d:
            continue
        compatible = False
        for extra in patterns(k, n % k):
            counts = [sum(extra[i::d]) + n//k*(k//d) for i in range(d)]
            short = tuple(c-n//d for c in counts)
            if short in patterns(d, n % d):
                compatible = True
                break
        if not compatible:
            return True
    return False


def variance_bound(D, n):
    assert 5 <= n <= D < 2*n and is_prime(n)
    base = lcm(*range(1, D+1))//n
    multiple = pow(base, -1, n*n)
    sq = (base*multiple+n*n-1 + 3*n*n-1)//(3*n*n)
    return max(n-1, isqrt(sq-1)+1)


def verify_variance(D, ts):
    n = len(ts)
    b = lcm(*range(1, D+1))//n
    total = sum((x-y)**2 for x, y in combinations(ts, 2))
    assert total % (n*n) == 0 and (12*total+1-n*n) % b == 0
    assert max(ts)-min(ts) >= variance_bound(D, n)


def checks():
    trials = yes = 0
    for n in range(1, 81):
        impossible = False
        for D in range(1, 15):
            trials += 1
            impossible |= histogram_obstruction(D, n)
            assert criterion(D, n) == (not impossible), (D, n)
            if not impossible:
                ts = generate(D, n)
                assert width(ts, D) < 1
                yes += 1
    print(f"{trials} small cases: {yes} witnessed, {trials-yes} excluded by histograms.",
          file=sys.stderr)
    pairs = 0
    for D in range(6, 257):
        for n in range(2, D+1):
            assert criterion(D, n) == (2*n > D and is_prime(n))
            pairs += 1
    print("Prime characterization:", pairs, "cases.", file=sys.stderr)
    for D, n in ((12, 7), (20, 11), (64, 37), (100, 53)):
        ts = generate(D, n)
        assert width(ts, D) < 1
        verify_variance(D, ts)
        print(D, n, "span lower bound", variance_bound(D, n),
              "common period", lcm(*range(1, D+1)), file=sys.stderr)


def shortest(exe):
    cases = [(6, 5, 8), (7, 5, 40), (7, 7, 30), (8, 5, 40), (8, 7, 40),
             (9, 5, 46), (9, 7, 65), (10, 7, 80), (11, 7, 150), (11, 11, 185),
             (12, 7, 150), (12, 11, 185), (13, 7, 970), (13, 11, 410)]
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("largest_clock", "samples", "variance_floor", "shortest_span",
                  "nodes_without", "nodes_with", "max_discrepancy", "positions"))
    for D, n, cap in cases:
        data = check_output([str(exe.resolve()), str(D), str(n), str(cap)], text=True)
        d, m, span, no, found, *ts = map(int, data.split())
        assert (D, n) == (d, m) and len(ts) == n and ts[0] == 0 and ts[-1] == span
        assert width(ts, D) < 1
        verify_variance(D, ts)
        out.writerow((D, n, variance_bound(D, n), span, no, found, str(width(ts, D)),
                      " ".join(map(str, ts))))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--span-exe", type=Path)
    args = parser.parse_args()
    checks()
    if args.span_exe:
        shortest(args.span_exe)
