#!/usr/bin/env python3
"""Count cubic supercell shapes by their exact parent rotation stabilizer.

Inputs are a Bravais lattice (sc, fcc, bcc) and positive integer volume factors.
Use --unscaled to exclude copies enlarged by a common integer. No third-party
packages. See counting-crystal-cells-by-symmetry.md for conventions and proof.
"""
from argparse import ArgumentParser
from collections import Counter
import csv
from functools import lru_cache
from itertools import permutations, product
from math import prod
import sys

PARENTS = ("sc", "fcc", "bcc")
TYPES = ("C1", "C2_face", "C2_edge", "C3", "C4", "D2_face", "D2_mixed",
         "D3", "D4", "T", "O")
SIZE = dict(zip(TYPES, (1, 2, 2, 3, 4, 4, 4, 6, 8, 12, 24)))


# The cube's proper rotations act as all permutations of the four long diagonals.
S4 = tuple(permutations(range(4)))
INDEX = {x: i for i, x in enumerate(S4)}
MUL = tuple(tuple(INDEX[tuple(x[j] for j in y)] for y in S4) for x in S4)


def generate(h, g):
    elements = set(h)
    todo = [g]
    while todo:
        new = todo.pop()
        if new not in elements:
            elements.add(new)
            for x in elements:
                todo.extend((MUL[x][new], MUL[new][x]))
    return frozenset(elements)


def subgroup_type(h):
    if len(h) not in (2, 4):
        return {1: "C1", 3: "C3", 6: "D3", 8: "D4", 12: "T", 24: "O"}[len(h)]
    has_edge = any(sum(i == x for i, x in enumerate(S4[g])) == 2 for g in h)
    if len(h) == 2:
        return "C2_edge" if has_edge else "C2_face"
    if any(MUL[g][g] for g in h):
        return "C4"
    return "D2_mixed" if has_edge else "D2_face"


@lru_cache(maxsize=1)
def incidence():
    known = {frozenset([0])}
    todo = list(known)
    while todo:
        h = todo.pop()
        for g in range(1, 24):
            if g in h:
                continue
            bigger = generate(h, g)
            if bigger not in known:
                known.add(bigger)
                todo.append(bigger)
    if len(known) != 30:
        raise ArithmeticError("wrong number of rotation subgroups")
    names = {h: subgroup_type(h) for h in known}
    sizes = Counter(names.values())
    above = {}
    for h, name in names.items():
        counts = Counter(names[j] for j in known if h < j)
        if above.setdefault(name, counts) != counts or len(h) != SIZE[name]:
            raise ArithmeticError("inconsistent conjugacy classes")
    return sizes, above


@lru_cache(maxsize=4096)
def powers(n):
    if not isinstance(n, int) or n <= 0:
        raise ValueError("expected a positive integer index")
    factors = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            factors.append((p, e))
        p = p+1 if p == 2 else p+2
    if n != 1:
        factors.append((n, 1))
    return tuple(factors)


# Subspaces of F_2^3 with all three projections nonzero. Bits are x,y,z.
FULL = frozenset(range(8))
EVEN = frozenset((0, 3, 5, 6))
LINE = frozenset((0, 7))
XY = frozenset((0, 3, 4, 7))
SUBSPACES = (FULL, EVEN, LINE, XY, frozenset((0, 5, 2, 7)), frozenset((0, 6, 1, 7)))


def swap_xy(v):
    return (v & 4) | ((v & 1) << 1) | ((v & 2) >> 1)


