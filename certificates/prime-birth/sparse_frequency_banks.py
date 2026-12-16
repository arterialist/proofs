"""A sparse set of two-prime periods, with exact integer frequency counts."""

from collections import Counter
from fractions import Fraction as F
from math import isqrt, prod

from frequency_layers import full_histogram, full_layer, power_le, spectrum_by_addition
from power_prices import primes


def select(n, extra=None):
    ps = primes(n)
    lo = [p for p in ps if p*p <= n < p**3]
    hi = [q for q in ps if q > isqrt(n)]
    allowed = len(lo) if extra is None else min(extra, len(lo))
    left, right = 0, min(allowed, len(hi)) + 1
    while left+1 < right:
        k = (left+right)//2
        if all(p*hi[k-1-i] <= n for i, p in enumerate(lo[:k])):
            left = k
        else:
            right = k
    pairs = list(zip(lo[:left], hi[:left][::-1]))
    base = [power_le(p, n) for p in ps]
    return base, pairs


def convolve(a, b, limit):
    c = [0]*min(limit+1, len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i+j < len(c):
                c[i+j] += x*y
    return c


def layer_counts(n, extra=None, depth=3):
    """Integer counts for the top layer and the next 'depth' layers.

    Multiply polynomials in a balanced tree. z^r counts frequencies that
    save r readings compared to the full number of primary coordinates.
    """
    base, pairs = select(n, extra)
    used = {q for p, q in pairs} | {p*p for p, q in pairs}
    polys = [[q-1, 1] for q in base if q not in used]
    for p, q in pairs:
        total = p*p*q
        need_both = (p*p-p)*(q-1)
        polys.append([need_both, total-need_both-1, 1])
    while len(polys) > 1:
        if len(polys) % 2:
            polys.append([1])
        polys = [convolve(polys[i], polys[i+1], depth) for i in range(0, len(polys), 2)]
    return polys[0][:depth+1]


def audit():
    for n in range(2, 51):
        bb, pp = select(n)
        h = len(bb)
        joint = full_histogram(n)
        all_periods = Counter()
        for (separate, bundle), how_many in joint.items():
            all_periods[h-bundle] += how_many
        last = 0
        for b in range(len(pp)+1):
            base, pairs = select(n, b)
            hist = layer_counts(n, b, h)
            assert sum(hist) == prod(base)
            for j, _ in enumerate(hist):
                assert sum(hist[:j+1]) >= sum(all_periods[k] for k in range(j+1))
            if b:
                assert hist[0] <= last
            last = hist[0]
            if n <= 12:
                ranks = spectrum_by_addition(n, base+[p*q for p, q in pairs])
                assert Counter(h-v for v in ranks.values()) == dict(enumerate(hist))
    print("All budgets checked through N=50. Direct frequency sums through 12.")
    print("N | base + added | top fractions, base, matched, all | top two matched")
    for n in (14, 24, 30, 49, 100, 256, 1000, 10000, 100000):
        base, pairs = select(n)
        hist = layer_counts(n, depth=1)
        a, u, _ = full_layer(n)
        matched = F(hist[0], prod(base))
        assert a * prod(F(p, p+1) for p, q in pairs) == matched
        assert u <= matched <= a
        print(n, len(base), len(pairs),
              *(f"{float(r):.8f}" for r in (a, matched, u, F(sum(hist), prod(base)))))
        if n <= 100:
            print("extra periods", [p*q for p, q in pairs])


if __name__ == "__main__":
    audit()
