#!/usr/bin/env python3
"""Integer tests of the sharp width, gap and noise results for window products.

Uses only the Python 3.10+ standard library. Run with assertions enabled.
"""

from collections import Counter
from fractions import Fraction as F
from random import Random
import sys


def depth(H, W):
    assert 3 <= H <= W
    return max(0, ((W-1)//H).bit_length()-1)


def design(H, r):
    """Return coefficients before division by 2**r - 1."""
    assert H >= 3 and r >= 1
    a = Counter()
    a[H+1, 0] += 2**r
    a[H, 1] -= 2**r
    for i in range(1, r):
        n = H*2**i
        a[n, 1] -= 2**(r-i)
        a[n, 2] += 2**(r-i)
    a[H*2**r+1, 0] -= 1
    a[H*2**r, 2] += 1
    return dict(a)


def witness(H, W):
    """Integer coefficients of the dual example. The error unit here is 2L."""
    r = depth(H, W)
    L = 2**r-1
    u = [0]*(2*W+5)
    u[:3] = [2*(L+1), -2*L, 2*(L+1)]
    u[H] = 1
    for t in range(H+1, 2*W+3):
        j = ((t-1)//H).bit_length()-1
        if t % 2 == 0:
            u[t] = -2*(2**j-1)
    return u


def dual_test(H, W):
    L = 2**depth(H, W)-1
    u = witness(H, W)
    assert u[0]-2*u[1]+u[2] == 8*L+4
    for n in range(H, W+1):
        for g in range(3):
            c = u[g]-2*u[n+g]+u[2*n+g]
            assert abs(c) <= 2*L


def identity_test(H, r):
    a = design(H, r)
    assert min(n for n, _ in a) == H
    assert max(n for n, _ in a) == H*2**r+1
    assert len(a) == 2*r+2
    L = 2**r-1
    assert sum(map(abs, a.values())) == 4*L+2
    # Check the polynomial identity after multiplication by (1-z)^2.
    p = Counter()
    for (n, g), v in a.items():
        p[g] += v
        p[g+n] -= 2*v
        p[g+2*n] += v
    assert p == Counter({0: L, 1: -2*L, 2: L})


def triangular(P, n, m, g):
    """P[d] counts lag d. P[0] is zero and ignored."""
    return sum(max(0, min(d-g, n, m, n+m+g-d))*v
               for d, v in enumerate(P))


def example(H, W):
    u = witness(H, W)
    P = [0]+[u[d-1]-2*u[d]+u[d+1] for d in range(1, len(u)-1)]
    positive = [max(v, 0) for v in P]
    negative = [max(-v, 0) for v in P]
    return positive, negative


def literal_test(H, W):
    x, y = example(H, W)
    r = depth(H, W)
    L = 2**r-1
    assert x[1]-y[1] == 8*L+4
    for n in range(H, W+1):
        for g in range(3):
            a = triangular(x, n, n, g)
            b = triangular(y, n, n, g)
            assert abs(a-b) <= 2*L
    if r:
        for p in (x, y):
            v = sum(c*triangular(p, n, n, g) for (n, g), c in design(H, r).items())
            assert v == p[1]*L


def decode(c, H, r, d, modulus=None):
    raw = sum(v*c[n, d-1+g] for (n, g), v in design(H, r).items())
    L = 2**r-1
    if modulus is not None:
        return (raw*pow(L, -1, modulus)) % modulus
    assert raw % L == 0
    return raw//L


def main():
    count = 0
    for H in range(3, 74):
        for r in range(1, 26):
            identity_test(H, r)
        for W in range(H, 701):
            dual_test(H, W)
            count += 1
    print("Exact polynomial tests:", 71*25, "dual tests:", count)
    for H in range(3, 10):
        for W in range(H, 8*H+3):
            literal_test(H, W)
    rng = Random(20261217)
    for _ in range(500):
        H, r, d = rng.randrange(3, 65), rng.randrange(1, 6), rng.randrange(1, 65)
        P = [0]+[rng.randrange(512) for _ in range(500)]
        v = {(n, d-1+g): triangular(P, n, n, d-1+g) for n, g in design(H, r)}
        assert decode(v, H, r, d) == P[d]
        w = {k: val % 256 for k, val in v.items()}
        assert decode(w, H, r, d, 256) == P[d] % 256
        # Adjacent lengths, unequal lengths permitted in the middle.
        assert (triangular(P, H+1, H+1, d-1) - 2*triangular(P, H+1, H, d)
                + triangular(P, H, H, d+1)) == P[d]
    print("Literal ambiguity examples, 500 direct and modular synthetic tests passed.")
    for W in (128, 129, 256, 257, 512, 513, 1025):
        r = depth(64, W)
        print("H=64", "W="+str(W), "r="+str(r),
              4+F(2, 2**r-1) if r else "unidentifiable")
    if "--example" in sys.argv:
        x, y = example(64, 128)
        for p in (x, y):
            print({d: a for d, a in enumerate(p) if a})


if __name__ == "__main__":
    main()
