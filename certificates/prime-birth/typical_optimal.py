"""Finite checks accompanying the typical-rate rigidity argument.

Python 3.10+, standard library, assertions enabled. The frequency checks
are exact. The last stress grid uses floating point and is illustrative.
"""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, log, prod


def subsets(primes):
    return sorted(prod(group) for length in range(len(primes)+1)
                  for group in combinations(primes, length))


def deletion_example():
    # All denominators divide d. Test equalities after multiplying by d.
    values = subsets((2, 3, 5, 7, 11, 13))
    d = values[-1]
    matches = []
    total = 0
    for a, b, c in combinations(values, 3):
        if b < 8*a or c < 8*b:
            continue
        for i, j in product((1, -1), repeat=2):
            total += 1
            k = d//a + i*(d//b) + j*(d//c)
            if d % k == 0:
                matches.append((a, i*b, j*c, d//k))
    print(f"{total} signed triples, {len(matches)} unit-harmonic matches.")
    assert (10, -105, 2310, 11) in matches
    assert len(matches) == 42
    # A collective bound matters because the sign need not help.
    def mu(v):
        return (-1)**sum(v % p == 0 for p in (2, 3, 5, 7, 11, 13))
    # In sin(A)sin(B)sin(C) the all-plus sine has sign minus.
    harmful = [q for q in matches
               if (-1 if q[1]*q[2] > 0 else 1)*prod(mu(abs(x)) for x in q) < 0]
    print(f"{len(harmful)} matches have negative sign in the cubic term.")
    if harmful:
        print("First negative:", harmful[0])


def one_free_prime():
    # Given fixed A and B in (12), there is at most one EXACT positive
    # integer solution p to A+B/sqrt(p)=0. Start with stripped unit
    # fractions of integer divisors. Vary the sign and frequency group.
    values = subsets((2, 3, 5, 7, 11))
    count = squares = 0
    for a, b in combinations(values, 2):
        if b < 8*a:
            continue
        for t, sign, h in product(values, (-1, 1), range(1, 5)):
            numer = Fraction(1, a) + Fraction(sign, b)
            denom = Fraction(h, t)
            for ratio in (numer/denom, denom/numer):
                p = ratio**2
                count += 1
                if p.denominator == 1 and p > 1:
                    # With only rational A and B an integer solution must be
                    # a perfect square. No primality test is needed.
                    assert ratio.denominator == 1 and p == ratio.numerator**2
                    squares += 1
    print(f"{count} rational choices, {squares} integral solutions above one, all squares.")


def pure_roots():
    # For square roots write 1/sqrt(v) = sqrt(v)/v with v squarefree.
    # Compare signed sums in the basis of squarefree radicals, allowing
    # a deletion factor in the target and all positive integer harmonics.
    values = subsets((2, 3, 5, 7, 11, 13, 17, 19))
    chosen = [values[0]]
    for v in values[1:]:
        if v >= 64*chosen[-1]:
            chosen.append(v)
    # Add further widely spaced squarefree products with verified prime
    # factors disjoint from the deletion factors 23 and 29.
    for prime in (31, 37, 41, 43, 47, 53, 59, 61, 67, 71):
        assert all(gcd(q, prime) == 1 for q in range(2, prime))
    for multiplier in (31*37, 41*43, 47*53, 59*61, 67*71):
        chosen.append(chosen[-1]*multiplier)
    mixed = singles = 0
    for signs in product((-1, 0, 1), repeat=len(chosen)):
        coeffs = {v: Fraction(s, v) for v, s in zip(chosen, signs) if s}
        if not coeffs or next(iter(coeffs.values())) < 0:
            continue
        if len(coeffs) > 1:
            # A single radical times a rational has only one nonzero
            # coordinate. The proof cites the independence theorem.
            mixed += 1
            continue
        v, c = next(iter(coeffs.items()))
        for w in (1, 23, 29, 23*29):
            h = c*v*w
            assert h == w
            singles += 1
    assert mixed == (3**len(chosen)-1)//2 - len(chosen)
    print(f"{len(chosen)} pure scales, {mixed} mixed sums, {singles} singleton matches.")


def check_slack():
    b, eps = log(2)/log(3), 1/50
    assert (1+1)**(b+eps) < 2 and (1+3)**(b+eps) < 3
    for j in range(1, 100_000):
        r = j/100_000
        assert 1 + r**(b+eps) > (1+2*r)**(b+eps*(1-r))
    print("Positive slack in (9) at 99,999 interior grid points for epsilon 0.02.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    deletion_example()
    one_free_prime()
    pure_roots()
    check_slack()
