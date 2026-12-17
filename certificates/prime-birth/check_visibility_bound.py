"""Check the multiscale majorant for visibility on the raw prime dial.

Inputs: the adjacent rational certificate and Odlyzko zeros1.gz. Python 3.10+,
python-flint 0.9.0 and NumPy. Assertions must be on. The verifier needs no
optimizer. The full run includes zero isolation and the finite resonance test.
"""

from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import combinations_with_replacement
import json
from math import lcm
from pathlib import Path

import numpy as np
from flint import arb, acb, ctx

from zeros_to_clock import HEIGHT, load, verify_frequencies


COUNT = 8192
SINGLES = 19000
SCALE = 10**14


def nonresonance(table):
    """Exclude nontrivial signed relations with at most four summands."""
    integers = []
    for i, y in enumerate(table[:SINGLES], 1):
        u = acb.zeta_zero(i).imag
        assert abs(u-y) < arb("4e-9")
        nearest = (u*SCALE + arb(1)/2).floor().unique_fmpz()
        assert nearest is not None
        num = int(nearest)
        assert abs(u*SCALE-num) < arb(1)/2
        assert 0 < num < 2**62 and (not integers or num > integers[-1])
        integers.append(num)

    # One positive representative of every signed form of length 1 or 2.
    # Pairing opposite signs at the same index produces only the zero form.
    a = np.asarray(integers, dtype=np.int64)
    assert integers[-1] > 2*integers[COUNT-1]+2
    forms = np.empty(COUNT**2+SINGLES, dtype=np.int64)
    forms[:SINGLES] = a
    offset = SINGLES
    for i in range(COUNT):
        forms[offset:offset+i+1] = a[i]+a[:i+1]
        offset += i+1
        forms[offset:offset+i] = a[i]-a[:i]
        offset += i
    assert offset == len(forms)
    forms.sort()
    space = int(np.min(np.diff(forms)))
    assert forms[0] > 2 and space > 2
    print("Positive forms, least rounded separation, scale", offset, space, SCALE)


def zeros(n):
    return [[F(0) for _ in range(n)] for _ in range(n)]


