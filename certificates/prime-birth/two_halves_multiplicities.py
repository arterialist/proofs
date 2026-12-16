"""Finite half-count energies and exact polynomial checks for the zero test.

Run with Python 3, NumPy and Numba. The first m values use dyadic
enclosures as an independent check of the floating-point recurrence.
No zero ordinates or primality tests beyond an ordinary sieve are used.
"""
from argparse import ArgumentParser
from fractions import Fraction as Q
from math import comb, factorial, log, pi

import numpy as np
from numba import njit

from two_halves_energy import prime_list


def check_laguerre(last=12):
    # Coefficients in increasing order. L_n^{-1}=L_n-L_{n-1}.
    def poly(k, alpha):
        if k < 0:
            return []
        return [Q((-1)**i*comb(k+alpha, k-i), factorial(i)) for i in range(k+1)]

    def norm(p, q, twist=0):
        return sum(a*b*factorial(i+j+twist)
                   for i, a in enumerate(p) for j, b in enumerate(q))

    for n in range(last):
        assert norm(poly(n, 1), poly(n, 1)) == n+1
        for j in range(n+1):
            assert norm(poly(j, 1), poly(n, 1), 1) == (n+1 if n==j else 0)
        # Check L_n^1(x+y) = sum_j L_{n-j}^1(x) L_j^{-1}(y).
        for a in range(n+1):
            for b in range(n+1-a):
                left = poly(n, 1)[a+b]*comb(a+b, a)
                right = sum(poly(n-j, 1)[a]*(poly(j, -1)[b] if j else 1)
                            for j in range(b, n-a+1))
                assert left == right
    print(f'Exact Laguerre identities passed through degree {last-1}.')


def power_bounds(n, a, b, bits=96):
    """Enclose n^(-a/b), n>=1, a,b>=1, using integer arithmetic."""
    scale = 1 << bits
    target = (scale**b) // n**a
    lo, hi = 0, scale+1
    while hi-lo>1:
        j = (lo+hi)//2
        if j**b <= target:
            lo = j
        else:
            hi = j
    assert lo**b*n**a <= scale**b < hi**b*n**a
    return Q(lo, scale), Q(hi, scale)


def mul(x, y):
    terms = [a*b for a in x for b in y]
    return min(terms), max(terms)


def plus(x, y):
    return x[0]+y[0], x[1]+y[1]


def scale(k, x):
    return mul((k, k), x)


def certified(m):
    end = 1 << m
    w = [(1, 1)] * end
    for p in map(int, prime_list(end-1)):
        lo, hi = power_bounds(p, 1, m)
        keep = 1-hi, 1-lo
        for i in range(p, end, p):
            w[i] = mul(w[i], keep)
    g = [(Q(0), Q(0))]
    for v in w[1:]:
        g.append(plus(g[-1], v))

    def masses(d):
        table = [None]+[power_bounds(n, d-1, d) for n in range(1, end+1)]
        return [None]+[scale(Q(d, d-1), plus(table[n], scale(-1, table[n+1])))
                       for n in range(1, end)]

    h, k = masses(m), masses(2*m)
    total = (Q(0), Q(0))
    for n in range(1, end):
        diff = plus(g[n], scale(-2, g[n//2]))
        a = mul(h[n], mul(diff, diff))
        b = scale(-2 if n==1 else 2, mul(k[n], diff))
        c = Q(1, n*(n+1))
        mass = plus(plus(a, b), (c, c))
        total = plus(total, scale(m-n.bit_length()+1, mass))
    assert total[1]-total[0] < Q(1, 10**18)
    return total


@njit
def energy(m):
    end = 1 << m
    kappa = 1.0/m
    a, b = 1-kappa, 1-kappa/2
    w = np.ones(end)
    for p in range(2, end):
        if w[p] == 1:
            factor = -np.expm1(-kappa*np.log(p))
            for j in range(p, end, p):
                w[j] *= factor
    # Accumulate the actual signed jumps instead of subtracting two large sums.
    diff = error = 0.0
    ans = correction = 0.0
    extra = m
    next_power = 2
    for n in range(1, end):
        if n == next_power:
            extra -= 1
            next_power *= 2
        step = w[n] - (2*w[n//2] if n%2==0 else 0)
        z = step - error
        d = diff + z
        error = (d-diff)-z
        diff = d
        logn = np.log(n)
        width = np.log1p(1.0/n)
        h = -np.exp(-a*logn)*np.expm1(-a*width)/a
        k = -np.exp(-b*logn)*np.expm1(-b*width)/b
        term = (diff*diff*h + (2 if n>1 else -2)*diff*k + 1.0/(n*(n+1)))
        add = extra * term - correction
        new = ans+add
        correction = (new-ans) - add
        ans = new
    return ans


if __name__ == '__main__':
    ap = ArgumentParser(description=__doc__)
    ap.add_argument('--max-m', type=int, default=22, choices=range(3, 27))
    ap.add_argument('--enclose-through', type=int, default=9)
    opts = ap.parse_args()
    check_laguerre()
    constant = log(27/(4*pi))-np.euler_gamma
    predicted = constant*(1-1/(2*log(2)))
    print('Limit if all nontrivial zeros are simple', predicted)
    print('m   end        T_m          difference')
    for m in range(2, opts.max_m+1):
        value = energy(m)
        label = ''
        if m <= opts.enclose_through:
            lo, hi = certified(m)
            assert abs(float(lo)-value)<2e-13 and abs(float(hi)-value)<2e-13
            label = 'also enclosed'
        print(f'{m:2} {1<<m:9} {value:.12f}  {value-predicted:+.9f}  {label}', flush=True)
