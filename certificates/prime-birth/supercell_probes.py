#!/usr/bin/env python3
"""Read rotation actions on all sublattices from a permutation action on 91.

Use Probe.from_matrices(rotations) with the complete set of point operations
in primitive coordinates (column convention). Alternatively use Probe(table,
marks) with an abstract multiplication table, identity 0, and one fixed-point
bit mask per group element for the 91 states of index six. This second path
does not receive any matrices. See a-finite-measurement-of-crystal-symmetry.md.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import prod
from operator import index

from cubic_supercells import geometric, powers

I = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def matrix(a):
    a = tuple(tuple(index(x) for x in row) for row in a)
    if len(a) != 3 or any(len(row) != 3 for row in a):
        raise ValueError("expected a 3 by 3 integer matrix")
    return a


def dot(u, v):
    return sum(x*y for x, y in zip(u, v))


def cross(u, v):
    return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])


def det(a):
    return dot(a[0], cross(a[1], a[2]))


def adj(a):
    u, v, w = a
    return tuple(zip(cross(v, w), cross(w, u), cross(u, v)))


def mul(a, b):
    cols = tuple(zip(*b))
    return tuple(tuple(dot(row, v) for v in cols) for row in a)


def div_exact(a, d):
    if not d or any(x % d for row in a for x in row):
        raise ValueError("nonintegral matrix in the supplied basis")
    return tuple(tuple(x//d for x in row) for row in a)


def proper(a):
    a = matrix(a)
    s = det(a)
    if abs(s) != 1:
        raise ValueError("operation is not unimodular")
    return div_exact(a, s)


def normalize(v, p):
    unit = next((x % p for x in v if x % p), 0)
    if not unit:
        raise ValueError("zero projective vector")
    return tuple(x*pow(unit, -1, p) % p for x in v)


@lru_cache(maxsize=2)
def lines(p):
    return sorted({normalize(v, p) for v in product(range(p), repeat=3) if any(v)})


@lru_cache(maxsize=4096)
def index_six(a):
    """Images of the 7 x 13 pairs of hyperplanes, for a proper matrix."""
    inverse = tuple(zip(*adj(a)))
    maps = []
    for p in (2, 3):
        rows = lines(p)
        maps.append([rows.index(normalize([dot(c, v) for c in inverse], p))
                     for v in rows])
    return tuple(13*i+j for i in maps[0] for j in maps[1])


def multiplication(elements):
    ix = {a: i for i, a in enumerate(elements)}
    if not elements or elements[0] != I or len(elements) > 24:
        raise ValueError("expected a complete finite point group")
    try:
        return tuple(tuple(ix[mul(a, b)] for b in elements) for a in elements)
    except KeyError as error:
        raise ValueError("rotations are not closed under multiplication") from error


def group_data(table):
    n = len(table)
    all_ids = set(range(n))
    if (not 1 <= n <= 24 or any(len(row) != n or set(row) != all_ids for row in table)
            or any(table[0][i] != i or table[i][0] != i for i in all_ids)
            or any(table[table[a][b]][c] != table[a][table[b][c]]
                   for a, b, c in product(all_ids, repeat=3))):
        raise ValueError("expected a group table with identity 0")
    orders = []
    for g in range(n):
        t, order = g, 1
        while t:
            t = table[t][g]
            order += 1
        orders.append(order)
    return tuple(orders), tuple(row.index(0) for row in table)


def subgroups(table):
    seen = {frozenset([0])}
    todo = list(seen)
    while todo:
        h = todo.pop()
        for g in range(1, len(table)):
            if g in h:
                continue
            new, add = set(h), [g]
            while add:
                a = add.pop()
                if a not in new:
                    new.add(a)
                    for b in new:
                        add.extend((table[a][b], table[b][a]))
            group = frozenset(new)
            if group not in seen:
                seen.add(group)
                todo.append(group)
    return sorted(seen, key=lambda h: (len(h), sorted(h)))


TYPE = {(1, 1): "C1", (2, 2): "C2", (3, 3): "C3", (4, 4): "C4",
        (6, 6): "C6", (4, 2): "D2", (6, 3): "D3", (8, 4): "D4",
        (12, 6): "D6", (12, 3): "T", (24, 4): "O"}

# The code in each row names the finite correction to the common series.
# Format: geometric-series key, exceptional prime, polynomial coefficients.
RULES = {
    "C1":       ("C1", 2, (1,)),
    "C2_s":     ("C2_face", 2, (1, 3)),
    "C2_n":     ("C2_face", 2, (1, -1, 4)),
    "C3_s":     ("C3", 3, (1, 2)),
    "C3_n":     ("C3", 3, (1, -1, 3)),
    "C4_s":     ("C4", 2, (1, 1)),
    "C4_n":     ("C4", 2, (1, -1, 2)),
    "C6":       ("C3", 3, (1,)),
    "D2_P":     ("D2_face", 2, (1, 4, 1)),
    "D2_C":     ("D2_face", 2, (1, 0, 3, 2)),
    "D2_F":     ("D2_face", 2, (1, 0, 1, 0, 4)),
    "D2_I":     ("D2_face", 2, (1, -2, 7)),
    "D3_n":     ("D3", 3, (1, 0, 0, 3)),
    "D3_plus":  ("D3", 3, (1, 1, 2)),
    "D3_minus": ("D3", 3, (1, 3)),
    "D4_s":     ("D4", 2, (1, 2, 1)),
    "D4_n":     ("D4", 2, (1, 0, 1, 2)),
    "D6":       ("D3", 3, (1, 1)),
    "T_P":      ("T", 2, (1, 1, 1)),
    "T_F":      ("T", 2, (1, 0, 1, 0, 1)),
    "T_I":      ("T", 2, (1, 1, 1)),
    "O_P":      ("O", 2, (1, 1, 1)),
    "O_F":      ("O", 2, (1, 0, 1, 0, 1)),
    "O_I":      ("O", 2, (1, 1, 1)),
}


@lru_cache(maxsize=65536)
def local(rule, p, e):
    key, special, coeff = RULES[rule]
    if p != special:
        coeff = (1,)
    a = list(coeff[:e+1])+[0]*max(0, e+1-len(coeff))
    for step, multiplier in geometric(key, p):
        for i in range(step, e+1):
            a[i] += multiplier*a[i-step]
    return a[e], a[e]-(a[e-3] if e >= 3 else 0)


def fixed(rule, n, unscaled=False):
    return prod(local(rule, p, e)[int(unscaled)] for p, e in powers(n))


def read_rule(kind, count, smaller, normal):
    """Recover one coefficient rule using simultaneous index-six counts."""
    choices = [key for key in RULES if key.split("_")[0] == kind and fixed(key, 6) == count]
    if len(choices) == 1:
        return choices[0]
    if kind == "D2" and count == 9:
        return "D2_C" if "C2_s" in smaller else "D2_F"
    if kind in ("T", "O") and count == 0:
        [k] = [rule for rule in normal if rule.startswith("D2_")]
        return kind+k[2:]
    raise ValueError((kind, count, choices))


class Probe:
    """Finite permutation measurement. The input action must come from a lattice."""

    @classmethod
    def from_matrices(cls, operations):
        elements = tuple(sorted({proper(a) for a in operations}, key=lambda a: (a != I, a)))
        table = multiplication(elements)
        images = [index_six(a) for a in elements]
        result = cls.from_permutations(table, images)
        result.elements = elements
        return result

    @classmethod
    def from_permutations(cls, table, images):
        if len(images) != len(table) or any(sorted(p) != list(range(91)) for p in images):
            raise ValueError("expected an index-six permutation per group element")
        if any(tuple(images[table[i][j]]) != tuple(a[k] for k in b)
               for i, a in enumerate(images) for j, b in enumerate(images)):
            raise ValueError("inconsistent permutation action")
        if len(set(map(tuple, images))) != len(images):
            raise ValueError("expected a faithful index-six action")
        masks = [sum(1 << j for j, k in enumerate(row) if j == k) for row in images]
        return cls(table, masks)

    def __init__(self, table, masks):
        self.table = tuple(map(tuple, table))
        self.elements = None
        orders, inverse = group_data(self.table)
        full = (1 << 91)-1
        if len(masks) != len(table) or masks[0] != full or any(not 0 <= m <= full for m in masks):
            raise ValueError("invalid fixed-point masks")
        self.groups = subgroups(table)
        self.above = {h: [j for j in self.groups if h < j] for h in self.groups}
        self.rules, self.classes, self.class_of = {}, {}, {}

        def conjugates(h, group):
            return {frozenset(table[table[a][g]][inverse[a]] for g in h) for a in group}

        for h in self.groups:
            kind = TYPE[len(h), max(orders[g] for g in h)]
            bits = full
            for g in h:
                bits &= masks[g]
            below = [j for j in self.groups if j < h]
            normal = [self.rules[j] for j in below if len(j) == 4 and len(conjugates(j, h)) == 1]
            self.rules[h] = read_rule(kind, bits.bit_count(), [self.rules[j] for j in below], normal)
        serial = Counter()
        for h in self.groups:
            if h in self.class_of:
                continue
            orbit = conjugates(h, range(len(table)))
            rule = self.rules[h]
            if any(self.rules[j] != rule for j in orbit):
                raise ArithmeticError("inconsistent counts on conjugate subgroups")
            serial[rule] += 1
            name = rule if serial[rule] == 1 else rule+"."+str(serial[rule])
            self.classes[name] = h, len(orbit)
            for j in orbit:
                self.class_of[j] = name

    def counts(self, n, unscaled=False):
        """Return all subgroup fixed counts and exact counts per individual subgroup."""
        per_rule = {k: fixed(k, n, unscaled) for k in set(self.rules.values())}
        marks = {h: per_rule[k] for h, k in self.rules.items()}
        exact = {}
        for h in reversed(self.groups):
            v = marks[h]-sum(exact[j] for j in self.above[h])
            if v < 0:
                raise ArithmeticError((h, n, v))
            exact[h] = v
        return marks, exact

    def profile(self, n, unscaled=False):
        """Return the oriented total and orbit counts by stabilizer conjugacy class."""
        marks, exact = self.counts(n, unscaled)
        result = {}
        size = len(self.table)
        for label, (h, copies) in self.classes.items():
            count, r = divmod(len(h)*copies*exact[h], size)
            if r:
                raise ArithmeticError((h, n, r))
            result[label] = count
        total = marks[self.groups[0]]
        if total != sum(k*(size//len(self.classes[name][0])) for name, k in result.items()):
            raise ArithmeticError("orbit partition failed")
        return total, result
