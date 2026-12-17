#!/usr/bin/env python3
"""Small exact checks on the proposed blind-count formula. Standard library only.

The Haar integral of monomials can be evaluated by orthogonality of alternants.
This verifier applies column shifts directly, retaining their signs.
"""
from collections import defaultdict
from fractions import Fraction as Q


def plus(dest, src, scale):
    for state, value in src.items():
        dest[state] += scale*value


def shift(state, j):
    """Multiply a Slater determinant by a power sum."""
    for k, v in enumerate(state):
        x = v+j
        if x in state:
            continue
        sign = (-1)**sum(min(v, x) < y < max(v, x) for y in state)
        yield tuple(sorted((*state[:k], x, *state[k+1:]))), sign


def polynomials(base, b, last, direction):
    # Direct differential recurrence in exterior coordinates.
    result = [base]
    for m in range(1, last+1):
        v = defaultdict(Q)
        for j in range(1, min(m, b)+1):
            for state, c in result[m-j].items():
                for target, sign in shift(state, j*direction):
                    v[target] -= Q(sign, m)*c
        result.append({s: value for s, value in v.items() if value})
    return result


def expectation_square(v):
    return sum(c*c for c in v.values())


def prediction(b, last):
    p = [Q(1)]
    for m in range(1, last+1):
        p.append(sum(p[-b:])/m)
    return p


def check_means():
    cases = 0
    for b in range(1, 7):
        last = 2*b+3
        p = prediction(b, last)
        for n in range(1, last+1):
            states = polynomials({tuple(range(n)): Q(1)}, b, last, 1)
            for m in range(1, last+1):
                if m <= n:
                    target = 0
                elif m == n+1:
                    target = p[m]**2
                elif n >= b and m <= n+b+1:
                    target = p[m]**2 + sum((j-n-1)*(p[j]-p[j-1])**2
                                            for j in range(n+2, m+1))
                else:
                    continue
                assert p[m]-expectation_square(states[m]) == target
                cases += 1
    print("exact mean identities", cases)


def check_differences():
    cases = 0
    for n in range(1, 8):
        base = tuple(range(n))
        positive = polynomials({base: Q(1)}, n+2, n+2, 1)
        products = [polynomials(v, n+2, n+2, -1) for v in positive]
        for r in range(n+3):
            for s in range(n+3):
                change = defaultdict(Q, products[r][s])
                if r and s:
                    plus(change, products[r-1][s-1], -1)
                actual = {v: x for v, x in change.items() if x}
                holes = {n-r, s-1}
                if max(r, s) > n+1 or len(holes) < 2:
                    assert not actual
                else:
                    key = tuple(x for x in range(-1, n+1) if x not in holes)
                    assert len(actual) == 1 and abs(actual[key]) == 1
                cases += 1
    print("two omitted columns", cases)


def check_noise():
    # Equality of triangular noisy and deconvolved moments for rational noise.
    for b in range(1, 10):
        size = b+2
        for variance in [Q(1, 25), Q(1, 1)]:
            coeff = []
            for sign in (-1, 1):
                h = [Q(1)]
                for m in range(1, size+1):
                    h.append(sign*variance*sum(h[m-j]/j for j in range(1, min(b, m)+1))/m)
                coeff.append(h)
            for j in range(size+1):
                assert sum(coeff[0][k]*coeff[1][j-k] for k in range(j+1)) == int(j == 0)
    print("noise convolution checks passed")


if __name__ == "__main__":
    check_differences()
    check_means()
    check_noise()
