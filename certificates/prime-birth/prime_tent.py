#!/usr/bin/env python3
"""Test the prime-step, pair, and weighted-count formulas on dyadic windows.

Run python3 certificates/prime-birth/prime_tent.py --bits 23
Requires numpy, numba and mpmath. The sieve and the independent small checks
use no list of zeta zero ordinates. Outputs are numerical illustrations.
"""
import argparse
from math import expm1, factorial, gcd, log, sqrt
from fractions import Fraction as Q
import numpy as np
from numba import njit
import mpmath as mp

H = log(2.)
GAMMA = 0.5772156649015328606


@njit
def sieve(n):
    # Least prime factor with no table of primes supplied.
    f = np.zeros(2*n, dtype=np.int32)
    for p in range(2, 2*n):
        if f[p] == 0:
            f[p] = p
            if p*p < 2*n:
                for j in range(p*p, 2*n, p):
                    if not f[j]:
                        f[j] = p
    return f


@njit
def compact_sums(f, n, m):
    # Five compensated accumulators. Last one is the finite density normalizer.
    sums = np.zeros(5)
    errors = np.zeros(5)
    for j in range(n//2 + 1, 2*n):
        t = n / j
        h = 2.-t if j <= n else 2.*t-1.
        p = f[j]
        a = log(float(p))
        u = j
        e = 0
        while f[u] == p:
            u //= p
            e += 1
        single = pair = 0.
        if u == 1:
            single = a
            pair = (e-1)*a*a
        elif u > 1:
            q = f[u]
            v = u
            while f[v] == q:
                v //= q
            if v == 1:
                pair = 2.*a*log(float(q))
        slow = -expm1(-a/m)
        fast = -expm1(-a/n)
        while u > 1:
            q = f[u]
            b = log(float(q))
            slow *= -expm1(-b/m)
            fast *= -expm1(-b/n)
            while f[u] == q:
                u //= q
        values = (h, h*single, h*pair, h*m*slow, h*n*fast)
        for i in range(5):
            term = values[i]-errors[i]
            temp = sums[i]+term
            errors[i] = (temp-sums[i])-term
            sums[i] = temp
    z = m/2.
    err = 0.
    for j in range(1, n+1):
        term = j**(-1.-1./m)-err
        tmp = z+term
        err = (tmp-z)-term
        z = tmp
    return sums, z


def statistics(sums, z, n, m):
    plain, jumps, pairs, slow, fast = sums
    single = (jumps-n*H)/sqrt(n)
    pair = (pairs-n*H*(log(n)+1.5*H-1.-2.*GAMMA))/(sqrt(n)*log(n))
    response = (slow-plain*(m/z))/sqrt(n)
    comparison = response-.5*(fast-plain)/sqrt(n)
    return single, pair, single+pair, response, comparison


def small_literal(m):
    # Build the jumps through the successive LCMs and enumerate every
    # ordered pair directly. Use high precision for the finite statistic.
    n = 2**m
    mp.mp.dps = 45
    def weight(j):
        return max(0, min(2-mp.mpf(n)/j, 2*mp.mpf(n)/j-1))
    keys = []
    step = {}
    lcm = 1
    for j in range(2, 2*n):
        inc = j//gcd(j, lcm)
        if inc > 1:
            if inc == j:
                keys.append(j)
            step[j] = mp.log(inc)
            lcm *= inc
    def counts(scale):
        return scale * mp.fsum(
            weight(j) * mp.fprod(1-mp.power(p, -mp.mpf(1)/scale)
                                 for p in keys if not j % p)
            for j in range(n//2+1, 2*n))
    total = mp.fsum(weight(j) for j in range(1, 2*n))
    one = mp.fsum(step[j]*weight(j) for j in step)
    two = mp.fsum(step[j]*step[k]*weight(j*k)
                  for j in step for k in step if n < 2*j*k < 4*n)
    z = mp.mpf(m)/2 + mp.fsum(mp.power(j, -1-mp.mpf(1)/m)
                              for j in range(1, n+1))
    return (total, one, two, counts(m), counts(n)), z


def laguerre_tests():
    # Rational recurrence for P_d(v) = L_{d-1}^1(v), checked on an interval.
    lo, hi = Q(6931, 10000), Q(6932, 10000)
    lower = 2*sum(Q(1,(2*i+1)*3**(2*i+1)) for i in range(6))
    assert lo < lower < lower+Q(2*9,13*8*3**13) < hi
    for d in range(3, 8):
        from math import comb
        a = [Q((-1)**j*comb(d,j+1),factorial(j)) for j in range(d)]
        lower = sum(c*(lo if c>0 else hi)**j for j,c in enumerate(a))
        upper = sum(c*(hi if c>0 else lo)**j for j,c in enumerate(a))
        assert max(abs(lower),abs(upper)) < (1-hi/2)*d
    assert 2/(8*lo-hi*hi/4) < (1-hi/2)**2


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--bits', type=int, default=21, choices=range(8, 28))
    args = p.parse_args()
    laguerre_tests()
    f = sieve(2**args.bits)
    print('m    single       pair        sum      weighted     comparison')
    for m in range(2, args.bits+1):
        n = 2**m
        v, z = compact_sums(f, n, m)
        if m <= 9:
            u, w = small_literal(m)
            assert np.allclose(v, list(map(float, u)), rtol=5e-15, atol=1e-13)
            assert abs(z-float(w)) < 1.e-13
        print(f'{m:2}', *(f'{a: .9f}' for a in statistics(v,z,n,m)), flush=True)
    print('LCM, ordered-pair and weighted-count checks passed through m=9.')
    print('Rational bounds for the Laguerre comparison passed.')


if __name__ == '__main__':
    main()
