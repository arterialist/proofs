"""Sharp error radii for distinguishing the first bend overtone.

Run with assertions enabled. Assumes arbitrary additive errors on each
tabulated energy, except the ground-state zero. See the linked note for the
decision rules and why the integer certificates check a continuum of errors.
"""
import argparse
from fractions import Fraction as F
from itertools import chain, product
from pathlib import Path

from one_more_level import RANKS, UNIT, classify
from rotation_response import J0, J1, calibrate, from_sm3, only_positions, tables

PICK = (1, 1, 0)
assert J1 == ((1, 0, 1), PICK, (1, 1, 1))


def dot(u, v):
    assert len(u) == len(v)
    return sum(a*b for a, b in zip(u, v))


def coeff(w, s):
    """L1 norm after collecting coefficients shared within/across groups."""
    t = tuple(a-b for a, b in zip(w, s))
    return (sum(map(abs, w)) + abs(sum(w)) + sum(map(abs, s)) + abs(sum(s))
            + 3*sum(map(abs, t)) + 2*abs(sum(t)))


def guaranteed(own, rival):
    """Finite lower certificate. Equality requires a separate witness."""
    count = len(own)
    def for_sign(s):
        return max(F(dot(w, rival) - dot(s, own), coeff(w, s))
                   for w in product((-1, 0, 1), repeat=count))
    return min(for_sign(s) for s in product((-1, 1), repeat=count))


def radius(z, i, menu):
    own = [z[g][i] for g in menu]
    point, rival = min((guaranteed(own, [z[g][r] for g in menu]), r)
                       for r in RANKS if i != r)
    assert point > 0
    if len(menu) == 1:
        a = own[0]
        assert point == min(min(F(abs(a-z[menu[0]][r]), 4),
                                F(abs(a+z[menu[0]][r]), 14))
                            for r in RANKS if i != r)
    return point, rival


def residual(y, g, i, j):
    """Signed miss for candidate i at rest versus rank j in group g."""
    return y[g][j] - 2*y[g][1] + y[g][0] - y[J0][i] + 2*y[J0][1] - y[J0][0]


def safe(y, limit):
    """Order and nearest match stay fixed throughout the closed error box."""
    for arr in y.values():
        assert all(b-a > 2*limit for a, b in zip(arr, arr[1:]))
    for g in J1:
        for i in RANKS:
            for j in RANKS:
                if i != j:
                    assert abs(residual(y, g, i, j))-abs(residual(y, g, i, i)) > 14*limit


def directions(own, rival):
    """Candidate perturbations, in units of the allowed error."""
    for sign in (-1, 1):
        # Shifts every residual by the same 7*sign.
        yield {J0: (0, sign, -sign, -sign, -sign),
               **{g: (sign, -sign, sign, sign, sign) for g in J1}}
        # Change only the rival's energy in the first rotated group.
        row = [sign, -sign, sign, sign, sign]
        row[rival] = -sign
        yield {J0: (0, sign, -sign, -sign, -sign),
               **{g: (sign, -sign, sign, sign, sign) for g in J1}, J1[0]: row}
        # Shifts two selected residuals oppositely by 2*sign.
        v = [0]*5
        v[own], v[rival] = sign, -sign
        yield {J0: [-a for a in v], **{g: v for g in J1}}


def value_slope(a, b, f):
    """Absolute value and its right derivative at f for a+b*f."""
    x = a+b*f
    return abs(x), b if x > 0 else -b if x < 0 else abs(b)


def witness(y, i, j, f, menu, simultaneous=False):
    """Check equality or loss at f, and strict loss immediately to the right."""
    for direction in directions(i, j):
        assert direction[J0][0] == 0
        assert all(abs(d) <= 1 for row in direction.values() for d in row)
        differences = []
        for g in menu:
            def vs(k):
                return value_slope(residual(y, g, k, k), residual(direction, g, k, k), f)
            a, b = vs(i)
            c, d = vs(j)
            differences.append((c-a, d-b))
        if simultaneous:
            if all(pair < (0, 0) for pair in differences):
                return True
        elif sum(x for x, _ in differences) == 0 and sum(v for _, v in differences) < 0:
            return True
    return False


def inspect(groups):
    raw = {g: sorted(x for x, _ in groups[g])[:6] for g in (J0, *J1)}
    assert raw[J0][0] == 0 and all(len(v) >= 5 for v in raw.values())
    base = only_positions(groups[J0])
    training = [only_positions(groups[g]) for g in J1]
    chosen = calibrate(base, training, 2)[0]
    assert chosen == classify(groups[J0])["truth"]
    assert max(J1, key=lambda g: abs(raw[g][1]-raw[g][0]-base[0])) == PICK
    z = {g: {i: residual(raw, g, i, i) for i in RANKS} for g in J1}
    options = [(g,) for g in J1]+[J1]
    points = [radius(z, chosen, m) for m in options]
    limit, other = points[1]
    assert all(points[k][0] < limit for k in (0, 2, 3))
    safe(raw, limit)
    for menu, (bound, competitor) in zip(options, points):
        assert witness(raw, chosen, competitor, bound, menu)
    assert witness(raw, chosen, other, limit, J1, simultaneous=True)
    return chosen, other, tuple(r/UNIT for r, _ in points)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("cache", type=Path)
    p.add_argument("--fetch", action="store_true")
    args = p.parse_args()
    print("table | selected rank / competitor | radii 101 110 111 equal | exact fractions")
    sm = from_sm3(args.cache, args.fetch)
    for name, groups in chain(tables(args.cache, args.fetch), [("HDO-SM3", sm)]):
        i, j, vals = inspect(groups)
        print(f"{name:10} {i} {j}", *(f"{float(v):.6f}" for v in vals),
              "|", *(str(v) for v in vals))


if __name__ == "__main__":
    main()
