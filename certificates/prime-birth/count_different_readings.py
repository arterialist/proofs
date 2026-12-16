"""Exact bounds on the proportion of differing readings in first_integer_split.py."""
from math import isqrt
from fractions import Fraction as Q
from random import Random

from first_integer_split import A, B, SPLIT, U, P, count


def floor_sum(v, length):
    """Sum floor(n/sqrt(v)) for n=1,...,length via irrational reciprocity."""
    base = isqrt(v)
    assert base*base != v
    b, c = 0, v
    sign, value = 1, 0
    while length:
        a = (base+b)//c
        offset = a*c-b
        m = (isqrt(v*length**2)-offset*length)//c
        assert 0 <= m < length
        value += sign*(a*length*(length+1)//2+length*m)
        b, div = offset, v-offset*offset
        c, rem = divmod(div, c)
        assert rem == 0 and c > 0
        length, sign = m, -sign
    return value


def totals(t):
    """Sum of the nonnegative count differences within each subset."""
    assert t*(B-A) < 2*isqrt(A)**3
    def partial(v):
        return floor_sum(v, t)-floor_sum(P*P*v, t)
    return [partial(u*A)-partial(u*B) for u in U]


def tests():
    rng = Random(423804)
    for _ in range(250):
        v = rng.randrange(2, 10**rng.randrange(1, 8))
        if isqrt(v)**2 == v:
            v += 1
        t = rng.randrange(1, 20000)
        assert floor_sum(v, t) == sum(isqrt(n*n//v) for n in range(1, t+1))
    assert sum(totals(SPLIT-1)) == 0 and totals(SPLIT) == [1, 0, 0, 0]
    for start in (SPLIT-100, 10**14, 10**17, 10**19-1000):
        assert sum(totals(start+1000))-sum(totals(start)) == sum(
            count(x, A)-count(x, B) for x in range(start+1, start+1001))
    print("250 direct floor sums and four difference checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("use Python without -O")
    tests()
    for t in [SPLIT-1, SPLIT, *(10**j for j in range(14, 20))]:
        parts = totals(t)
        assert min(parts) >= 0
        low, high = max(parts), sum(parts)
        print(t, "parts", parts, "differ at", low, "to", high,
              "fraction", float(Q(low, t)), "to", float(Q(high, t)))
