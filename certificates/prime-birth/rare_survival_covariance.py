"""Covariance of the two-half counts over EVERY cutoff in [X,2X].

This computes the full product probability average by orthogonality, with no
Monte Carlo and no zeta zeros. The step functions are integrated on each
interval of length 1/6 exactly up to floating-point roundoff. A separate
enumeration checks all prime choices through 16. Requires NumPy and Numba.
"""
import argparse
from itertools import product
from math import expm1, log

from numba import njit
import numpy as np


@njit
def add_count(smallest, mean, variance, scores, cov, mode, n, sign, divisors):
    # A surviving integer contributes the product of its prime indicators.
    # In the expansion in centered indicators, one term for each squarefree d|n
    # has coefficient w(rad(n)/d). The d=1 term is the expectation, omitted.
    if n < 2:
        return
    size = 1
    divisors[0] = 1
    while n > 1:
        prime = smallest[n]
        for j in range(size):
            divisors[size+j] = divisors[j] * prime
        size *= 2
        while n % prime == 0:
            n //= prime
    # Complementary subsets occur in reverse order.
    for j in range(1, size):
        d = divisors[j]
        diff = sign * mean[divisors[size-1-j]]
        factor = variance[d]*diff
        if mode == 0:
            cov[0] += factor*(2*scores[d, 0]+diff)
            cov[1] += factor*scores[d, 1]
            cov[2] += factor*scores[d, 2]
        else:
            cov[mode] += factor*scores[d, 0]
        scores[d, mode] += diff


@njit
def compute(bits, m):
    kappa = 1.0 / m
    alpha = 1.0 - kappa
    end = 4 << bits
    mean = np.ones(end+1)
    variance = np.ones(end+1)
    smallest = np.zeros(end+1, dtype=np.int32)
    for p in range(2, end+1):
        if smallest[p]:
            continue
        survival = -expm1(-kappa * log(p))
        for n in range(p, end+1, p):
            if not smallest[n]:
                smallest[n] = p
            mean[n] *= survival
            variance[n] *= survival * (1.0-survival)
    scores = np.zeros((end+1, 3))
    divisors = np.zeros(2048, dtype=np.int64)
    cov = np.zeros(3)
    bins = np.zeros((bits+1, 3))
    periods = (6, 4, 3)
    b = 0
    for j in range(3, 3*end):
        if j >= (12 << b):
            b += 1
        for mode in range(3):
            period = periods[mode]
            if j % period == 0:
                n = j // period
                add_count(smallest, mean, variance, scores, cov, mode, n, 1., divisors)
                if n % 2 == 0:
                    add_count(smallest, mean, variance, scores, cov, mode, n//2, -2., divisors)
        if j >= 6:
            weight = -(j/6.0)**(-alpha)*expm1(-alpha*np.log1p(1.0/j))/alpha
            for k in range(3):
                bins[b, k] += weight*cov[k]
    return bins * m/log(2.0)


def brute(m):
    # All 64 subsets of the primes through 16. No centered expansion.
    ps = np.array([2, 3, 5, 7, 11, 13])
    deletion = ps.astype(float)**(-1.0/m)
    alpha = 1.0 - 1.0/m
    idx = np.arange(6, 48)[:, None] // np.array([6, 4, 3])[None, :]
    avg = np.zeros(idx.shape)
    moment = avg.copy()
    for removed in product([False, True], repeat=6):
        prob = np.prod(np.where(removed, deletion, 1.0-deletion))
        counts = np.ones(17)
        counts[0] = 0
        for p in ps[list(removed)]:
            counts[p::p] = 0
        counts = np.cumsum(counts)
        d = counts[idx] - 2*counts[idx//2]
        avg += prob*d
        moment += prob*(d*d[:, :1])
    cov = moment - avg*avg[:, :1]
    out = []
    for b in range(3):
        j = np.arange(6 << b, 12 << b)
        mass = ((j/6.0)**(-alpha) - ((j+1)/6.0)**(-alpha))/alpha
        out.append(mass @ cov[j-6] * m/log(2))
    return np.array(out)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--bits', type=int, default=17, choices=range(2, 23))
    p.add_argument('--parameters', type=int, nargs='+', default=[2, 5, 20, 100, 1000, 10000])
    args = p.parse_args()
    print('X=2^j   m    (1,1)       (1,3/2)       (1,2)')
    for m in args.parameters:
        if m < 2:
            raise ValueError('m must be at least 2')
        table = compute(args.bits, m)
        np.testing.assert_allclose(table[:3], brute(m), rtol=1e-8, atol=2e-10)
        for j in sorted({min(b, args.bits) for b in [4, 8, 12, args.bits]}):
            print(f'{j:5} {m:6}  ', '  '.join(f'{t: .8f}' for t in table[j]), flush=True)
    print('All small all-pattern comparisons passed. Joint limit from RH: 1, 0.5, 0.')


if __name__ == '__main__':
    main()
