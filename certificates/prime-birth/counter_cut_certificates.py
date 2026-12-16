"""Exact finite certificates for the limiting counter-correction linear program.

Candidate row and cut indices were located numerically. Verification below
does not call an optimizer. Fraction arithmetic checks the matching primal
and dual solutions. Rational bounds certify every logarithmic inequality.
"""

from fractions import Fraction as F
from functools import cache
from math import lcm


def small_log(z, n=30):
    # 0 <= z <= 1/3. Bound log((1+z)/(1-z)) by the positive atanh series.
    assert 0 <= z <= F(1, 3)
    lo = 2 * sum(z**k / k for k in range(1, 2*n, 2))
    hi = lo + 2 * z**(2*n+1) / ((2*n+1) * (1-z*z))
    return lo, hi


@cache
def log_bounds(m):
    h = m.bit_length() - 1
    a, b = small_log(F(1, 3))
    c, d = small_log(F(m - 2**h, m + 2**h))
    return h*a+c, h*b+d


def compare(coef, base):
    """Sign of a rational combination of logs. Eliminate exact zeros first."""
    powers = {}
    for c, m in zip(coef, base, strict=True):
        p = 2
        while m > 1:
            while not m % p:
                powers[p] = powers.get(p, 0) + c
                m //= p
            p += 1
    lo = hi = F(0)
    for p, c in powers.items():
        a, b = log_bounds(p)
        lo += min(c*a, c*b)
        hi += max(c*a, c*b)
    if lo == hi == 0:
        return 0
    assert lo > 0 or hi < 0, (lo, hi)
    return 1 if lo > 0 else -1


def invert(a):
    n = len(a)
    m = [row + [F(i == j) for j in range(n)] for i, row in enumerate(a)]
    for j in range(n):
        i = next(i for i in range(j, n) if m[i][j])
        m[i], m[j] = m[j], m[i]
        m[j] = [v / m[j][j] for v in m[j]]
        for i in range(n):
            if i != j:
                m[i] = [t - m[i][j]*u for t, u in zip(m[i], m[j])]
    return [row[n:] for row in m]


def dot(a, b):
    return sum(t*u for t, u in zip(a, b, strict=True))


def price(i):
    return lcm(*range(1, i+1))


def verify(alpha, k, rows, cuts):
    assert 0 < alpha < F(1, 2) and F(1, k) < alpha
    assert len(rows) == len(cuts) == len(set(rows)) == len(set(cuts))
    assert all(2 <= r < k for r in rows)
    assert all(2 <= j < k and alpha*j <= 1 for j in cuts)

    def entry(i, j):
        start = F(0) if i == k else F(1, i+1)
        return min(alpha, max(F(0), F(1, j) - start))

    def demand(j):
        return alpha * (F(1, j)-alpha)

    inv = invert([[entry(i, j) for j in cuts] for i in rows])
    # h^T y = demand, h z = log(price). z is kept in the log basis.
    masses = [dot(col, [demand(j) for j in cuts]) for col in zip(*inv)]
    bases = [price(i) for i in rows]
    assert all(c >= 0 for c in masses) and sum(masses) <= 1-alpha
    for j in range(2, k+1):
        if j*alpha <= 1:
            assert dot(masses, [entry(i, j) for i in rows]) >= demand(j)
    assert all(compare(line, bases) >= 0 for line in inv)
    for i in range(1, k+1):
        coeff = [dot([entry(i, j) for j in cuts], col) for col in zip(*inv)]
        assert compare(coeff + [F(-1)], bases + [price(i)]) <= 0
    # Exact matching of the two objective functions in the same log basis.
    assert masses == [sum(demand(j) * inv[t][i] for t, j in enumerate(cuts))
                      for i in range(len(rows))]
    lo, hi = (dot(masses, [log_bounds(b)[j] for b in bases]) for j in (0, 1))
    assert hi - lo < F(1, 10**16)
    return dict(zip(rows, masses)), lo, hi


EXAMPLES = [
    (F(47, 100), 4, [2], [2]),
    (F(2, 5), 4, [2], [2]),
    (F(1, 3), 4, [2], [2]),
    (F(3, 10), 7, [2, 3], [2, 3]),
    (F(1, 4), 7, [2, 3], [2, 3]),
    (F(23, 100), 7, [2, 3, 4], [2, 3, 4]),
    (F(1, 5), 7, [2, 3, 4], [2, 3, 4]),
    (F(1, 6), 8, [2, 3, 4, 6], [2, 3, 4, 5]),
    (F(1, 7), 8, [2, 3, 6], [2, 3, 5]),
    (F(1, 8), 13, [2, 3, 4, 6, 10], [2, 3, 4, 6, 7]),
    (F(1, 9), 13, [2, 3, 4, 6, 10], [2, 3, 4, 5, 7]),
    (F(1, 10), 13, [2, 3, 4, 6, 10], [2, 3, 4, 5, 7]),
    (F(1, 12), 19, [2, 3, 4, 6, 10, 12], [2, 3, 4, 5, 7, 11]),
    (F(1, 14), 23, [2, 3, 4, 6, 10, 12, 15], [2, 3, 4, 5, 7, 11, 13]),
    (F(1, 15), 23, [2, 3, 4, 6, 10, 12, 15], [2, 3, 4, 5, 7, 11, 13]),
    (F(1, 25), 43, [2, 3, 4, 6, 8, 10, 12, 15, 22, 28],
     [2, 3, 4, 5, 7, 9, 11, 13, 18, 23]),
    (F(1, 32), 49, [2, 3, 4, 6, 8, 10, 12, 15, 16, 22, 28, 36],
     [2, 3, 4, 5, 7, 9, 11, 13, 16, 17, 23, 29]),
    (F(1, 40), 60, [2, 3, 4, 6, 8, 10, 12, 15, 16, 22, 36, 40],
     [2, 3, 4, 5, 7, 9, 11, 13, 16, 17, 28, 37]),
    (F(1, 50), 79, [2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 16, 22, 28, 40, 46, 58],
     [2, 3, 4, 5, 6, 7, 8, 9, 11, 13, 16, 17, 23, 35, 41, 42]),
    (F(1, 100), 181, [2, 3, 4, 6, 7, 8, 10, 12, 15, 16, 18, 22, 28, 36, 40, 58, 96, 100],
     [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 29, 37, 41, 67, 97]),
]


def audit():
    print("alpha K lower_bound (rounded down, gap below 1e-10)")
    for alpha, k, rows, cuts in EXAMPLES:
        masses, lo, hi = verify(alpha, k, rows, cuts)
        if alpha >= F(1, 3):
            assert masses == {2: 3*alpha*(1-2*alpha)}
        elif alpha >= F(1, 4):
            assert masses == {2: 3*alpha*(4*alpha-1), 3: 4*alpha*(1-3*alpha)}
        lower = lo * 10**10 // 1
        assert F(lower, 10**10) <= hi < F(lower + 1, 10**10)
        print(alpha, k, f"{lower//10**10}.{lower%10**10:010d}")


if __name__ == "__main__":
    audit()
