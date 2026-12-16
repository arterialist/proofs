"""Finite arithmetic checks for the two-halves RH criterion.

Python 3 with NumPy. All printed energies are floating-point illustrations.
The early partial sums are also enclosed with rational arithmetic using exact
integer m-th roots. The proof of the infinite statement is in the linked note.
"""
from argparse import ArgumentParser
from fractions import Fraction
from math import gamma, isqrt, pi, sin

import numpy as np


def prime_list(limit):
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p::p] = False
    return np.flatnonzero(sieve)


def weights(limit, primes, kappa):
    g = np.ones(limit + 1)
    g[0] = 0
    for p in primes:
        g[p::p] *= -np.expm1(-kappa * np.log(float(p)))
    return g


def differences(g):
    cumulative = np.cumsum(g)
    return cumulative - 2 * cumulative[np.arange(len(g)) // 2]


def energy_formula(alpha):
    """Infinite energy if the Mellin transform has no uncancelled poles."""
    factor = pi**(alpha - 1) / (4 * gamma(alpha) * sin(pi * alpha / 2))
    return factor * (4**alpha + 4 * 2**alpha + 4 - 4 * 3**alpha)


def root_interval(n, degree, bits=64):
    """Enclose n^(-1/degree) between successive dyadic rationals."""
    scale = 1 << bits
    lo, hi = 0, scale + 1
    target = scale**degree
    while hi - lo > 1:
        middle = (lo + hi) // 2
        if middle**degree * n <= target:
            lo = middle
        else:
            hi = middle
    assert lo**degree * n <= target < hi**degree * n
    return Fraction(lo, scale), Fraction(hi, scale)


def certified_prefix(limit, m):
    """Bound the exact energy of the prefix independent of RH."""
    primes = [int(p) for p in prime_list(limit)]
    roots = [None] + [root_interval(j, m) for j in range(1, limit + 2)]
    lo = [Fraction(0)]
    hi = [Fraction(0)]
    for n in range(1, limit + 1):
        a = b = Fraction(1)
        for p in primes:
            if n % p == 0:
                x, y = roots[p]
                a *= 1 - y
                b *= 1 - x
        lo.append(lo[-1] + a)
        hi.append(hi[-1] + b)
    lower = upper = Fraction(0)
    for j in range(1, limit + 1):
        w_lo = lo[j] - 2 * hi[j // 2]
        w_hi = hi[j] - 2 * lo[j // 2]
        min_sq = 0 if w_lo <= 0 <= w_hi else min(w_lo**2, w_hi**2)
        max_sq = max(w_lo**2, w_hi**2)
        a, b = roots[j]
        u, v = roots[j + 1]
        lower += max(0, a**(m-1) - v**(m-1)) * min_sq
        upper += (b**(m-1) - u**(m-1)) * max_sq
    assert 0 <= lower <= upper < 1, (m, limit)
    return lower, upper


def run(limit, degrees, prefix):
    primes = prime_list(limit)
    x = np.arange(1, limit + 1, dtype=float)
    print("m  alpha      prefix        finite energy   closed form    remainder if RH")
    for m in degrees:
        alpha = 1 - 1/m
        g = weights(limit, primes, 1/m)
        w = differences(g)
        # Avoid subtracting nearly equal powers in the probability mass.
        prob = x**(-alpha) * (-np.expm1(-alpha * np.log1p(1/x)))
        summands = prob * w[1:]**2
        partial = summands[:prefix].sum()
        a, b = certified_prefix(prefix, m)
        assert b - a < Fraction(1, 10**10)
        assert float(a) - 1e-12 <= partial <= float(b) + 1e-12
        energy = summands.sum()
        formula = energy_formula(alpha)
        print(f"{m:2}  {alpha:.6f}   {partial:.9f}   {energy:.9f}     "
              f"{formula:.9f}    {formula-energy:.8f}")
    print(f"Rational enclosures for j <= {prefix} have width below 1e-10.")
    print(f"Floating sums for j <= {limit:,}. No infinite-sum test is certified.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=1_000_000)
    parser.add_argument("--prefix", type=int, default=128)
    parser.add_argument("--degrees", type=int, nargs="+", default=[2, 3, 4, 5, 10, 20, 50])
    args = parser.parse_args()
    if args.limit < args.prefix or args.prefix < 1 or min(args.degrees) < 2:
        parser.error("Require 1 <= prefix <= limit and all degrees >= 2")
    run(args.limit, args.degrees, args.prefix)
