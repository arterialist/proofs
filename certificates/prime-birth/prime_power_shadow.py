#!/usr/bin/env python3
"""Whole-prime tracking with automatic prime powers. Uses numpy and numba.

Run python3 certificates/prime-birth/prime_power_shadow.py --bits 27
The scan uses no zeta zeros or special functions. It is a floating point
illustration. A second implementation checks all decisions at small cutoffs.
"""
import argparse
from math import ceil, floor, isqrt, log
import numpy as np
from numba import njit


def sieve(n):
    a = np.ones(n + 1, dtype=np.uint8)
    a[:2] = 0
    for p in range(2, isqrt(n) + 1):
        if a[p]:
            a[p*p::p] = 0
    return a


def powers(isprime):
    n = len(isprime) - 1
    events = []
    for p in range(2, isqrt(n) + 1):
        if isprime[p]:
            j, m = 2, p*p
            while m <= n:
                events.append((m, p, j))
                j += 1
                m *= p
    return sorted(events)


@njit
def mark_radius(blocked, p, t, cube):
    radius = log(t)**2
    if cube:
        radius /= t**0.5
    for candidate in range(max(p+1, ceil(t-radius)), min(len(blocked)-1, floor(t+radius)) + 1):
        blocked[candidate] = 1


@njit
def scan(isprime, events, kappa, bits, theta, guard):
    n = len(isprime) - 1
    rows = np.zeros((bits+1, 12))
    selected = np.zeros(n+1, dtype=np.uint8)
    blocked = np.zeros(n+1, dtype=np.uint8)
    j, r, bit = 0, 0, 1
    d, s, target, rebuilt, psi, u = 0., 0., 0., 0., 0., 0.
    span, rejected = 1., 0
    for m in range(2, n + 1):
        if isprime[m]:
            w = m ** (-kappa)
            val = log(m)
            d -= w
            target += w * val
            psi += val
            u += w
            edge = theta + (m ** (-0.5*kappa) if blocked[m] else 0.)
            span = min(span, abs(d+edge))
            if blocked[m] and d >= -edge:
                rejected += 1
            else:
                if d < -theta:
                    selected[m] = 1
                    d += 1
                    s += val
                    rebuilt += (m**kappa) * val
                    r += 1
                    # Only previously selected smaller primes can block a candidate.
                    if guard and m**(4./3) <= 2*n+100:
                        power = m**1.5
                        while power <= 2*n+100:
                            mark_radius(blocked, m, power, False)
                            power *= m**0.5
                        mark_radius(blocked, m, m**(4./3), True)
                        mark_radius(blocked, m, m**(5./3), True)
        elif j < len(events) and m == events[j, 0]:
            p, h = events[j, 1], events[j, 2]
            val, w = log(p), m**(-kappa)
            d += (float(selected[p])-w)/h
            target += val * w
            psi += val
            if selected[p]:
                s += val
                rebuilt += (m**kappa)*val
            j += 1
        rows[bit, 0] = min(rows[bit, 0], d)
        rows[bit, 1] = max(rows[bit, 1], d)
        rows[bit, 2] = max(rows[bit, 2], abs(s-target))
        rows[bit, 3] = max(rows[bit, 3], abs(rebuilt-psi))
        if m == 1 << bit:
            rows[bit, 4] = r
            rows[bit, 5] = d
            rows[bit, 6] = s-target
            rows[bit, 7] = psi-m
            rows[bit, 8] = rebuilt-m
            rows[bit, 9] = span
            rows[bit, 10] = rejected
            rows[bit, 11] = r-u
            bit += 1
    return selected, rows


