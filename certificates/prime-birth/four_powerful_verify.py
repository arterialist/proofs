#!/usr/bin/env python3
"""Audit the full four-term output, using only the Python standard library.

Rechecks the height arithmetic, all row numbers, every norm product and a
prime > 3 occurring exactly once in each possible block. Trial division certifies
primality. Completeness of the list still requires the search and its proof.
"""
import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
from math import gcd, isqrt
from pathlib import Path
import re

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def log_bounds(x):
    # For x >= 1, log x = 2 atanh((x-1)/(x+1)). Bound the tail geometrically.
    r = (x-1)/(x+1)
    assert 0 <= r < 1
    subtotal = 2*sum(r**(2*j+1)/(2*j+1) for j in range(25))
    return subtotal, subtotal + 2*r**51/(51*(1-r*r))


def constants():
    lo, hi = Q(57735026918,10**11), Q(57735026919,10**11)
    assert 3*lo**2 < 1 < 3*hi**2
    a0, y, half_r = 2-19*hi/6, 2-2*lo, 7*hi/2
    l2, u2 = log_bounds(Q(2))
    u3 = log_bounds(Q(3))[1]
    l_odd = 129*l2 + log_bounds(Q(47,32))[0]
    l_even = 143*l2 + log_bounds(Q(17,16))[0]
    assert 0 < a0 and l_even > l_odd
    assert a0*l_even > Q('14.22431') + y*u2 + half_r*u3
    assert a0*l_odd > Q('13.1952') + half_r*u3
    assert a0*(l_odd + Q('3.09')*l2) > Q('13.3491') + half_r*u3
    assert a0*l_even > Q('13.3491') + half_r*u3
    assert 4**100*2050000**609 > (47 << 124)**100
    assert 2**100*10600000**609 > (17 << 139)**100
    assert isqrt(4*21200000//3) == 5316
    source = Path(__file__).with_name('four_powerful_product.cpp').read_text()
    bins = list(map(int, re.search(r'bins\[\] = \{([^}]*)\}', source)[1].split(',')))
    assert len(bins) >= (10600000).bit_length()
    for j, v in enumerate(bins):
        assert v**100 <= 1 << (1000+9*j) < (v+1)**100
    return bins


def simple_prime(n):
    while n % 2 == 0:
        n //= 2
    while n % 3 == 0:
        n //= 3
    # Strip each smaller prime completely. The first remaining divisor is
    # prime, as is the leftover when it falls below the next divisor squared.
    p = 5
    while p*p <= n:
        if n % p == 0:
            n //= p
            if n % p:
                return p
            while n % p == 0:
                n //= p
        p += 2
    if n == 1:
        return None
    return n


def hit(record, bins):
    n, D, a, x, e, z, r, m, q = record
    assert 4 <= n and n % 2 == 0 and 1 <= D <= 21200000 and D % 3
    assert not any(D % (p*p) == 0 for p in range(2, isqrt(D)+1))
    b = D if D%2 else D//2
    assert n % (D*b**2) == 0 and isqrt(n//D)**2*D == n
    assert n*b**3*bins[b.bit_length()-1] <= ((47 << 134) if D%2 else (17 << 149))
    parity = int(D % 4 == 3)
    u = 2*x + parity
    assert 0 <= u <= a <= 5316 and a >= 1
    num = u*u + (1 if parity else 4)*D
    assert num % (4*a) == 0 and num//(4*a) >= a
    assert (e, z) in ({(1, 0)} if D % 3 == 1 else {(3, -1), (3, 1-parity)})
    assert r in (2, 3) and 1 <= m <= q and (r == 3 or m < q)
    assert e*m**(5-r)*q**r == n+1 and n % 9 == (4 if e == 1 else 5)
    assert gcd(6*D, m*q) == 1
    return n, D


def verify(path, last_row=5316):
    bins = constants()
    by_center = {}
    sums = Counter()
    pending = 0
    expected = 1
    for line in path.read_text().splitlines():
        kind, *rest = line.split()
        values = list(map(int, rest))
        if kind == 'row':
            row, ideals, pairs, vectors, count = values
            assert expected == row and count == pending
            assert 0 <= ideals <= pairs <= 2*ideals and vectors >= 0
            sums.update(rows=1, ideals=ideals, pairs=pairs,
                        short_vectors=vectors, raw_hits=count)
            pending = 0
            expected += 1
        else:
            assert kind == 'hit' and values[2] == expected
            pending += 1
            n, b = hit(values, bins)
            assert by_center.setdefault(n, b) == b
    assert pending == 0 and expected == last_row+1
    print('SHA256', hashlib.sha256(path.read_bytes()).hexdigest())
    print('Counts', dict(sums))
    print('Distinct centers', len(by_center))
    print('n D start witness_term simple_prime')
    for n, D in sorted(by_center.items()):
        start = n-1 if n % 9 == 4 else n-2
        assert start % 9 == 3
        other = n+2 if n % 9 == 4 else n-2
        for term in [n-1, other]:
            p = simple_prime(term)
            if p is not None:
                break
        assert p is not None and p >= 5 and p % 2 and term % p == 0
        assert not any(p % j == 0 for j in range(3, isqrt(p)+1, 2))
        assert start*(start+1)*(start+2)*(start+3) % (p*p) != 0
        print(n, D, start, term, p)
    print('All candidate checks passed.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('log', type=Path)
    args = parser.parse_args()
    verify(args.log)
