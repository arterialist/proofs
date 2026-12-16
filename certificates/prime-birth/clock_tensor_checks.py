"""Exact small checks for counting, prime directions and tensor ranks."""
from math import gcd, lcm
from collections import Counter


def order(n, d):
    j = 0
    while n % d == 0:
        n //= d
        j += 1
    return j


def powers(n):
    out = {}
    d = 2
    while d*d <= n:
        if n % d == 0:
            out[d] = order(n, d)
            n //= d**out[d]
        d += 1
    if n > 1:
        out[n] = 1
    return out


def clocks():
    length = 1
    for n in range(2, 301):
        possible = {(17+i*length)%n for i in range(n)}
        previous, length = length, lcm(length, n)
        f = powers(n)
        assert len(possible) == length//previous == (next(iter(f)) if len(f)==1 else 1)
        if n <= 12:
            print(n, sorted(possible))
    for a in range(2, 30):
        for b in range(2, 30):
            pairs = Counter((i%a, i%b) for i in range(a*b))
            assert set(pairs.values()) == {gcd(a, b)}
            assert len(pairs) == lcm(a, b)


def ranks():
    for d in range(2, 81):
        rows = set()
        best = 0
        factors = powers(d)
        # Compute the possible rows directly without using the factorization.
        for a in range(1, d):
            seen = {order(a*b, d) for b in range(1, d*d) if b%d}
            rows.update(seen)
            best = max(best, len(seen))
        expected = 3 if len(factors)>1 else 2 if d not in factors else 1
        assert best == len(rows) == expected
        assert rows == set(range(expected))
        for a in list(range(1, 200))+[d, d**2, d**3, 2**35, 3**29]:
            lo = min(order(a,p)//e for p,e in factors.items())
            hi = max((order(a,p)+e-1)//e for p,e in factors.items())
            for j in range(lo, hi+1):
                b = d**j//gcd(a,d**j)
                assert b%d and order(a*b,d)==j
            assert all(lo<=order(a*b,d)<=hi for b in range(1,70) if b%d)
    print('All tensor ranks through 80 and multiplier witnesses checked.')


def successor():
    for p in (2, 3, 5, 11, 101):
        v = [p**j*(1+p*j)-1 for j in range(1, 51)]
        assert all(order(n,p)==0 for n in v)
        after = [(order(n+1,p), (n+1)//p**order(n+1,p)) for n in v]
        assert len({a for a,b in after})==len({b for a,b in after})==len(v)
    print('Rank 1 to rank 50 checked on five axes.')


if __name__ == '__main__':
    clocks()
    ranks()
    successor()
