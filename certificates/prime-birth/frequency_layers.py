"""Exact frequency layers for two families of periodic measurements.

Python 3.10+. No third-party imports. Run with assertions enabled.
"""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod

from power_prices import primes
from which_remainder import maximal_powers


def power_le(p, x):
    r = 1
    while r <= x//p:
        r *= p
    return r


def full_layer(n, ps=None):
    """Exact fractions for maximal powers only and for all the periods.

    Count integer characters instead of iterating through an exponential orbit.
    """
    ps = primes(n) if ps is None else ps[:bisect_right(ps, n)]
    cut = isqrt(n)
    idx = bisect_right(ps, cut)
    low = [(p, power_le(p, n), power_le(p, cut)) for p in ps[:idx]]
    high = ps[idx:]
    common = prod(p-1 for p in high)
    orbit = prod(high) * prod(q for p, q, r in low)
    axes = common * prod(q-1 for p, q, r in low)
    combined = common * prod(q-r for p, q, r in low)
    # At most one local order may be <= sqrt(n). Its partner would have to
    # exceed n/r. A prime immediately after sqrt(n) already restricts r.
    correction = 0
    for p, q, r in low:
        while r > 1 and r*high[0] > n:
            ways = r - r//p
            for s, v, _ in low:
                if s != p:
                    ways *= v - power_le(s, n//r)
            correction += ways
            r //= p
    combined += correction * common
    assert 0 < combined <= axes <= orbit
    return F(axes, orbit), F(combined, orbit), F(correction*common, orbit)


def spectrum_by_addition(n, periods):
    """Independent calculation using only sums of character indices modulo L."""
    size = lcm(*range(1, n+1))
    letters = set().union(*(range(0, size, size//d) for d in periods))
    depth = {0: 0}
    layer = {0}
    step = 0
    while len(depth) < size:
        step += 1
        layer = {(a+b) % size for a in layer for b in letters} - depth.keys()
        assert layer
        for k in layer:
            depth[k] = step
    return depth


def periods_needed(n):
    """Minimum number of factors to make each order via lcm closure."""
    rank = {1: 0}
    for d in range(2, n+1):
        for u, cost in list(rank.items()):
            v = lcm(u, d)
            rank[v] = min(rank.get(v, n+1), cost+1)
    return rank


def full_histogram(n, check_add=False):
    """Joint census, no asymptotic formula. Weights use Euler's totient."""
    ps, qs = primes(n), maximal_powers(n)
    size = prod(qs)
    rank = periods_needed(n)
    ways = Counter()
    for d, needed in rank.items():
        phi, separate = d, 0
        for p in ps:
            if d % p == 0:
                phi -= phi//p
                separate += 1
        ways[separate, needed] += phi
    assert sum(ways.values()) == size
    if check_add:
        axes = spectrum_by_addition(n, qs)
        bundle = spectrum_by_addition(n, range(1, n+1))
        assert ways == Counter((axes[k], bundle[k]) for k in range(size))
        for k in range(size):
            order = size // gcd(k, size)
            assert rank[order] == bundle[k]
    h = len(ps)
    a = sum(count for (i, j), count in ways.items() if i == h)
    b = sum(count for (i, j), count in ways.items() if j == h)
    assert (F(a, size), F(b, size)) == full_layer(n)[:2]
    return ways


def test():
    for n in range(2, 51):
        full_histogram(n, check_add=n <= 12)
    print("49 exact order censuses. Direct Fourier additions through N=12.")
    n = 14
    joint = full_histogram(n)
    h = len(primes(n))
    print("14 periods. Numbers of frequencies first appearing at each degree.")
    for i in range(h+1):
        print(i, *(sum(w for k, w in joint.items() if k[j] == i) for j in (0, 1)))
    print("N | individual powers | every period | one small component")
    for n in (6, 9, 12, 14, 20, 25, 30, 49, 100, 256, 1000, 10000, 100000):
        print(n, *(f"{float(z):.8f}" for z in full_layer(n)))


if __name__ == "__main__":
    test()
