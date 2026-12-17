#!/usr/bin/env python3
"""Predict supercell counts by exact stabilizer from a space group or cell.

Requires spglib 2.x. Hall settings and space-group numbers are different.
Use --group for the international number or --hall for an exact setting.
The input cell option takes JSON with keys lattice, positions and numbers
in the Python spglib convention (row lattice vectors, fractional sites).
"""
from argparse import ArgumentParser
import csv
from fractions import Fraction
from functools import lru_cache
from itertools import product
import json
from math import lcm
from pathlib import Path
import sys

import spglib

from supercell_probes import I, Probe, adj, det, div_exact, matrix, mul, proper


def triangular(n):
    """Column HNFs. Used only on the tiny conventional centering indices."""
    for a in range(1, n+1):
        if n % a:
            continue
        for b in range(1, n//a+1):
            if n % (a*b):
                continue
            for i, j, k in product(range(a), range(a), range(b)):
                yield ((a, i, j), (0, b, k), (0, 0, n//(a*b)))


def centering(values):
    """Return a primitive column basis numerator and its common denominator."""
    pure = set()
    for t in values:
        v = tuple(Fraction(float(x)).limit_denominator(6) for x in t)
        if len(v) != 3 or any(abs(float(x)-y) > 1e-8 for x, y in zip(v, t)):
            raise ValueError("expected conventional pure translations")
        pure.add(tuple(x % 1 for x in v))
    if (0, 0, 0) not in pure or len(pure) not in (1, 2, 3, 4):
        raise ValueError("invalid conventional centering")
    d = lcm(*(x.denominator for v in pure for x in v))
    if d not in (1, 2, 3):
        raise ValueError("unsupported conventional cell")
    vectors = [tuple(int(x*d) for x in v) for v in pure]
    vectors.extend(tuple(x*d for x in e) for e in I)
    n = d**3//len(pure)
    for b in triangular(n):
        if all(sum(x*y for x, y in zip(row, v)) % n == 0
               for row in adj(b) for v in vectors):
            return b, d
    raise ValueError("cannot recover primitive translations")


@lru_cache(maxsize=530)
def hall_operations(hall):
    if not 1 <= hall <= 530:
        raise ValueError("Hall setting must be 1 through 530")
    db = spglib.get_symmetry_from_database(hall)
    rotations = [matrix(r) for r in db["rotations"]]
    b, _ = centering(t for r, t in zip(rotations, db["translations"]) if r == I)
    result = {proper(div_exact(mul(adj(b), mul(a, b)), det(b))) for a in set(rotations)}
    return tuple(sorted(result, key=lambda a: (a != I, a)))


@lru_cache(maxsize=1)
def first_settings():
    results = {}
    for h in range(1, 531):
        results.setdefault(spglib.get_spacegroup_type(h).number, h)
    return results


def from_cell(cell, symprec=1e-5):
    """Use detected primitive translations. The numerical tolerance matters."""
    if not symprec > 0:
        raise ValueError("symprec must be positive")
    primitive = spglib.standardize_cell(cell, to_primitive=True, no_idealize=True,
                                       symprec=symprec)
    if primitive is None:
        raise ValueError("primitive translation search failed")
    data = spglib.get_symmetry_dataset(primitive, symprec=symprec)
    if data is None or sum(matrix(a) == I for a in data.rotations) != 1:
        raise ValueError("could not confirm primitive coordinates")
    return data.number, Probe.from_matrices(data.rotations)


def run():
    parser = ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--hall", type=int, help="Hall setting in 1..530")
    source.add_argument("--group", type=int, help="space-group number in 1..230")
    source.add_argument("--cell", type=Path, help="spglib cell in JSON")
    parser.add_argument("--symprec", type=float, default=1e-5)
    parser.add_argument("index", type=int, nargs="+")
    parser.add_argument("--unscaled", action="store_true", help="omit common enlargements")
    parser.add_argument("--detail", action="store_true", help="show every stabilizer class")
    args = parser.parse_args()
    if min(args.index) < 1:
        parser.error("indices must be positive")
    if args.cell is not None:
        a = json.loads(args.cell.read_text())
        number, probe = from_cell((a["lattice"], a["positions"], a["numbers"]), args.symprec)
        hall = ""
    else:
        if args.group is not None and not 1 <= args.group <= 230:
            parser.error("space-group number must be 1 through 230")
        hall = args.hall if args.group is None else first_settings()[args.group]
        if not 1 <= hall <= 530:
            parser.error("Hall setting must be 1 through 530")
        number = spglib.get_spacegroup_type(hall).number
        probe = Probe.from_matrices(hall_operations(hall))
    table = csv.writer(sys.stdout, lineterminator="\n")
    columns = list(probe.classes) if args.detail else ["C1"]
    table.writerow(("group", "hall", "effective_order", "index", "unscaled", "oriented",
                    "classes", *columns))
    for n in args.index:
        total, profile = probe.profile(n, args.unscaled)
        table.writerow((number, hall, len(probe.table), n, int(args.unscaled), total,
                        sum(profile.values()), *[profile[name] for name in columns]))


if __name__ == "__main__":
    run()
