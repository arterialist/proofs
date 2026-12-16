#!/usr/bin/env python3
"""Independent finite lower bound on integer-copy prime labels.

Uses a byte sieve, Fraction enclosures of logarithms only at capacity
changes, monotonicity and exact harmonic sums. No candidate list required.
Also checks the fixed-point log constant in tagged_prime_verify.cpp.
"""
import argparse
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, ceil


@lru_cache(None)
def log_interval(a, b=1):
    z = F(a-b,a+b)
    assert 0 <= z <= F(1,3)
    terms, power, lower = 31, z, F(0)
    for j in range(terms):
        lower += 2*power/(2*j+1)
        power *= z*z
    return lower, lower+2*power/((2*terms+1)*(1-z*z))


@lru_cache(None)
def cap(n):
    k = n.bit_length()-1
    low, high = log_interval(n,1<<k)
    u, v = log_interval(2)
    low, high = low+k*u, high+k*v
    # 2 sqrt(n)/log(n)^2 with outward rational bounds.
    root = isqrt(n<<144)
    below = F(2*root,1<<72)/high**2
    above = F(2*(root+1),1<<72)/low**2
    assert int(below) == int(above)
    return 1+int(below)


def prime_capacity_sum(n):
    tab = bytearray([1])*(n+1)
    tab[0:2] = b'\0\0'
    for p in range(2, isqrt(n)+1):
        if tab[p]:
            tab[p*p::p] = bytes((n-p*p)//p+1)
    # The ratio decreases to exp(4), then increases.
    assert cap(23) == cap(55) == 1
    start, weighted, full, lattice = 23, F(0), 0, 0
    for k in range(1,cap(n)+1):
        left, right = start, n+1
        while left < right:
            mid = (left+right)//2
            if cap(mid) <= k:
                left = mid+1
            else:
                right = mid
        count = tab.count(1,start,left)
        full += count
        weighted += F(count,k)
        lattice += count*((1<<32)//k)
        start = left
    assert start == n+1
    assert full+8 == tab.count(1)
    l, u = log_interval(2)
    assert int(l*(1<<62)) == int(u*(1<<62)) == 3196577161300663914
    return full+8, ceil(weighted)-24, lattice, float(weighted)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('n', nargs='?', type=int, default=1<<24)
    n = parser.parse_args().n
    if not 1024<=n<=1<<30:
        parser.error("n must be in [1024,2^30]")
    total, lower, lattice, value = prime_capacity_sum(n)
    print(f"N {n} primes {total} harmonic {value:.8f} fixed numerator {lattice} lower {lower}")
