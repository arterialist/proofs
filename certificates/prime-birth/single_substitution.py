#!/usr/bin/env python3
"""One substitution in a monatomic Bravais lattice. Ideal geometry only.

Test all 14 Bravais types. Write a VASP-format example only on --example.
The Al and Cu labels and the length of 4.05 angstrom are illustrative inputs.
This is not a calculation of stability, forces or any electronic property.
"""
from argparse import ArgumentParser
from collections import Counter
import csv
from itertools import product
from pathlib import Path
import sys

import numpy as np
import spglib

from check_cubic_supercells import BASIS, hnf
from space_group_cells import from_cell
from supercell_probes import I, adj, div_exact, matrix, mul, proper


def parents():
    """Conventional axis choices, converted to primitive row bases."""
    centered = {"P": np.eye(3),
                "C": np.array([[1., 1., 0.], [-1., 1., 0.], [0., 0., 2.]])/2,
                "F": BASIS["fcc"].T/2, "I": BASIS["bcc"].T/2}
    families = [
        ("a", [[1, 0, 0], [.15, 1.27, 0], [-.13, .24, 1.64]], {"P": 2}),
        ("m", [[1, 0, 0], [0, 1.27, 0], [-.31, 0, 1.64]], {"P": 10, "C": 12}),
        ("o", np.diag([1., 1.27, 1.64]), {"P": 47, "C": 65, "F": 69, "I": 71}),
        ("t", np.diag([1., 1., 1.64]), {"P": 123, "I": 139}),
        ("h", [[1, 0, 0], [-.5, 3**.5/2, 0], [0, 0, 1.64]], {"P": 191}),
        ("c", np.eye(3), {"P": 221, "F": 225, "I": 229}),
    ]
    for family, conv, groups in families:
        for letter, number in groups.items():
            yield family+letter, number, (4.05*centered[letter])@conv
    yield "hR", 166, 4.05*(.83*np.eye(3)+.17)


def sites(h):
    """Coset representatives reduced modulo the column HNF h."""
    a = np.array(h)
    v = np.array(list(product(*(range(x) for x in a.diagonal()))))
    n = len(v)
    positions = (v @ np.array(adj(h)).T) % n
    assert len(np.unique(positions, axis=0)) == n and not positions[0].any()
    return positions/n


def make_cell(rows, h):
    pos = sites(h)
    return np.array(h).T@rows, pos, [29]+[13]*(len(pos)-1)


def to_vasp(rows, h):
    a, x, _ = make_cell(rows, h)
    reduced = spglib.niggli_reduce(a)
    if np.linalg.det(reduced) < 0:
        reduced = -reduced
    v = np.rint(reduced @ np.linalg.inv(a)).astype(int)
    assert np.allclose(v@a, reduced) and round(np.linalg.det(v)) == 1
    y = np.rint(len(x)*x @ np.linalg.inv(v)).astype(int) % len(x)
    pos = np.vstack((y[1:], y[:1]))/len(x)
    species = [13]*(len(x)-1)+[29]
    ds = spglib.get_symmetry_dataset((reduced, pos, species))
    assert ds.number == 2 and len(ds.rotations) == 2
    file = ["Illustrative unrelaxed Al7Cu | fcc index 8 | P-1", "1.0"]
    file.extend(" ".join(f"{a:.10f}" for a in row) for row in reduced)
    file.extend(["Al Cu", str(len(x)-1)+" 1", "Direct"])
    file.extend(" ".join(f"{a:.10f}" for a in row) for row in pos)
    print("HNF", h, "reduced basis in primitive coordinates", (v@np.array(h).T).tolist(),
          file=sys.stderr)
    return "\n".join(file)+"\n"


def check(rows, n, symprec):
    number, q = from_cell((rows, [[0, 0, 0]], [13]), symprec)
    # Work in the original primitive coordinates to compare each individual action.
    ds = spglib.get_symmetry_dataset((rows, [[0, 0, 0]], [13]), symprec=symprec)
    assert ds.number == number and sum(matrix(r) == I for r in ds.rotations) == 1
    q0 = type(q).from_matrices(ds.rotations)
    units = {r: i for i, r in enumerate(q0.elements)}
    counts, new_types = Counter(), Counter()
    example = None
    for h in hnf(n):
        data = spglib.get_symmetry_dataset(make_cell(rows, h), symprec=symprec)
        assert data is not None and np.max(abs(data.translations-np.rint(data.translations))) < 1e-7
        group = frozenset(units[proper(div_exact(mul(h, mul(matrix(r), adj(h))), n))]
                          for r in data.rotations)
        assert len(data.rotations) == 2*len(group)
        assert (data.number == 2) == (len(group) == 1)
        new_types[data.number] += 1
        counts[group] += 1
        if len(group) == 1 and example is None:
            example = h
    _, exact = q0.counts(n)
    assert all(counts[h] == exact[h] for h in q0.groups)
    total, profile = q0.profile(n)
    other_total, other = q.profile(n)
    assert total == other_total == sum(counts.values())
    assert sorted(profile.values()) == sorted(other.values())
    assert profile["C1"]*len(q0.elements) == new_types[2]
    return (number, len(q0.elements), total, sum(profile.values()), new_types[2],
            profile["C1"], len(new_types), example)


def run():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=8)
    parser.add_argument("--symprec", type=float, default=1e-5)
    parser.add_argument("--example", type=Path)
    args = parser.parse_args()
    if not 8 <= args.through <= 32:
        parser.error("use an upper limit in 8..32")
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("bravais", "parent_group", "index", "effective_order", "oriented",
                  "classes", "oriented_P_minus_1", "classes_P_minus_1", "distinct_groups"))
    tests = 0
    result = None
    for parent, expected, rows in parents():
        for n in range(2, args.through+1):
            number, g, total, orbits, simple, unique, kinds, example = check(rows, n, args.symprec)
            assert number == expected
            tests += total
            out.writerow((parent, number, n, g, total, orbits, simple, unique, kinds))
            if parent == "cF" and n == 8:
                assert simple == 24 and unique == 1
                result = to_vasp(rows, example)
            if parent == "cI" and n in (6, 8):
                assert unique == int(n == 6)
        print(parent, "through", args.through, "cumulative", tests, file=sys.stderr, flush=True)
    if args.example is not None:
        args.example.write_text(result)


if __name__ == "__main__":
    run()
