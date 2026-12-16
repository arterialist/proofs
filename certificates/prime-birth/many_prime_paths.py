"""Finite checks on many-arithmetics-with-one-count.md. Standard Python only.

This checks rational inequalities, scans two small levels of a rounded example
and verifies a finite continuation. It does not verify the asymptotic proof.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt, prod

SCALE = 1 << 320
P = 101
Y2 = 15_848_932
Y3 = 366_435_295_565_222_100
Y4 = 4_495_669_260_117_125 * 10**24


def inequalities():
    # 2 lambda^2 - 5 lambda + 1 = 0 at the larger root.
    low, high = Q(22807, 10000), Q(22808, 10000)
    poly = lambda t: 2*t*t-5*t+1
    assert poly(low) < 0 < poly(high) and low > 2
    amin, amax = (3-high)/2, (3-low)/2
    mmin, mmax = low-2, high-2
    assert Q(1, 3) < amin < amax < Q(1, 2)
    assert 0 < mmin < mmax < Q(3, 10) < Q(1, 3)
    assert low**2 > 5  # child coincidence implies error o(1/Y)
    assert (low-1)*Q(3, 10) > amax
    assert Q(3, 2)*(low-1) > high*amax
    assert Q(6, 5) > Q(9, 5)*amax
    assert Q(3, 5) > Q(9, 5)*mmax
    for t in [low, high, Q(5, 2)]:
        a, m = (3-t)/2, t-2
        assert 2*(m*t-m-a) == poly(t)
    print("quadratic and strict exponent inequalities passed")


def prime(n):
    if n <= 1:
        return False
    if n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n)+1, 2))


@lru_cache(maxsize=4096)
def factor(n):
    """Rational bounds on 1+1/sqrt(n)."""
    b = isqrt(n*SCALE*SCALE)
    return 1+Q(SCALE, b+1), 1+Q(SCALE, b)


def residual(path):
    low, high = Q(P, P-1), Q(P, P-1)
    for r in path:
        a, b = factor(r)
        low, high = low/b, high/a
    assert low > 1
    return low, high


def integer_part(low, high):
    value = int(low)
    assert value < low <= high < value+1
    return value


def target(path):
    a, b = residual(path)
    return integer_part(1/(b-1)**2, 1/(a-1)**2)


def transition(path, child):
    """Floor of the real next prime location giving the specified child."""
    a, b = residual(path)
    c, d = factor(child)
    assert a > d
    return integer_part((c/(b-c))**2, (d/(a-d))**2)


def scan(paths, band, gap):
    intervals = [range(transition(p, 2*band)+1, transition(p, band)+1) for p in paths]
    total = sum(map(len, intervals))
    result = sorted((target(p+(r,)), p+(r,)) for p, interval in zip(paths, intervals)
                    for r in interval if prime(r))
    assert all(band <= t < 2*band for t, _ in result)
    assert len(result) > 1
    # A difference of d between floors gives a strict real lower bound d-1.
    separation = min(y[0]-x[0]-1 for x, y in zip(result, result[1:]))
    near = sum(y[0]-x[0]-1 < gap for x, y in zip(result, result[1:]))
    print("band", band, "integers", total, "prime choices", len(result),
          "separation >", separation, "adjacent pairs not certified apart", near)
    return [p for _, p in result]


def levels():
    assert prime(P)
    first = scan([()], Y2, 105)
    second = scan(first, Y3, 3_308_254)
    return first, second


def continued(second):
    witnesses = [
        ((10477, 19225981), 371608932331953713, 5,
         {2: 4, 11: 1, 463: 1, 23333: 1, 195443803: 1}),
        ((10429, 23606309), 385873010990125993, 10,
         {2: 3, 3: 5, 23: 1, 43: 1, 286513: 1, 700499: 1}),
    ]
    for path, n, base, factors in witnesses:
        assert path in second and prod(q**e for q, e in factors.items()) == n-1
        # The base has exact multiplicative order n-1, proving primality.
        assert pow(base, n-1, n) == 1
        for q in factors:
            assert prime(q) and pow(base, (n-1)//q, n) != 1
        t = target(path+(n,))
        assert Y4 <= t < 2*Y4
        # Uniform discrepancy with floor(x) through 10^19.
        assert Q(8*(P-1), P) < 8 and Q(10**19, isqrt(Y4)) < 1
        print("example", *path, n, "next target in", (t, t+1))


if __name__ == "__main__":
    inequalities()
    _, paths = levels()
    continued(paths)
