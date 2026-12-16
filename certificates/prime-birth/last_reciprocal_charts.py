"""Finite checks for how-far-can-you-divide-a-sum.md. Run with assertions on.

Uses SymPy only for polynomial arithmetic over the rationals. The geometric
inequality, height facts and limiting arguments are not verified by this file.
"""
from itertools import permutations
from math import gcd, lcm, prod

from sympy import cancel, groebner, symbols


def empty_base_locus(num, den, a, b):
    """A polynomial identity showing that num and den have no common zero."""
    assert list(groebner([num, den], a, b)) == [1]


def check_charts():
    # Resolve the addition pencil at (infinity, 0). Each first chart
    # becomes [w : r(w-1)] on writing the slope as w-1.
    z, t, r, w, a, s = symbols("z t r w a s")
    for zz, tt in [(r, r * (w - 1)), (r * (w - 1), r)]:
        assert cancel((tt + zz) / (tt * zz) - w / (r * (w - 1))) == 0
    # The second blowup has charts w = r a and r = w a.
    for rr, ww, num, den, variables in [
        (r, r * a, a, r * a - 1, (r, a)),
        (w * a, w, 1, a * (w - 1), (w, a)),
    ]:
        assert cancel(ww / (rr * (ww - 1)) - num / den) == 0
        empty_base_locus(num, den, *variables)
    # For multiplication at (0,0) the local pencil is [x(t-1):t].
    # At (infinity,1) it is [s:z(1+s)], z=1/x, s=t-1.
    # Check the two charts over each original base point. Extraneous
    # components of a global chart, if any, must be excluded explicitly.
    for f, num, den in [
        ((r * a) * (r - 1) / r, a * (r - 1), 1),
        (r * (r * a - 1) / (r * a), r * a - 1, a),
        (r / (r * a * (1 + r)), 1, a * (1 + r)),
        ((r * a) / (r * (1 + r * a)), a, 1 + r * a),
    ]:
        assert cancel(f - num / den) == 0
        empty_base_locus(num, den, r, a)
    # The coordinate t=1/s at infinity has u = x on s=0
    # and transverse derivative du/dx = 1 in both cases.
    x = symbols("x")
    for u in [x + s, x * (1 - s)]:
        assert u.subs(s, 0) == x and u.diff(x).subs(s, 0) == 1


def check_orderings():
    # Force every order of six original terms by choosing the extra factors.
    # Use several bases including a nonsquarefree composite.
    checked = 0
    for base in (2, 3, 12):
        powers = [base ** (3**j) for j in range(1, 7)]
        for order in permutations(range(6)):
            terms = []
            prev = 0
            for i in order:
                prev = (prev // powers[i] + 1) * powers[i]
                terms.append(prev)
                n = len(terms)
                assert prev >= powers[n - 1]
                if n > 1:
                    m = lcm(*terms)
                    assert prod(terms) % (powers[n - 2] * m) == 0
                    total = sum(m // term for term in terms)
                    reduced = m // gcd(m, total)
                    assert prod(terms) % (powers[n - 2] * reduced) == 0
                    checked += 1
    return checked


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    check_charts()
    print("Checked 6 resolved charts and both intersections at infinity.")
    print(f"Checked {check_orderings():,} cumulative denominator bounds.")