def positive(mat):
    """Exact symmetric fraction-free elimination, testing leading minors."""
    n = len(mat)
    common = lcm(*(v.denominator for row in mat for v in row))
    m = [[v.numerator*(common//v.denominator) for v in row] for row in mat]
    assert m == list(map(list, zip(*m)))
    prev = 1
    for k in range(n):
        pivot = m[k][k]
        assert pivot > 0, (k, n)
        for i in range(k+1, n):
            for j in range(i, n):
                value = m[i][j]*pivot-m[k][i]*m[k][j]
                m[i][j], rem = divmod(value, prev)
                assert not rem
        prev = pivot


def unpack(tri, unit, n):
    mat = zeros(n)
    assert len(tri) == n
    for i, row in enumerate(tri):
        assert len(row) == n-i
        for j, v in enumerate(row, i):
            assert type(v) is int
            mat[i][j] = mat[j][i] = F(v, unit)
    positive(mat)
    return mat


def rational_part(data):
    unit = data["scale"]
    widths = [F(t, 10**6) for t in data["widths"]]
    d = [F(v, unit) for v in data["normalizers"]]
    assert data["count"] == COUNT and min(d) > 0 and min(widths) > 0
    n = len(d)
    assert n == 2*len(widths)-1
    z = widths[0]
    tests = [(z, z)]+[(v, z) for v in widths[1:]]+[(z, v) for v in widths[1:]]
    # The remaining comparisons are identities between secant slopes.
    rows = zeros(n)
    for i in range(n):
        rows[i][i] = F(1)
    for i, a in enumerate(widths[1:], 1):
        for j, b in enumerate(widths[1:], len(widths)):
            v = [F(0)]*n
            v[0], v[i], v[j] = -2*z/d[0], (a+z)/d[i], (b+z)/d[j]
            rows.append(v)
    basis = ([()]+[(i,) for i in range(n)]
             +list(combinations_with_replacement(range(n), 2))
             +[(i+n,) for i in range(n)])
    size = len(basis)
    p = unpack(data["bound"], unit, size)
    assert len(rows) == len(data["tests"])
    a = zeros(size)
    a[0][0] = F(1)
    for matrix, row in zip(data["tests"], rows):
        u = unpack(matrix, unit, n+1)
        c = sum(t*y for t, y in zip(row, d))/2
        assert c > 0
        for j in range(n+1):
            for k in range(n+1):
                a[j][k] += c*u[j][k]
                jk = basis.index(tuple(sorted(basis[j]+basis[k])))
                for m, r in enumerate(row):
                    if r:
                        a[jk][m+1] -= r*u[j][k]
                        a[jk][size-n+m] -= r*u[j][k]
    # Products with equal exponent lists represent the same monomial.
    same = {}
    for i, x in enumerate(basis):
        for j in range(i, size):
            key = tuple(sorted(x+basis[j]))
            same.setdefault(key, []).append((i, j))
    identities = [(ls[0], y) for ls in same.values() for y in ls[1:]]
    assert len(identities) == len(data["equalities"])
    for ((i, j), (k, l)), v in zip(identities, data["equalities"]):
        a[i][j] -= F(v, unit)
        a[k][l] += F(v, unit)
    positive([[p[i][j]-(a[i][j]+a[j][i])/2 for j in range(size)]
              for i in range(size)])
    print("Positive definite matrices, basis, identities:",
          len(rows)+2, size, len(identities), flush=True)
    return tests, d, basis, p


def real(x):
    return arb(x.numerator)/x.denominator


def covariance(table, tests, d):
    n = len(d)
    out = [[[arb(0) for _ in range(n)] for _ in range(n)] for _ in range(2)]
    widths = sorted({a for pair in tests for a in pair})
    fast = [real(v) for v in widths]
    pairs = [(widths.index(a), widths.index(b), real(v)) for (a, b), v in zip(tests, d)]
    mass = 2+arb.const_euler()-(4*arb.pi()).log()
    for index, value in enumerate(table):
        y = value+arb(0, "4e-9")
        mass -= 2/(y*y+arb(1)/4)
        sine = [(y*a).sin() for a in fast]
        cosine = [(y*a).cos() for a in fast]
        c, s = [], []
        for ia, ib, v in pairs:
            a, b = fast[ia], fast[ib]
            scale = 2*v/(y*y*a*b*(a+b))
            c.append(scale*(a+b-b*cosine[ia]-a*cosine[ib]))
            s.append(scale*(b*sine[ia]-a*sine[ib]))
        matrix = out[int(index >= COUNT)]
        for j in range(n):
            for k in range(j+1):
                matrix[j][k] += (c[j]*c[k]+s[j]*s[k])/2
    for matrix in out:
        for j in range(n):
            for k in range(j):
                matrix[k][j] = matrix[j][k]
    tail = mass*(1+arb(1)/(4*HEIGHT**2))/2
    assert 0 < tail < arb("0.0000221")
    print("Unseen inverse-square mass, positive side:", tail, flush=True)
    # The scalar variance bound on every linear combination of unseen terms.
    weights = [v/(fast[i]*fast[j]) for i, j, v in pairs]
    factor = 32*arb(HEIGHT).log()/HEIGHT**2*arb("0.0000221")*sum(weights)
    for i, v in enumerate(weights):
        out[1][i][i] += factor*v
    return out


def expected_upper(main, rest, basis, matrix):
    """All entries except two positive-semidefinite overestimates are exact."""
    n = len(main)

    def moment(form):
        if len(form) == 0:
            return arb(1)
        if len(form) % 2:
            return arb(0)
        if len(form) == 2:
            i, j = form
            if j < n:
                return main[i][j]
            return rest[i-n][j-n] if i >= n else arb(0)
        i, j, k, l = form
        assert l < n
        return (main[i][j]*main[k][l]+main[i][k]*main[j][l]
                +main[i][l]*main[j][k])

    return sum(real(matrix[i][j])*moment(sorted(x+y))
               for i, x in enumerate(basis) for j, y in enumerate(basis))


def main():
    if not __debug__:
        raise SystemExit("Run with assertions on")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("zeros", type=Path)
    parser.add_argument("--reuse-frequency-check", action="store_true",
                        help="only after the full frequency checks have passed")
    args = parser.parse_args()
    ctx.prec = 96
    data = json.loads(Path(__file__).with_name("visibility_bound.json").read_text())
    tests, d, basis, p = rational_part(data)
    raw = load(args.zeros)
    if not args.reuse_frequency_check:
        verify_frequencies(raw)
        nonresonance(raw)
    ctx.prec = 128
    main_cov, rest = covariance(raw, tests, d)
    bound = expected_upper(main_cov, rest, basis, p)
    print("Visible upper certificate:", bound)
    print("Hidden lower certificate:", 1-bound)
    assert bound < arb("0.6491")


if __name__ == "__main__":
    main()
