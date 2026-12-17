#!/usr/bin/env python3
"""Shortest clock delays through 230 and a universal positive construction.

Python 3.10+ with python-flint 0.9.0. Run without -O. The verifications use
only integer polynomial operations and rational inequalities. Simulation
samples, if requested, use Python's random generator and integer weights.
"""

import argparse
from bisect import bisect_right
import csv
from fractions import Fraction as F
from functools import lru_cache
from itertools import accumulate
from math import gcd, lcm, prod
from pathlib import Path
import random
import sys

from flint import fmpz_poly as Poly

ORDERS = (2, 3, 5, 7, 11, 13, 17, 19, 23)
WHEEL = prod(ORDERS)
CUTOFF = 600
ONE = Poly([1])


def ones(k):
    return Poly([1]*k)


def smooth_part(m):
    r = m
    for p in ORDERS:
        while r % p == 0:
            r //= p
    return m//r


def smooth_fallback(m):
    """A positive multiple of Phi_m. Here m>1 is smooth."""
    p = next(t for t in ORDERS if m % t == 0)
    coefficients = [0]*(m-m//p+1)
    coefficients[::m//p] = [1]*p
    return Poly(coefficients)


def corrections():
    path = Path(__file__).with_name("smooth_delay.csv")
    with path.open() as f:
        rows = list(csv.reader(f))[1:]
    data = {int(m): (int(k), int(e)) for m, k, e in rows}
    required = [m for m in range(2, CUTOFF+1) if smooth_part(m) == m]
    assert len(data) == len(rows) and list(data) == required
    assert all(k >= 1 and e >= 0 for k, e in data.values())
    return data


def nonnegative(p):
    return min(p.coeffs()) >= 0


def bound():
    """Exact leading constant for the degree of the constructive solution."""
    blocks = corrections()
    density = prod(1-F(1, p) for p in ORDERS)
    coefficient = 1 + sum(F(1, p)*prod(F(t, t-1) for t in ORDERS if t > p)
                          for p in ORDERS)
    base = ONE
    before = 0
    for m, (k, e) in blocks.items():
        phi = Poly.cyclotomic(m)
        base = base*phi
        corrected = base*ones(k)**e
        assert nonnegative(corrected)
        fallback = smooth_fallback(m)
        assert not (fallback % phi)
        extra = corrected.degree()-before-fallback.degree()
        coefficient += F(extra, m*m)
        before = corrected.degree()
    result = coefficient*density/2
    assert F(316947221, 10**9) < result < F(316947222, 10**9)
    print("Verified", len(blocks), "smooth products. Degree constant",
          f"{float(result):.12f}", file=sys.stderr)
    return result


def compose_power(p, r):
    a = [0]*(p.degree()*r+1)
    a[::r] = p.coeffs()
    return Poly(a)


def universal(D):
    """Explicit nonnegative polynomial for any D. For moderate sizes only."""
    corr = corrections()

    @lru_cache(maxsize=None)
    def block(limit):
        low, high = ONE, ONE
        k, e = 1, 0
        for m in range(2, limit+1):
            if smooth_part(m) != m:
                continue
            if m <= CUTOFF:
                low = low*Poly.cyclotomic(m)
                k, e = corr[m]
            else:
                high = high*smooth_fallback(m)
        return low*ones(k)**e*high

    factors = [ones(r)*compose_power(block(D//r), r)
               for r in range(1, D+1) if gcd(r, WHEEL) == 1]
    while len(factors) > 1:
        factors = [factors[i]*factors[i+1] if i+1 < len(factors) else factors[i]
                   for i in range(0, len(factors), 2)]
    return factors[0]


def infeasible(p, extra):
    """No palindromic multiplier of exact degree extra with constant 1.

    For degree at most three the inequalities reduce to A + B*t >= 0 in
    a single real number t. The endpoint case uses B identically zero.
    """
    assert 0 <= extra <= 3
    a = p if extra == 0 else p*(ONE+Poly([0, 1])**extra)
    b = Poly([]) if extra < 2 else p*Poly([0, 1] if extra == 2 else [0, 1, 1])
    lo = hi = None
    for j in range(1, a.degree()+1):
        u, v = int(a[j]), int(b[j])
        if not v:
            if u < 0:
                return True
        elif v > 0:
            lo = F(-u, v) if lo is None else max(lo, F(-u, v))
        else:
            hi = F(-u, v) if hi is None else min(hi, F(-u, v))
        if lo is not None and hi is not None and lo > hi:
            return True
    return False


def shortest(D, p):
    assert 1 <= D <= 230
    extra = max(0, -int(p[1]))
    assert extra <= 4
    q = p*ones(2)**extra
    assert nonnegative(q)
    assert all(infeasible(p, r) for r in range(extra))
    return q


def weights(q, D):
    """Check all residue marginals of an integer weight array."""
    a = list(map(int, q.coeffs()))
    assert min(a) >= 0 and a[0] > 0 and a[-1] > 0
    total = sum(a)
    for k in range(1, D+1):
        assert total % k == 0
        assert all(sum(a[r::k]) == total//k for r in range(k))
    return a


def small_table():
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("largest_clock", "signed_span", "first_coefficient", "extra_ticks",
                    "shortest_span", "weight_sum"))
    p = ONE
    bad = []
    for D in range(1, 231):
        if D > 1:
            p = p*Poly.cyclotomic(D)
        assert p(1) == lcm(*range(1, D+1))
        q = shortest(D, p)
        if D in (5, 12, 64, 95, 96, 218, 219, 220, 221, 226, 230):
            weights(q, D)
        extra = q.degree()-p.degree()
        if extra:
            bad.append(D)
        table.writerow((D, p.degree(), p[1], extra, q.degree(), q(1)))
    print("Exact positive overhead through 230 at", bad, file=sys.stderr)
    mu = [0, 1]
    for n in range(2, 794):
        mu.append(-sum(mu[d] for d in range(1, n) if n % d == 0))
    assert sum(mu) == 0 and sum(mu[:397]) == 2
    # At D=793 the first terms of P_D are 1 + z - z^2.
    print("Checked M(793) = 0 and M(396) = 2.", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--design", type=int, help="Output integer weights, one per tick")
    parser.add_argument("--sample", type=int, help="For --design, output this many draws")
    parser.add_argument("--seed", type=int, default=23)
    parser.add_argument("--test-universal", action="store_true")
    args = parser.parse_args()
    if args.design is None:
        bound()
        small_table()
        if args.test_universal:
            for D in (2, 5, 23, 31, 40, 95, 128, 220, 625):
                u = universal(D)
                weights(u, D)
                print("Universal construction", D, u.degree(), file=sys.stderr)
        return

    D = args.design
    if D < 1:
        parser.error("The largest clock must be positive")
    if D <= 230:
        q = shortest(D, prod((Poly.cyclotomic(k) for k in range(2, D+1)), start=ONE))
    else:
        q = universal(D)
    a = weights(q, D)
    print("Span", len(a)-1, "total weight", sum(a), file=sys.stderr)
    if args.sample is None:
        for v in a:
            print(v)
    else:
        cum = list(accumulate(a))
        rng = random.Random(args.seed)
        for _ in range(args.sample):
            print(bisect_right(cum, rng.randrange(cum[-1])))


if __name__ == "__main__":
    main()
