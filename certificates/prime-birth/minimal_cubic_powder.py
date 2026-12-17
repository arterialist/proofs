#!/usr/bin/env python3
"""Exact six-line designs at the least indices of the three cubic parents.

Checks very small cells by enumeration. For the index-eight face-centered
cell also optimize the choice of six among its first twelve isolated lines.
Calculations use integers and fractions. Decimal fields are just for reading.
"""

import csv
import sys
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, sqrt

from check_cubic_supercells import BASIS, hnf, rotations
from six_powder_lines import design, rank_int
from supercell_probes import adj, det, dot, matrix, mul

CELLS = [
    ("sc", ((3, 1, 0), (0, 3, 2), (0, 0, 1)), 45),
    ("fcc", ((2, 1, 0), (0, 2, 1), (0, 0, 2)), 140),
    ("bcc", ((1, 0, 0), (0, 2, 0), (0, 0, 3)), 360),
]


def nontrivial(a, rots):
    n = det(a)
    b = adj(a)
    for r in rots:
        if all(x % n == 0 for row in mul(b, mul(r, a)) for x in row):
            return True
    return False


def shells(a, limit):
    n = det(a)
    b = adj(a)
    bounds = [isqrt(dot(c, c) * limit) // n for c in zip(*a)]
    lines = {}
    for indices in product(*(range(-m, m + 1) for m in bounds)):
        v = tuple(dot(c, indices) for c in zip(*b))
        k = dot(v, v)
        if 0 < k <= limit and v > (0, 0, 0):
            lines.setdefault(k, []).append(v)
    return dict(sorted(lines.items()))


def inverse_int(v):
    """Determinant and adjugate of a full-rank integer 6 by 6 matrix."""
    m = [list(map(int, row)) + [int(i == k) for k in range(6)] for i, row in enumerate(v)]
    previous = 1
    for j in range(6):
        if not m[j][j]:
            i = next(i for i in range(j + 1, 6) if m[i][j])
            m[j], m[i] = m[i], [-t for t in m[j]]
        p = m[j][j]
        for i in range(6):
            if i == j:
                continue
            new = [p * x - m[i][j] * y for x, y in zip(m[i], m[j])]
            assert all(x % previous == 0 for x in new)
            m[i] = [x // previous for x in new]
        previous = p
    return previous, [row[6:] for row in m]


def evaluate(lines):
    lengths = list(lines)
    selected = {k: w[0] for k, w in lines.items() if len(w) == 1 and k < lengths[-1]}
    design_rows = dict(zip(selected, design(list(selected.values()))))
    gap = {k: min(F(abs(k - r), k + r) for r in lengths if r != k) for k in selected}
    for ks in combinations(selected, 6):
        a = [design_rows[k] for k in ks]
        if rank_int(a) < 6:
            continue
        determinant, inv = inverse_int(a)
        scaled = [[i * k for i, k in zip(row, ks)] for row in inv]
        energy = 0
        for signs in product((-1, 1), repeat=5):
            delta = [dot(row, (1, *signs)) for row in scaled]
            energy = max(energy, sum(x * x * w for x, w in zip(delta, (1, 1, 1, 2, 2, 2))))
        yield ks, abs(determinant), min(gap[k] for k in ks), F(energy, determinant**2)


def run():
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(
        (
            "parent",
            "index",
            "policy",
            "squared_lengths",
            "abs_det",
            "separation",
            "gain_squared",
            "gain_decimal",
        )
    )
    rots = [matrix(r) for r, _, _ in rotations()]
    for name, h, limit in CELLS:
        n = det(h)
        p = matrix(BASIS[name])
        for m in range(1, n + 1):
            free = [a for a in hnf(m) if not nontrivial(mul(p, a), rots)]
            assert len(free) == (24 if m == n else 0)
        assert h in free
        a = mul(p, h)
        lines = shells(a, limit)
        assert max(lines) == limit
        options = list(evaluate(lines))
        print(name, n, len(options), "valid designs", file=sys.stderr)
        first = options[0]
        robust = min(options, key=lambda row: (-row[2], row[3], row[0]))
        quiet = min(options, key=lambda row: (row[3], -row[2], row[0]))
        for label, (ks, d, r, g) in (("first", first), ("separation", robust), ("gain", quiet)):
            assert all(any(dot(c, lines[k][0]) % det(a) for c in zip(*p)) for k in ks)
            out.writerow(
                (name, n, label, " ".join(map(str, ks)), d, str(r), str(g), f"{sqrt(g):.9f}")
            )


if __name__ == "__main__":
    run()
