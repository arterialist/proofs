#!/usr/bin/env python3
"""Independent checks for the arbitrary-deletion error bound.

The finite test uses the triangular autocorrelation in place of the smooth
autocorrelation. This suffices for the algebra and sign checks here. Rapid
Fourier decay in the proof uses a smooth test. Python standard library only.
"""
from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import cos, fsum, gcd, pi, prod

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def projections():
    removed = [3, 5, 11, 17, 19, 23, 29]
    probe = [17, 19, 23, 29]
    divisors = [(prod(v), (-1)**r) for r in range(len(removed)+1)
                for v in combinations(removed, r)]
    density = prod(1-Q(1,p) for p in removed)
    for q in probe:
        assert sum(Q(sign,d) for d,sign in divisors if not d%q) == -density/(q-1)
    for x in (127, 1313, 9201):
        def value(n):
            return 2*(1-n/x)*fsum(cos(2*pi*(n%q)/q) for q in probe)
        direct = fsum(value(n) for n in range(1,x+1)
                      if all(n % p for p in removed))
        vals = []
        for d,sign in divisors:
            if d > x:
                continue
            row = fsum(value(n) for n in range(d,x+1,d))
            assert row >= -len(probe)-1.e-9
            assert abs(row)**3 <= row**3 + 2*len(probe)*row**2+1.e-7
            vals.append(sign*row)
        assert abs(fsum(vals)-direct) < 1.e-9
    print("Direct and inclusion-exclusion projections, full main term and cubic signs passed.")


def cross(x,y):
    return (x[1]*y[2]-x[2]*y[1], x[2]*y[0]-x[0]*y[2], x[0]*y[1]-x[1]*y[0])


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def rank_and_check(rows, q, m, tau):
    # All rows in the signed box, including the origin.
    n = len(rows)
    if n <= 1:
        return 0
    w = max((cross(x,y) for x,y in combinations(rows,2)),key=lambda w: dot(w,w))
    if not any(w):
        v = next(v for v in rows if any(v))
        primitive = tuple(t//gcd(*v) for t in v)
        assert all(not any(cross(y,primitive)) for y in rows)
        assert n <= 1+2*m//max(map(abs,primitive))
        return 1
    if any(dot(w,z) for z in rows):
        # Every lattice tetrahedron has volume >= 1/6.
        assert n <= 24*(2*m)**2*2*min(q)*tau
        return 3
    g = gcd(*w)
    primitive = [u//g for u in w]
    assert n <= 24*g
    for i,j in combinations(range(3),2):
        diff = abs(q[i]*primitive[i]-q[j]*primitive[j])
        assert diff*g <= 2*q[i]*q[j]*m*tau
    return 2


def near_coincidences():
    primes = [17,19,23,29,31]
    m = 3
    raw = range(-m,m+1)
    all_num = [tuple(v) for v in product(raw,repeat=3)]
    freq = sorted(Q(j,q) for q in primes for j in raw if j)
    rank_counts = Counter()
    for tau in (Q(1,19000), Q(1,2600), Q(1,401), Q(1,140), Q(1,40)):
        total = sum(bisect_right(freq,tau-a-b)-bisect_left(freq,-tau-a-b)
                    for a,b in product(freq, repeat=2))
        grouped = 0
        for q in product(primes,repeat=3):
            coef = [prod(q)//p for p in q]
            within = [v for v in all_num if abs(dot(v,coef))*tau.denominator
                      <=prod(q)*tau.numerator]
            hits = [v for v in within if all(v)]
            grouped += len(hits)
            if len(set(q)) == 3:
                rank_counts[rank_and_check(within,q,m,tau)] += 1
                a,b,c = q
                for i,j,k in hits:
                    r = i*b*c+j*a*c+k*a*b
                    assert r and (i*b+j*a)*(i*c+k*a) == i*r+j*k*a*a
                    assert (i*b+j*a)*(i*c+k*a) != 0
        assert total == grouped
        print("threshold", tau, "ordered near-triples", total)
    assert all(rank_counts[i] for i in range(1,4))
    print("Distinct-denominator boxes by dimension", sorted(rank_counts.items()))


def even_moment():
    freq = [Q(j,p) for p in (17,19,23,29,31) for j in (-2,-1,1,2)]
    for k in (2,3):
        # Orthogonality modulo the product is equivalent to cancellation
        # separately at every prime in this range of numerators.
        rational = Counter()
        separate = Counter()
        for values in product(freq, repeat=k):
            rational[sum(values)%1] += 1
            separate[tuple(sum(q.numerator for q in values if q.denominator == p)
                           for p in (17,19,23,29,31))] += 1
        assert sorted(rational.values()) == sorted(separate.values())
        print("moment", 2*k, "exact diagonal", sum(r*r for r in rational.values()))


def exponents():
    # Endpoint arithmetic from section 6. Slopes and monotonicity are in the proof.
    e = Q(1,50)
    h = Q(9,25)
    assert Q(1,2)-3*h/2+2*e == 0
    assert 2+2*h-1/h+(1+2*h)*e/(1-h) < 0
    assert Q(11,3)-Q(1,2)-Q(4,3)+8*e/3 < Q(189,100)
    assert 1+Q(1,2)+4*e <= Q(158,100)
    assert 2-3*e == Q(194,100)
    # Redundant rational grid check of the unsimplified comparisons.
    for hh in range(1,501):
        h = Q(hh,1000)
        a = 1-h
        b = 1/h+h-e
        B2 = max(2*(1+h)/(3*h), 2*(3+h)/(1+3*h))
        if h <= 2*e:
            assert b > B2
            continue
        lo, hi = max(0,h-e), h+e*h/a
        for u in [lo,hi,max(lo,min(b-2,hi))]:
            d = b-u
            w = max(0,2-d)
            terms = [2*a+u+w,a+2*u+w]
            if h <= Q(9,25):
                terms += [a+3*u+3-d]
            else:
                terms += [3*a+2*u+1-d, 5*a/2+u+w/2,
                          a+2*u, 7*a/3+2*u+2*(2-b)/3]
            assert (1+2*a)*d+max(terms)<3*(b-h)
        if a <= Q(4,5):
            assert min(b,B2) <= 5*a
    print("Exact endpoint inequalities and rational sample comparisons passed.")


if __name__ == "__main__":
    projections()
    near_coincidences()
    even_moment()
    exponents()
