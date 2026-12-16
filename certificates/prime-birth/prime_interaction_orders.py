"""Number of prime axes in the variance, versus cycles of a random permutation.

Uses the exact orthogonal expansion with floating-point weights, all cutoffs
in [X,2X] and no simulation. A tiny exhaustive check computes the same
components by taking independent inner products against every possible
prime pattern. Requires Python 3, NumPy and Numba.
"""
from argparse import ArgumentParser
from itertools import product
from math import exp, expm1, log

import numpy as np
from numba import njit


@njit
def change(n, sign, first, mean, var, order, work, score, acc):
    if n <= 1:
        return
    size = 1
    work[0] = 1
    while n>1:
        p = first[n]
        for j in range(size):
            work[j+size] = p*work[j]
        size *= 2
        while n%p==0:
            n //= p
    for j in range(1, size):
        d = work[j]
        inc = sign * mean[work[size-1-j]]
        acc[order[d]] += var[d]*inc*(2*score[d]+inc)
        score[d] += inc


@njit
def components(bits, m):
    end = 2 << bits
    a = 1.0-1.0/m
    first = np.zeros(end, dtype=np.int32)
    mean = np.ones(end)
    var = np.ones(end)
    order = np.zeros(end, dtype=np.int8)
    for p in range(2, end):
        if first[p] != 0:
            continue
        v = -expm1(-log(p)/m)
        for j in range(p, end, p):
            if not first[j]:
                first[j] = p
            mean[j] *= v
            var[j] *= v*(1-v)
            order[j] += 1
    scores = np.zeros(end)
    idx = np.zeros(2048, dtype=np.int64)
    acc = np.zeros(13)
    bins = np.zeros((bits+1, 13))
    b = 0
    for n in range(1, end):
        if n == (2 << b):
            b += 1
        change(n, 1., first, mean, var, order, idx, scores, acc)
        if n%2 == 0:
            change(n//2, -2., first, mean, var, order, idx, scores, acc)
        mass = -n**(-a)*expm1(-a*np.log1p(1.0/n))/a
        for j in range(1,13):
            bins[b, j] += mass*acc[j]
    return bins*m/log(2)


def cycle_probabilities(lam):
    # For J=1+Poisson(lam), count cycles of a uniform permutation of J labels.
    # Insert each new label as a new cycle with probability 1/J.
    assert 0 < lam < 100
    nmax = max(100, int(lam+20*np.sqrt(lam)+10))
    v = np.zeros(nmax+2)
    v[1] = 1
    law = np.zeros_like(v)
    pmf = exp(-lam)
    for j in range(1, nmax+1):
        law += pmf*v
        v += (np.roll(v, 1)-v)/(j+1)
        pmf *= lam/j
    assert abs(law.sum()-1)<1e-12 and abs(law[1]+expm1(-lam)/lam)<1e-12
    return law


def exhaustive(m):
    ps = np.array([2,3,5,7,11,13])
    keep = -np.expm1(-np.log(ps)/m)
    a = 1-1.0/m
    masks = np.array(list(product([False,True],repeat=len(ps))))
    probability = np.prod(np.where(masks, keep, 1-keep), axis=1)
    standardized = (masks-keep)/np.sqrt(keep*(1-keep))
    basis = np.prod(np.where(masks[None,:,:], standardized[:,None,:], 1.), axis=2)
    np.testing.assert_allclose(basis.T @ (probability[:,None]*basis), np.eye(len(masks)),
                               rtol=1e-10, atol=1e-11)
    allowed = np.ones((len(masks),16))
    allowed[:,0] = 0
    for i, p in enumerate(ps):
        allowed[:,p::p] *= masks[:,i,None]
    count = np.cumsum(allowed, axis=1)
    w = count-2*count[:,np.arange(16)//2]
    coeff2 = (basis.T @ (probability[:,None]*w))**2
    ans = np.zeros((4,13))
    for b in range(4):
        n = np.arange(1<<b, 2<<b, dtype=float)
        mass = (n**(-a)-(n+1)**(-a))/a
        v = coeff2[:, (1<<b):(2<<b)] @ mass
        for j in range(1,7):
            ans[b,j] = v[masks.sum(axis=1)==j].sum()
    return ans*m/log(2)


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument('--bits',type=int,default=20,choices=range(8,24))
    args = p.parse_args()
    print('X=2^b    m     single     pair      >=3       single shuffle prediction')
    for m in sorted({4,8,12,16,args.bits,2*args.bits}):
        if m>args.bits and m!=2*args.bits:
            continue
        data = components(args.bits,m)
        np.testing.assert_allclose(data[:4],exhaustive(m),atol=1e-11,rtol=1e-9)
        for b in sorted({min(m,args.bits),args.bits}):
            shares = data[b]/data[b].sum()
            law = cycle_probabilities(log(2)*b/m)
            print(f'{b:5} {m:5}  {shares[1]:.8f} {shares[2]:.8f} '
                  f'{shares[3:].sum():.8f}   {law[1]:.8f}',flush=True)
    p = cycle_probabilities(log(2))
    print('For X=2^m the limiting shares are',p[1],p[2],p[3:].sum())
    print('All small orthogonal projections matched exhaustive calculations.')


if __name__=='__main__':
    main()
