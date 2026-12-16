"""Finite checks for the dimension and almost-every-rate drafts.

Run with plain Python 3.10+ and assertions enabled. Use integer arithmetic
for the mixed spectra, counts and log-rate cells. Only the table and the
finite stress test of the concavity inequality use floating point.
"""
from bisect import bisect_right
from fractions import Fraction
from itertools import product
from math import factorial, isqrt, log, prod


def root_floor(n, k):
    """Floor of the positive kth root, exactly."""
    lo, hi = 0, 1 << ((n.bit_length() + k - 1) // k)
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m**k <= n:
            lo = m
        else:
            hi = m
    return lo


def check_mixed():
    """All 4^4 assignments to the first four primes.

    Each state is unchanged, deleted, replaced by a square root, or
    replaced by a cube root. All numerical cutoffs can be compared after
    raising scales to the sixth power. No estimate on real radicals.
    """
    first = (2, 3, 5, 7)
    limit = 120
    matches = count_checks = 0
    for choices in product((1, 0, 2, 3), repeat=len(first)):
        deleted = [p for p, j in zip(first, choices) if j == 0]
        roots = [(p, j) for p, j in zip(first, choices) if j > 1]
        scales = {1: 1}
        for p, j in zip(first, choices):
            digits = [(p**(6*i//j), 1) for i in range(j)] if j else [(1, 1), (p**6, -1)]
            size = len(scales) * len(digits)
            scales = {s*r: a*b for s, a in scales.items() for r, b in digits}
            assert len(scales) == size
        for s, sign in scales.items():
            # First-order harmonic match with every possible scale t.
            weight = Fraction()
            for t, c in scales.items():
                h = root_floor(t // s, 6)
                if h and h**6 * s == t:
                    weight += Fraction(sign * c, h)
                    matches += 1
            assert weight == prod(Fraction(p - 1, p) for p in deleted if s % p)
        # Independent enumeration of full exponents, keeping the ordinary
        # integer part free of ALL the changed primes.
        ordinary = [n**6 for n in range(1, limit + 1)
                    if all(n % p for p, j in zip(first, choices) if j != 1)]
        for p, j in roots:
            powers = [1]
            while powers[-1] * p**(6//j) <= limit**6:
                powers.append(powers[-1] * p**(6//j))
            ordinary = [n*r for n in ordinary for r in powers if n*r <= limit**6]
        ordinary.sort()
        assert len(ordinary) == len(set(ordinary))
        for x in range(1, limit + 1):
            total = sum(c*root_floor(x**6 // s, 6) for s, c in scales.items())
            assert total == bisect_right(ordinary, x**6)
            count_checks += 1
    print("256 mixed systems:", count_checks, "counts,", matches, "exact harmonic matches")


def check_overlap():
    trials = 0
    for k, w in [(2, 1)] + [(j, j) for j in range(2, 33)]:
        critical = log(k) / log(1+w)
        for i in range(5, 101):
            b = i*critical/100
            d = w / (k**(1/b) - 1)
            for j in range(1, 101):
                r = j/100
                assert 1 + (k-1)*(d*r)**b + 1e-12 >= (1+w*r)**b
                trials += 1
    print("Overlap inequality grid:", trials, "floating comparisons")
    for b in [1/3, 1/2, 3/5, log(2)/log(3), 3/4]:
        print(f"b = {b:.8f}    dimension = {min(1, 2/(2**(1/b)-1)):.8f}")


def prime_table(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(n)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((n - p*p)//p + 1)
    return [p for p, flag in enumerate(sieve) if flag]


def inverse_floor(m, n):
    """Floor of (exp(m/n)-1)^(-2), proven by rational enclosures."""
    assert 0 < 2*m < n
    # Enclose exp(x)-1 by the eighth partial sum and that sum plus
    # twice the next term. Common denominator 9! n^9.
    den = factorial(9)*n**9
    low = sum((factorial(9)//factorial(i))*m**i*n**(9-i) for i in range(1, 9))
    high = low + 2*m**9
    a, b = den**2 // high**2, den**2 // low**2
    assert a == b
    # The inequalities used for the exponential are strict.
    return a


def check_cells(primes, u, v):
    """z=1/u, z'=1/v. Cells have length z'/4 exactly."""
    assert 4*v % u == 0
    cells = 4*v // u
    counts = []
    for i in range(cells):
        # l=(cells+i)/(4v). Invert the two endpoints of (1) in
        # almost-every-counting-rate.md. Neither inverse is integral.
        a = inverse_floor(cells + i - 4, 4*v)
        b = inverse_floor(cells + i - 7, 4*v)
        assert 0 < a <= b < primes[-1]
        counts.append(bisect_right(primes, b) - bisect_right(primes, a))
    bad = sum(c < 2 for c in counts)
    print(f"1/{u} -> 1/{v}: {cells} cells, {bad} bad, minimum {min(counts)} primes")
    return bad, min(counts)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    check_mixed()
    check_overlap()
    table = prime_table(700_000)
    assert check_cells(table, 40, 800) == (0, 2)
    assert check_cells(table, 800, 1_000_000) == (0, 2)
    assert check_cells(table, 800, 1_280_000) == (1, 1)
    assert check_cells(table, 800, 1_600_000) == (10, 0)
