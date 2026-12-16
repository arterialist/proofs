"""Verify the scale tensor against exact sawtooth integration and digit enumeration.

Only the numerical examples are tested. Standard library, Python 3.10+.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, prod


def kappa(p, k, m):
    if k == 0:  # deleted outright
        return F(1) if not m else -F(p-1, 2*p**abs(m))
    h, r = divmod(m, k)
    return F(k-r, k*p**abs(h))+F(r, k*p**abs(h+1))


@lru_cache(None)
def direct(d, ratio):
    """Integrate the two staircase errors over a common period, without Fourier sums."""
    a, b = ratio.numerator, ratio.denominator
    n = a*b*d
    phi = sum(gcd(j, d) == 1 for j in range(1, d+1))
    # At step i the two arguments are i/b and i/a. Store the two values
    # multiplied by 2bd and 2ad, using the midpoint of the step.
    h = k = result = 0
    shift = int(d == 1)
    for i in range(n):
        if i and i % b == 0 and gcd(i//b, d) == 1:
            h += 1
        if i and i % a == 0 and gcd(i//a, d) == 1:
            k += 1
        u = (2*h+shift)*b*d-(2*i+1)*phi
        v = (2*k+shift)*a*d-(2*i+1)*phi
        result += 3*u*v+phi*phi  # correction from integrating the product of the slopes
    return F(result, 12*a*b*d*d*n)


def check_periods():
    n = 0
    for deleted in ((), (2,), (3,), (2, 3), (2, 5), (2, 3, 5), (3, 7)):
        d = prod(deleted)
        for a, b in product(range(1, 19), repeat=2):
            if gcd(a, b) != 1:
                continue
            expected = F(1, 12*a*b)
            for p in deleted:
                expected *= F(2*(p-1), p)
                if (a*b) % p == 0:
                    expected *= -F(p-1, 2)
            assert direct(d, F(a, b)) == expected, (d, a, b)
            n += 1
    return n


def check_tensor():
    measurements = 0
    ps = (2, 3, 5)
    for ks in ((0, 1, 2), (3, 0, 2), (2, 3, 2), (1, 4, 1), (2, 2, 0)):
        d = prod(p for p, k in zip(ps, ks) if not k)
        digits = list(product(*(range(max(k, 1)) for k in ks)))
        # Use a finer grid than all the allowed exponents at each prime,
        # including magnifications that should give zero.
        for exp in product(range(-3, 4), repeat=len(ps)):
            scales = tuple(F(e, 2*max(k, 1)) for e, k in zip(exp, ks))
            value = F(0)
            total = 0
            for u, v in product(digits, repeat=2):
                powers = [x+F(j-i, max(1, k))
                          for x, k, i, j in zip(scales, ks, u, v)]
                if any(x.denominator != 1 for x in powers):
                    continue
                ratio = prod(F(p)**int(x) for p, x in zip(ps, powers))
                value += direct(d, ratio)
                total += 1
            actual = value/(len(digits)*direct(d, F(1)))
            expected = (F(0) if any(e % 2 for e in exp) else
                        prod(kappa(p, k, e//2) for p, k, e in zip(ps, ks, exp)))
            assert actual == expected, (ks, exp, actual, expected)
            assert total == (len(digits) if expected else 0)
            measurements += 1
    return measurements


if __name__ == "__main__":
    print("exact integrals:", check_periods())
    print("three-coordinate comparisons:", check_tensor())