def slow(n, kappa, theta):
    """Online comparison via direct tests against every prior choice."""
    events = {}
    for p in range(2, n+1):
        if any(p % k == 0 for k in range(2, isqrt(p)+1)):
            continue
        m, j = p, 1
        while m <= n:
            events[m] = p, j
            j += 1
            m *= p
    d, picked = 0., set()
    for m in sorted(events):
        p, j = events[m]
        d -= (m**(-kappa))/j
        if j == 1 and d < -theta:
            ok = True
            for r in picked:
                if not ok:
                    break
                for h in (2, 3):
                    k = h + 1
                    while h == 2 or k <= 5:
                        t = r**(k/h)
                        radius = log(t)**2 * (1 if h == 2 else t**(-.5))
                        if abs(t-p) <= radius:
                            ok = False
                            break
                        if t > 2*p+100:
                            break
                        k += 1
            if ok or d < -theta-m**(-0.5*kappa):
                picked.add(m)
        if p in picked:
            d += 1/j
    return picked, d


def inverse_shadow(isprime, events, kappa, selected):
    """Check the formal inverse, the series coefficients and both weighted sums."""
    n = len(isprime)-1
    mu = [1]*(n.bit_length()+1)
    for j in range(2, len(mu)):
        mu[j] = -sum(mu[d] for d in range(1, j) if j%d == 0)
    def coeff(p, j):
        return sum(mu[r]*p**(-kappa*(j//r)) for r in range(1, j+1) if j%r == 0)/j
    primes = [int(p) for p in np.flatnonzero(isprime)]
    ev = [(p,p,1) for p in primes] + events
    step, disc, size = np.zeros(n+1), np.zeros(n+1), np.zeros(n+1)
    for m, p, j in ev:
        c = coeff(p, j)
        assert abs(sum(coeff(p, j//r)/r for r in range(1, j+1) if j%r == 0)
                   - m**(-kappa)/j) < 2e-14
        step[m] = (selected[p] if j==1 else 0.) - c
        disc[m] = (selected[p]-m**(-kappa))/j
        size[m] = (selected[p]-m**(-kappa))*log(p)
    for x in (2, 17, n//3, n):
        unweighted, weighted = 0., 0.
        for m, p, j in ev:
            if m > x:
                continue
            u, h = m, 1
            while u <= x:
                unweighted += step[m]/h
                weighted += step[m]*log(m)
                h += 1
                u *= m
        assert abs(unweighted-disc[:x+1].sum()) < 1e-9
        assert abs(weighted-size[:x+1].sum()) < 1e-9


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bits', type=int, default=23, choices=range(13, 31))
    parser.add_argument('--alpha', type=float, nargs='+', default=[0.6, 0.8, 0.9])
    parser.add_argument('--unguarded', action='store_true')
    args = parser.parse_args()
    if not all(.5 < a < 1. for a in args.alpha):
        parser.error("each alpha must lie strictly between one half and one")
    theta = .75 if not args.unguarded else 25/24
    small = sieve(8192)
    events0 = powers(small)
    for alpha in args.alpha:
        selected, rows = scan(small, np.array(events0), 1-alpha, 13, .75, True)
        ref, d = slow(8192, 1-alpha, .75)
        assert ref == set(np.flatnonzero(selected))
        assert abs(d - rows[-1, 5]) < 1e-9
        inverse_shadow(small, events0, 1-alpha, selected)
        print(f"Checked alpha={alpha}, first selected primes", np.flatnonzero(selected)[:15])
    isprime = sieve(1 << args.bits)
    ev = np.array(powers(isprime))
    for alpha in args.alpha:
        selected, rows = scan(isprime, ev, 1-alpha, args.bits, theta, not args.unguarded)
        print(f"alpha={alpha}, theta={theta:.7f}, guard={not args.unguarded}")
        print('log2x  chosen   minPi    maxPi  maxWerr   maxBackErr   psiErr   backErr    closestDecision   blocked   primeShift')
        for bit in range(10, args.bits+1):
            mn,mx,r,t,m,d,g,p,b,h,j,shift = rows[bit]
            print(f"{bit:3} {m:8.0f} {mn:8.4f} {mx:8.4f} {r:8.3f} {t:11.2f} "
                  f"{p:+10.2f} {b:+10.2f} {h:13.3g} {j:9.0f} {shift:+10.3f}")
        del selected


if __name__ == '__main__':
    main()
