#!/usr/bin/env python3
"""Finite exact checks for after-the-square-correction.md. Standard library."""
from collections import defaultdict
from fractions import Fraction as Q
from math import isqrt
from functools import lru_cache


@lru_cache(None)
def mu(n):
    return 1 if n == 1 else -sum(mu(i) for i in range(1, n) if n%i == 0)


def profile(alpha, cutoff):
    kappa = 1 - alpha
    co = defaultdict(Q)
    for r in range(1, int(alpha/cutoff)+1):
        co[alpha/r] += Q(mu(r), r)
    for h in range(2, int(1/kappa)+1):
        a = Q(1,h)-kappa
        if a >= cutoff:
            co[a] -= Q(mu(h), h)
    return co


def modes(profile_in, cutoff):
    out = defaultdict(Q)
    for a, w in profile_in.items():
        for h in range(1, int(1/(1-a))+1):
            rate = Q(1,h)+a-1
            for j in range(1, int(rate/cutoff)+1):
                out[rate/j] += w*Q(mu(h), j*h)
    return {t: b for t, b in out.items() if b}


def real_trends():
    checked = set()
    for den in range(3, 44):
        for num in range(den//2+1, den):
            alpha = Q(num, den)
            if alpha in checked:
                continue
            checked.add(alpha)
            cut = Q(1, 96)
            assert modes(profile(alpha, cut), cut) == {alpha: Q(1)}
            plain = modes({alpha: Q(1)}, cut)
            assert plain[alpha/2] == Q(1,2)
            half = modes({alpha: Q(1), alpha/2: -Q(1,2)}, cut)
            assert half.pop(alpha) == 1
            top = max(half)
            assert top == max(alpha/3, alpha-Q(1,2))
            assert half[top] == (Q(1,3) if 4*alpha<3 else
                                 -Q(1,6) if 4*alpha==3 else -Q(1,2))
            tau = alpha-Q(1,2)
            shifts = defaultdict(list)
            for h in range(1, int(1/(2*(1-alpha)))+1):
                for j in range(1, 9):
                    t = (Q(1,2)-h*(1-alpha))/(j*h)
                    if t>0 and mu(h):
                        shifts[t].append((h,j))
            assert shifts.pop(max(shifts)) == [(1,1)]
            assert max(shifts) == tau/2
            assert shifts.pop(tau/2) == [(1,2)]
            assert max(shifts) <= max(tau/3, Q(1,4)-(1-alpha))
    print(f"{len(checked)} rational profiles, all trends through exponent 1/96")


def inversion(limit=2048):
    # Use the formal basis vectors log p, with arbitrary exact weights w_p.
    # The parameter h acts by w_p -> w_p^h.
    count = 0
    for p in range(2, limit+1):
        if any(p%d == 0 for d in range(2, isqrt(p)+1)):
            continue
        w = Q(p+1, 3*p+2)
        j, m = 1, p
        while m <= limit:
            got = sum(mu(h)*(w**h)**(j//h) for h in range(1,j+1) if j%h == 0)
            assert got == (w if j==1 else 0)
            # A second check in the power-count normalization.
            total = sum(Q(1,k)*sum(Q(mu(h)*w**(j//k//h),j//k)
                                     for h in range(1,j//k+1) if (j//k)%h == 0)
                        for k in range(1,j+1) if j%k == 0)
            assert total == w**j/j
            j, m = j+1, m*p
            count += 1
    print(f"{count} exact two-way power inversions through {limit}")


if __name__ == "__main__":
    inversion()
    real_trends()
