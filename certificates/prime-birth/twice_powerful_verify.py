#!/usr/bin/env python3
"""Audit the full 2 mod 4 center output, using only the Python standard library.

Rechecks the height arithmetic, all row numbers, every norm product and a
simple odd prime in n-1 for every distinct hit. Trial division and one
Lucas certificate verify primality. Completeness of the list still requires the search and its proof.
"""
import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
from math import gcd, isqrt, prod
from pathlib import Path
import re

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


from four_powerful_verify import log_bounds
from odd_powerful_verify import odd_simple_prime


def constants():
    lo, hi = Q(57735026918,10**11), Q(57735026919,10**11)
    assert 3*lo**2 < 1 < 3*hi**2
    a0, y = 2-19*hi/6, 2-2*lo
    l2, u2 = log_bounds(Q(2))
    limit = 124*l2 + log_bounds(Q(23,16))[0]
    assert a0 > 0 and a0*limit > Q('14.22431') + y*u2
    assert 2**100*1280000**609 > (23 << 120)**100
    assert isqrt(4*2560000//3) == 1847
    source = Path(__file__).with_name('twice_powerful_product.cpp').read_text()
    bins = list(map(int, re.search(r'bins\[\] = \{([^}]*)\}', source)[1].split(',')))
    assert len(bins) >= (1280000).bit_length()
    for j, v in enumerate(bins):
        assert v**100 <= 1 << (1000+9*j) < (v+1)**100
    return bins


def hit(record, bins):
    n, D, a, x, e, z, r, m, q = record
    assert n > 1 and n % 4 == 2 and 2 <= D <= 2560000 and D % 4 == 2
    assert not any(D % (p*p) == 0 for p in range(2, isqrt(D)+1))
    b = D//2
    assert n % (D*b**2) == 0 and isqrt(n//D)**2*D == n
    assert n*b**3*bins[b.bit_length()-1] <= 23 << 130
    assert 0 <= 2*x <= a <= 1847 and a >= 1
    assert (D+x*x) % a == 0 and (D+x*x)//a >= a
    assert (e, z) == (1, 0)
    assert r in (2, 3) and 1 <= m <= q and (r == 3 or m < q)
    assert m**(5-r)*q**r == n+1 and gcd(D, m*q) == 1
    return n, b


def verify(path, last_row=1847):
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
            assert 0 <= ideals == pairs and vectors >= 0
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
        if n-1 == 201994208413931878801:
            # Order of 7 modulo p is p-1, so the unit group has size p-1.
            p = n-1
            factors = [2]*4 + [3,5,5,23,89,109,131,659,1901,4597]
            assert prod(factors) == p-1 and pow(7,p-1,p) == 1
            for q in set(factors):
                assert all(q%j for j in range(2, isqrt(q)+1))
                assert pow(7, (p-1)//q, p) != 1
        else:
            p = odd_simple_prime(n-1)
            assert not any(p % j == 0 for j in range(3, isqrt(p)+1, 2))
        assert p >= 3 and p % 2 and (n-1) % p == 0 and (n-1) % (p*p) != 0
        print(n, b, p)
    print('All candidate checks passed.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('log', type=Path)
    args = parser.parse_args()
    verify(args.log)
