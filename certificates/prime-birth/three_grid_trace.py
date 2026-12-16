"""Exact checks for the three-target trace argument in problem 931.

The witness is checked in rational arithmetic. Polynomial coefficient
comparisons below use SymPy. No assumption on Vojta is tested by this file.
"""
from fractions import Fraction as Q
from math import prod

from sympy import Rational, diff, expand, simplify, sqrt, symbols


def choose_two(z):
    return z * (z - 1) / 2


def check_grid():
    z = symbols("z")
    b = choose_two(z)
    rows = [Rational(2,5) + 3*z/5 + b/15,
            Rational(2,3) - 4*z/15 - 2*b/15,
            1 - z/3 + b/15]
    cols = [z/3 - 2*b/3, 4*b/3, Rational(4,3) - z/3 - 2*b/3]
    for i in range(3):
        for j in range(3):
            u = rows[i].subs(z, j)
            v = cols[j].subs(z, i)
            assert u >= 0 and v >= 0
            assert u + v + (Rational(3,5) if i == j else 0) >= 1
    assert expand(rows[2] - (z-5)*(z-6)/30) == 0
    # The only unmatched parameter has coordinate b in (2,5].
    # Positivity of the last row follows from both factors being <= 0.
    print("All nine cells and the unmatched-row factorization passed.")

    r, u, v, a, h, c, k = symbols("r u v a h c k", positive=True)
    def trace(poly, first, second_binomial):
        p = expand(poly).as_poly(z)
        assert p.degree() <= 2
        return p.nth(0) + first*p.nth(1) + (2*second_binomial + first)*p.nth(2)
    total = Rational(3,5)
    for i in range(3):
        total += trace(rows[i], r*i+u, a+h*i+r**2*choose_two(Rational(i)))
        total += trace(cols[i], i/r+v, c+k*i+choose_two(Rational(i))/r**2)
    P = 4 - r + (r+r**2)/15 - Rational(2,3)*(1/r+1/r**2)
    assert simplify(total - P) == 0
    assert simplify(diff(P,r) + 1 - (1+2*r)/15 - Rational(2,3)*(1/r**2 + 2/r**3)) == 0
    phi = (1+sqrt(5))/2
    assert simplify(P.subs(r,phi) - (51-13*phi)/15) == 0
    r0 = Q(21,13)
    assert r0**2 - r0 - 1 < 0  # 21/13 < phi
    assert 1/r0**2 + 2/r0**3 < 1
    assert r0**2 - 6*r0 + 7 < 0 and 2*2 - 6*2 + 7 < 0
    assert 1 + Q(2,3) + Q(4,9) > 2
    assert (51-13*r0)/15 == 2
    print("Trace cancellation, derivative sign and strict endpoint bound passed.")


def direct_traces():
    # A sample pair of cubic polynomials. Sum over all sheets through
    # multiplication matrices in Q[X][t]/(f(t)-X), including ramification.
    from sympy import Matrix, rem
    x, t = symbols("x t")
    f = 3*t**3 + 2*t**2 - 4
    g = 5*t**3 - t**2 + 7*t + 1
    for first, second, ratio in [(f, g, Q(5,3)), (g, f, Q(3,5))]:
        cols = []
        for i in range(3):
            h = rem(t**i * second, first-x, t).as_poly(t)
            cols.append([h.nth(j) for j in range(3)])
        matrix = Matrix(cols).T
        for j in range(5):
            poly = expand((matrix**j).trace()/3).as_poly(x)
            assert poly.degree() == j and poly.nth(j) == ratio**j
    print("Trace through degree four checked on a sample cubic in both directions.")


def examples():
    def support(x, k):
        n = prod(range(x+1, x+k+1))
        ps = []
        p = 2
        while p*p <= n:
            if n % p == 0:
                ps.append(p)
                while n % p == 0:
                    n //= p
            p += 1
        if n > 1:
            ps.append(n)
        return ps
    for x,k,y,l in [(0,10,13,3), (2649,3,58562,3)]:
        assert x+k <= y and k >= l >= 3
        assert support(x,k) == support(y,l)
        print(f"[{x+1},{x+k}] and [{y+1},{y+l}] have support {support(x,k)}.")


if __name__ == "__main__":
    check_grid()
    direct_traces()
    examples()
