#!/usr/bin/env python3
"""Audit the full odd-center output, using only the Python standard library.

Rechecks the height arithmetic, all row numbers, every norm product and a
simple odd prime in n-1 for every distinct hit. Trial division certifies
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


def constants():
    # A0 = 2 - 19/(6 sqrt(3)). The logarithm series has positive terms.
    lower = Q(17172414, 10**8)
    assert 0 < lower < 2 and 3*(6*(2-lower))**2 > 19**2
    log2_lower = 2*sum(Q(1, (2*k+1)*3**(2*k+1)) for k in range(7))
    assert lower*(131*log2_lower + Q(2, 9)) > Q(125, 8)
    assert 3100000**609 > (5 << 129)**100
    assert isqrt(4*3100000//3) == 2033
    source = Path(__file__).with_name('odd_powerful_product.cpp').read_text()
    bins = list(map(int, re.search(r'bins\[\] = \{([^}]*)\}', source)[1].split(',')))
    assert len(bins) >= (3100000).bit_length()
    for j, v in enumerate(bins):
        assert v**100 <= 1 << (1000+9*j) < (v+1)**100
    return bins


def odd_simple_prime(n):
    while n % 2 == 0:
        n //= 2
    # Strip each smaller prime completely. The first remaining divisor is
    # prime, as is the leftover when it falls below the next divisor squared.
    p = 3
    while p*p <= n:
        if n % p == 0:
            n //= p
            if n % p:
                return p
            while n % p == 0:
                n //= p
        p += 2
    if n == 1:
        raise ValueError('No simple odd prime')
    return n


def hit(record, bins):
    n, b, a, x, e, z, r, m, q = record
    assert 1 < n and n % 2 and 1 <= b <= 3100000 and b % 2
    assert not any(b % (p*p) == 0 for p in range(2, isqrt(b)+1))
    assert n % b**3 == 0 and isqrt(n//b**3)**2*b**3 == n
    assert n*b**3*bins[b.bit_length()-1] <= 5 << 139
    parity = int(b % 4 == 3)
    g = 1 + parity
    u = 2*x + parity
    assert 0 <= u <= a <= 2033 and a >= 1
    num = u*u + (4//(g*g))*b
    assert num % (4*a) == 0 and num//(4*a) >= a
    assert (e, z) in ({(2, 1)} if not parity else
                      {(1, 0)} if b % 8 == 3 else {(1, 0), (2, 0), (2, 1)})
    assert r in (2, 3) and 1 <= m <= q and (r == 3 or m < q)
    assert e*g*g*m**(5-r)*q**r == n+1
    assert gcd(b, m*q) == 1
    return n, b


def verify(path, last_row=2033):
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
            assert 0 <= ideals <= pairs <= 3*ideals and vectors >= 0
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
    print('n b simple_odd_prime_in_n_minus_1')
    for n, b in sorted(by_center.items()):
        p = odd_simple_prime(n-1)
        assert p >= 3 and p % 2 and (n-1) % p == 0 and (n-1) % (p*p) != 0
        assert not any(p % j == 0 for j in range(3, isqrt(p)+1, 2))
        print(n, b, p)
    print('All candidate checks passed.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('log', type=Path)
    args = parser.parse_args()
    verify(args.log)
