"""Exact finite checks for the two rigidity notes. Run with Python 3.10+.

The analytic arguments do not rely on these tests. Only the last printed
column pair is rounded, after exact integer comparisons at all jump points.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt


def primes(n):
    return [k for k in range(2, n + 1) if all(k % d for d in range(2, isqrt(k) + 1))]


def all_products(bases, limit):
    """Count formal products in sixth powers, so that roots cost no rounding."""
    counts = Counter({1: 1})
    for b in bases:
        for u, count in list(counts.items()):
            u *= b
            while u <= limit:
                counts[u] += count
                u *= b
    return counts


def remove_factors(counts, bases, limit):
    """Ordinary Mobius division of the measured list, up to the stated limit."""
    out = Counter(counts)
    for b in bases:
        for u, count in list(out.items()):
            if u * b <= limit and count:
                out[u * b] -= count
                if not out[u * b]:
                    del out[u * b]
    return out


def finite_polynomials():
    # Four initial primes. 0 deletes, 1 retains, 2 takes square root, 3 cube root.
    n = 128
    limit = n**6
    ps = primes(n)
    checked = 0
    for choices in product(range(4), repeat=4):
        labels = [p**6 for p in ps[4:]]
        prediction = Counter({1: 1})
        for p, k in zip(ps, choices):
            if k:
                labels.append(p**(6//k))
                factor = [(p**(6*j//k), 1) for j in range(k)]
            else:
                factor = [(1, 1), (p**6, -1)]
            following = Counter()
            for b, sign in factor:
                for u, value in prediction.items():
                    if u * b <= limit:
                        following[u * b] += value * sign
            prediction = following
        measured = all_products(labels, limit)
        recovered = remove_factors(measured, [p**6 for p in ps], limit)
        assert all(c == 1 for c in measured.values())
        assert prediction == recovered, choices
        checked += 1
    print(f"{checked} finite polynomial identities through x={n}")


def harmonics(a, b, m):
    """Check Riesz frequencies on the common period for a nonintegral rational."""
    freq = [b**i * a**(m-1-i) for i in range(m)]
    hits = 0
    tested = 0
    for e in product((-1, 0, 1), repeat=m):
        s = sum(x*y for x, y in zip(e, freq))
        if not s:
            assert not any(e)
            continue
        tested += 1
        for j, v in enumerate(freq):
            if s % v == 0:
                assert abs(s) == v and e[j] != 0 and sum(map(abs, e)) == 1
                hits += 1
    assert tested == 3**m - 1 and hits == 2*m
    print(f"q={a}/{b}, m={m}: {tested} nonconstant choices, {hits} singleton matches")


def counting_error(max_power=20):
    """Delete 2 and 3, add 3/2. Sweep all real cutoffs via a common denominator."""
    X = 1 << max_power
    m = 0
    while 3**(m+1) <= X * 2**(m+1):
        m += 1
    den = 1 << m
    jumps = []
    for j in range(m+1):
        step = 3**j * 2**(m-j)
        limit = X * den // step
        for r in (1, 5):
            jumps.extend(range(r * step, (limit+1) * step, 6 * step))
    jumps.sort()
    assert all(a < b for a, b in zip(jumps, jumps[1:]))
    i = 0
    print("interval right end, product count, inf and sup of N(x)-x on [X/2,X]")
    for power in range(1, max_power+1):
        x = 1 << power
        left = den * (x//2)
        right = den * x
        while i < len(jumps) and jumps[i] <= left:
            i += 1
        lo = hi = i*den - left
        while i < len(jumps) and jumps[i] <= right:
            lo = min(lo, i*den - jumps[i])
            hi = max(hi, (i+1)*den - jumps[i])
            i += 1
        lo = min(lo, i*den - right)
        # Independently evaluate the periodic count at the endpoint.
        direct = 0
        for j in range(m+1):
            y = x*2**j // 3**j
            direct += y - y//2 - y//3 + y//6
        assert i == direct
        if power % 4 == 0:
            a, b = Fraction(lo, den), Fraction(hi, den)
            print(f"{x:7d}  {i:7d}  {float(a):+10.6f}  {float(b):+10.6f}")
    assert i == len(jumps)


if __name__ == "__main__":
    finite_polynomials()
    harmonics(3, 2, 12)
    harmonics(4, 3, 9)
    harmonics(11, 7, 8)
    counting_error()
