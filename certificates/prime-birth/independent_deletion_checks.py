"""Whole-prime deletion. Requires Python 3, NumPy and SciPy.

Enumerate every choice for a small rational example. Then use orthogonality
of squarefree supports to sum all choices at much larger cutoffs, without
sampling. The predicted asymptotic constant uses a different calculation,
a truncated Euler series derived from the sine kernel. Only the tiny
rational example is exact. The error estimate for the series omits roundoff.
"""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import product
from math import gamma, isqrt, pi, prod, sin

import numpy as np
from scipy.special import zeta

from two_halves_energy import differences, energy_formula, prime_list, weights


def exhaustive_check(limit=18):
    primes = [int(p) for p in prime_list(limit)]
    q = {p: Fraction(1 + p % 4, 5) for p in primes}
    supports = [()] + [tuple(p for p in primes if n % p == 0)
                       for n in range(1, limit + 1)]
    mean = [0]
    for n in range(1, limit + 1):
        mean.append(mean[-1] + prod(1 - q[p] for p in supports[n]))
    w = [mean[j] - 2 * mean[j // 2] for j in range(limit + 1)]
    mass = 0
    expectation = [0] * (limit + 1)
    second = [0] * (limit + 1)
    for indices in product([0, 1], repeat=len(primes)):
        x = dict(zip(primes, indices))
        prob = prod(q[p] if x[p] else 1 - q[p] for p in primes)
        mass += prob
        count = [0]
        y = [0]
        for n in range(1, limit + 1):
            count.append(count[-1] + int(not any(x[p] for p in supports[n])))
            y.append(prod((q[p] - x[p]) for p in supports[n]) *
                     prod(q[p] for p in supports[n] for _ in range(valuation(n, p)-1)))
            diff = count[n] - 2 * count[n // 2]
            assert diff == sum(y[d] * w[n // d] for d in range(1, n+1))
            expectation[n] += prob * diff
            second[n] += prob * diff**2
    assert mass == 1 and expectation == w
    for n in range(1, limit + 1):
        scores = {}
        for d in range(1, n+1):
            key = supports[d]
            rem = prod(q[p] for p in key for _ in range(valuation(d, p)-1))
            scores[key] = scores.get(key, 0) + rem * w[n // d]
        var = sum(score**2 * prod(q[p]*(1-q[p]) for p in key)
                  for key, score in scores.items() if key)
        assert second[n] - w[n]**2 == var

    # Exact cutoff split at floor(sqrt(n)) for arbitrary rational weights.
    for n in range(1, limit + 1):
        mu_q = [0] + [prod(-q[p] for p in supports[d])
                      if prod(supports[d]) == d else 0 for d in range(1, n+1)]
        y = isqrt(n)
        large = [0] + [sum(mu_q[d] for d in range(y+1, j+1) if j % d == 0)
                       for j in range(1, n+1)]
        assert mean[n] == sum(mu_q[d]*(n // d) for d in range(1, y+1)) + sum(large)
    print(f"Exact all-pattern checks passed for {2**len(primes)} choices through {limit}.")


def valuation(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def radical_sieve(limit, primes):
    rad = np.ones(limit + 1, dtype=np.int64)
    for p in primes:
        rad[p::p] *= p
    return rad


def finite_moments(n, alpha, rad, g, w):
    d = np.arange(1, n+1, dtype=np.int64)
    r = rad[1:n+1]
    scores = np.bincount(r, weights=(d // r)**(alpha-1) * w[n // d], minlength=n+1)
    assert abs(scores[1] - w[n]) < 1e-11
    # Non-squarefree indices have zero score by construction. Omit d=1.
    coeff = g[1:n+1] * d**(alpha-1)
    var = np.sum(coeff[1:] * scores[2:]**2)
    top = np.sum(coeff[n//2:] * (r[n//2:] == d[n//2:]))
    assert var + 1e-10 >= top
    return var / n**alpha, top / n**alpha


def kernel(ratio, alpha):
    """Normalized autocorrelation of sin(2 pi x)/pi under dilation."""
    u = np.maximum(ratio, 1/ratio)
    t = 1/u
    factor = (2*pi)**alpha / (4*pi*gamma(1+alpha)*sin(pi*alpha/2))
    return factor * u**(alpha/2) * ((1+t)**alpha - (1-t)**alpha)


def paired_kernel(ratio, alpha):
    return ((1 + 2**(2-alpha)) * kernel(ratio, alpha)
            - 2**(1-alpha/2) * (kernel(2*ratio, alpha) + kernel(ratio/2, alpha)))


def theory(alpha, cutoff, primes):
    """Sum coprime ratios with numerator times denominator at most cutoff."""
    sigma = 1 - alpha/2
    pf = primes.astype(float)
    q = pf**(alpha-1)
    d = (1-q)/(pf-q)
    w = d/(1+d)
    c0 = np.exp(np.sum(np.log1p(-d*d))) / zeta(2-alpha)
    # The omitted part of this product lies in [1 - 1/cutoff, 1].
    mass = np.exp(np.sum(np.log1p(2*w / (pf**sigma-1)))
                  + 2*cutoff**(-sigma)/(sigma*(1-cutoff**(-sigma))))
    coef = np.arange(1, cutoff+2, dtype=float)
    coef[1:] = np.arange(1, cutoff+1, dtype=float)**(-sigma)
    for p, wp in zip(primes, w):
        coef[p::p] *= wp
    norm = paired_kernel(1., alpha)
    assert abs(norm - energy_formula(alpha)/alpha) < 1e-12
    partial, used = norm, 1.
    # Non-diagonal coprime pairs occur together with their reciprocals.
    for m in range(1, isqrt(cutoff)+1):
        ns = np.arange(m+1, cutoff//m+1, dtype=np.int64)
        ns = ns[np.gcd(m, ns) == 1]
        weight = 2 * coef[m] * coef[ns]
        used += np.sum(weight)
        partial += np.sum(weight * paired_kernel(ns / m, alpha))
    assert mass >= used
    rem = (mass - used)*norm
    return c0*(1-1/cutoff)*max(0., partial-rem), c0*(partial+rem)


def run(bits, alphas, cutoff):
    exhaustive_check()
    primes = prime_list(2**bits)
    rad = radical_sieve(2**bits, primes)
    small_primes = prime_list(cutoff)
    print("Normalized variance Var[D(n)] / n^alpha, n=2^j. No Monte Carlo.")
    print("alpha", *(f"j={j:2}" for j in range(10, bits+1, 2)),
          "  final-half supports   limiting interval under RH")
    for alpha in alphas:
        g = weights(2**bits, primes, 1-alpha)
        w = differences(g)
        rows = [finite_moments(2**j, alpha, rad, g, w) for j in range(10, bits+1, 2)]
        a, b = theory(alpha, cutoff, small_primes)
        print(f"{alpha:.2f}", *(f"{v:.5f}" for v, _ in rows),
              f"  {rows[-1][1]:.6f}               [{a:.7f}, {b:.7f}]", flush=True)
    print(f"Series cutoff {cutoff:,}. Tail allowance included, floating roundoff excluded.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--bits", type=int, default=20)
    parser.add_argument("--cutoff", type=int, default=200_000)
    parser.add_argument("--alphas", type=float, nargs="+", default=[.5, .6, .7, .8, .9])
    args = parser.parse_args()
    if args.bits < 10 or args.bits % 2 or args.cutoff < 2 or not all(0 < a < 1 for a in args.alphas):
        parser.error("Need even bits >= 10, cutoff >= 2 and 0 < alpha < 1")
    run(args.bits, args.alphas, args.cutoff)