@lru_cache(maxsize=9)
def parity_polynomial(parent, kind):
    """Return the finite polynomial at two in the signed-axis count."""
    quarter = kind == "D4"
    targets = ((XY, LINE, EVEN) if kind == "D2_mixed" else (FULL, EVEN, LINE))
    target = targets[PARENTS.index(parent)]
    codim = (8//len(target)).bit_length()-1
    groups = (3, 4) if quarter else (1, 2, 4)
    coef = Counter()
    for u in SUBSPACES:
        if quarter and any(swap_xy(v) not in u for v in u):
            continue
        for parities in product((0, 1), repeat=len(groups)):
            odds = sum(g for odd, g in zip(parities, groups) if odd)
            if any((v & odds) not in target for v in u):
                continue
            start = (8//len(u)).bit_length()-1-codim
            poly = {start: 1}
            for odd, g in zip(parities, groups):
                weight = bin(g).count("1")
                nxt = Counter()
                for k, value in poly.items():
                    if odd:
                        nxt[k] += value
                    nxt[k+weight] += -value if odd else value
                poly = nxt
            if min(poly) < 0:
                raise ArithmeticError("negative index exponent")
            coef.update(poly)
    return tuple(coef[k] for k in range(max(coef)+1))


def auxiliary(parent, kind, p):
    """Finite coefficients multiplying geometric series at p."""
    if p == 2:
        if kind in ("T", "O"):
            return (1, 0, 1, 0, 1) if parent == "fcc" else (1, 1, 1)
        if kind in ("D4", "D2_mixed", "D2_face"):
            return parity_polynomial(parent, kind)
        if kind in ("C2_face", "C2_edge"):
            return (1, 3) if (parent, kind) == ("sc", "C2_face") else (1, -1, 4)
        if kind == "C4":
            return (1, 1) if parent == "sc" else (1, -1, 2)
    if p == 3:
        if kind == "C3":
            return (1, -1, 3)
        if kind == "D3":
            return (1, 0, 0, 3)
    return (1,)


def geometric(kind, p):
    """Pairs (step, multiplier) for factors 1/(1 - multiplier*x^step)."""
    if kind == "C1":
        return (1, 1), (1, p), (1, p*p)
    if kind in ("C2_face", "C2_edge"):
        return (1, 1), (1, 1), (1, p)
    if kind == "C3":
        return (1, 1), (1, 1), (1, (0, 1, -1)[p % 3])
    if kind == "C4":
        return (1, 1), (1, 1), (1, (0, 1, 0, -1)[p % 4])
    if kind in ("D2_face", "D2_mixed"):
        return ((1, 1),)*3
    if kind in ("D3", "D4"):
        return (1, 1), (2, 1)
    if kind in ("T", "O"):
        return ((3, 1),)
    raise ValueError(kind)


@lru_cache(maxsize=65536)
def local_pair(parent, kind, p, e):
    extra = auxiliary(parent, kind, p)
    f = list(extra[:e+1])+[0]*max(0, e+1-len(extra))
    for step, multiplier in geometric(kind, p):
        for j in range(step, e+1):
            f[j] += multiplier*f[j-step]
    return f[e], f[e]-(f[e-3] if e >= 3 else 0)


def fixed_counts(parent, n, unscaled=False):
    """For one representative H of each class, count cells fixed by H."""
    if parent not in PARENTS:
        raise ValueError(parent)
    terms = powers(n)
    return {kind: prod(local_pair(parent, kind, p, e)[int(unscaled)]
                       for p, e in terms) for kind in TYPES}


def profile(parent, n, unscaled=False):
    """Return (oriented sublattice count, rotation-class counts by stabilizer)."""
    counts = fixed_counts(parent, n, unscaled)
    multiplicity, above = incidence()
    exact = {}
    result = {}
    for kind in reversed(TYPES):
        value = counts[kind]-sum(m*exact[k] for k, m in above[kind].items())
        exact[kind] = value
        orbits, remainder = divmod(value*multiplicity[kind]*SIZE[kind], 24)
        if value < 0 or remainder:
            raise ArithmeticError((parent, n, kind, value, remainder))
        result[kind] = orbits
    if sum(result[k]*(24//SIZE[k]) for k in TYPES) != counts["C1"]:
        raise ArithmeticError("orbits do not partition the cells")
    return counts["C1"], {k: result[k] for k in TYPES}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("parent", choices=(*PARENTS, "all"))
    parser.add_argument("index", type=int, nargs="+")
    parser.add_argument("--unscaled", action="store_true",
                        help="omit common integer enlargements")
    args = parser.parse_args()
    parents = PARENTS if args.parent == "all" else (args.parent,)
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("parent", "index", "unscaled", "oriented", "classes", *TYPES))
    for n in args.index:
        if n < 1:
            parser.error("volume factor must be positive")
        for name in parents:
            count, detail = profile(name, n, args.unscaled)
            table.writerow((name, n, int(args.unscaled), count, sum(detail.values()),
                            *detail.values()))


if __name__ == "__main__":
    main()
