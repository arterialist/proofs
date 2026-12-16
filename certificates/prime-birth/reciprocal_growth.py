"""Exact checks for fast-reciprocal-sums-and-products.md, not the height input."""
from fractions import Fraction
from math import gcd
from sympy import cancel, symbols


def identities():
    a, b, p, q, t, x = symbols("a b p q t x")
    left, right = p - a*q, p - b*q
    c, d = b/(b-a), a/(a-b)
    for u, expected in [
        (p/q + 1/t, (right-left)**2/(a-b)),
        (p/q * (1-1/t), c*left**2+(d-c)*left*right-d*right**2),
    ]:
        r = cancel((u-a)*t*q)
        other = cancel((u-b)*t*q)
        assert cancel(r*right-other*left-expected) == 0
    exceptional = (3*x**2+a**2)/(2*(x**2-a**2))
    assert cancel(
        ((left*t-p)*right-left**2/2)
        .subs({p: x, q: 1, b: -a, t: exceptional})
    ) == 0
    assert cancel(x*(1-1/exceptional)-a-(x-a)**3/(3*x**2+a**2)) == 0


def gap_ranges():
    checked = 0
    for m in range(1, 201):
        for k in range(m):
            e = m + k
            # u has degree at most e+2m. Strict violation starts at e+m+1.
            for ell in range(e+m+1, e+2*m+1):
                max_left = 2*e + m - ell
                min_right = ell - m
                assert max_left < e < min_right
                assert 2*k < e < 2*m
                if m > 2*k and ell > 2*e:
                    assert max_left < m and min_right > m+2*k
                    assert 2*k < m and m+2*k < 2*m
                checked += 1
    return checked


def step_t(x, r):
    return (3*x*x+r)/(2*(x*x-r))


def quadratic_examples():
    a, b = 1, 1
    r = Fraction(1, 5)
    last_t = 0
    for _ in range(100):
        assert a % 2 == b % 2 == 1 and gcd(a, b) == 1
        assert 5*a*a-b*b == 4
        x = Fraction(a, b)
        t = (b*b+3)//2
        assert step_t(x, r) == t > last_t
        u = x*(1-Fraction(1, t))
        # Norm to the rationals of the cubic error identity.
        assert u*u-r == (x*x-r)**3/(3*x*x+r)**2
        assert step_t(u, r).denominator != 1
        last_t = t
        a, b = 9*a+4*b, 20*a+9*b
    return last_t.bit_length()


def record_bounds():
    # S denotes the log height two places before the last record.
    # L and U denote the last two increments in the limiting inequalities.
    scale = 500
    checked = 0
    for ell in range(2*scale+1):
        s1 = scale+ell
        for u in range(2*s1+1):
            s2 = s1+u
            if 3*ell <= 4*scale or u <= max(2*scale+ell, 4*scale):
                assert s2 <= 7*scale
            if ell <= scale:
                assert s2 <= 6*scale
                assert s1+4*u <= 18*scale
            elif u <= s1+scale:
                assert s2 <= 7*scale
                assert s1+4*u <= 5*s1+4*scale
            checked += 1
    # Both inequalities in the final display of section 4.
    assert 18**2 < 7**3 and 4**2 < (7-5)**2*7
    return checked


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    identities()
    print("Both determinant identities and both cubic step identities checked.")
    print(f"{gap_ranges():,} degree and order triples checked.")
    print(f"100 exact quadratic examples, last denominator t has {quadratic_examples()} bits.")
    print(f"{record_bounds():,} record configurations checked.")
