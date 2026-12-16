"""Check the exact first different integer reading between two product counts.

Only standard Python and integer/rational arithmetic. No probable-prime tests.
Run in normal mode so that all assertions execute.
"""
from math import gcd, isqrt, prod

from many_prime_paths import P, Y4, prime, target


A = 371608932331963783
B = 371608932331963789
COMMON = (10477, 19225981)
U = (1, *COMMON, prod(COMMON))
SPLIT = 42380427149455
CERTIFICATES = {
    A: (5, {2: 1, 3: 2, 61: 1, 5541517: 1, 61073827: 1}),
    B: (2, {2: 2, 3: 1, 7: 2, 11: 1, 157: 1, 179: 1, 2044388597: 1}),
}
BRACKETS = [
    (41217924997992, 67615, 1162502151463, 1907),
    (5303718555382, 85, 62833465709055, 1007),
    (539931538346141, 202, 408958046371087, 153),
    (4103902720787923, 15, 6292650838541482, 23),
]


def primality():
    assert P == 101 and len({P, *COMMON, A, B}) == 5
    assert all(prime(x) for x in (P, *COMMON))
    for r in (A, B):
        base, factors = CERTIFICATES[r]
        assert prod(q**e for q, e in factors.items()) == r-1
        assert pow(base, r-1, r) == 1
        for q in factors:
            assert prime(q) and pow(base, (r-1)//q, r) != 1
        t = target(COMMON+(r,))
        assert t >= Y4 > 10**38
        print("prime", r, "next target >", t)


def count(x, r):
    result = 0
    for u in U:
        for v in (1, r):
            m = isqrt(x*x//(u*v))
            result += m-m//P
    return result


def bracket_checks():
    """Certify the least numerator in each open interval, allowing any denominator."""
    result = []
    assert len(U) == len(BRACKETS)
    for u, (a, b, c, d) in zip(U, BRACKETS):
        assert min(a, b, c, d) > 0 and b*c-a*d == 1
        assert a*a < u*A*b*b and u*B*d*d < c*c
        j, n = a+c, b+d
        assert u*A*n*n < j*j < u*B*n*n
        assert gcd(n, P) == 1
        result.append((j, n, u))
        print("radicand multiplier", u, "first cutoff", j, "integer multiplier", n)
    return result


def independent_scan():
    """Check every multiplier that can have arrived by SPLIT in the earlier system."""
    arrivals = []
    checked = 0
    for u in U:
        for n in range(1, isqrt(SPLIT**2//(u*A))+1):
            if n % P == 0:
                continue
            checked += 1
            x, y = (isqrt(n*n*u*r)+1 for r in (A, B))
            if x != y:
                arrivals.append((x, y, n, u))
    print("independent scan of", checked, "potentially distinguishing products")
    return arrivals


def main():
    if not __debug__:
        raise RuntimeError("use Python without -O")
    primality()
    assert min(bracket_checks()) == (SPLIT, 69522, 1)
    assert independent_scan() == [(SPLIT, SPLIT+1, 69522, 1)]
    for step in range(-3, 4):
        x = SPLIT+step
        a, b = count(x, A), count(x, B)
        assert (a, b) == (x-(step < 0), x-(step <= 0))
        print(x, a, b)
    for r in (A, B):
        digits = isqrt(69522**2*r*10**30)-SPLIT*10**15
        print("offset from first cutoff, in units of 10^-15, in", (digits, digits+1))


if __name__ == "__main__":
    main()
