#!/usr/bin/env python3
"""Independently enumerate HNFs and check which cubic rotations preserve each.

Requires NumPy. Optional --tables points to a directory with OEIS b300782.txt
and b159842.txt (n = 1..1000). No tables are used to construct the counts.
"""
from argparse import ArgumentParser
from collections import Counter
import csv
from itertools import permutations, product
from pathlib import Path
import sys

import numpy as np

from cubic_supercells import PARENTS, TYPES, profile, fixed_counts


# Columns are primitive basis vectors, in conventional cubic coordinates.
BASIS = {"sc": np.eye(3, dtype=np.int64),
         "fcc": np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], dtype=np.int64),
         "bcc": np.array([[1, -1, 1], [1, 1, -1], [1, 1, 1]], dtype=np.int64)}

# Numbers of half-turns about face axes, half-turns about edge axes,
# third-turns and quarter-turns that fix the cell.
NAME = {(0, 0, 0, 0): "C1", (1, 0, 0, 0): "C2_face", (0, 1, 0, 0): "C2_edge",
        (0, 0, 2, 0): "C3", (1, 0, 0, 2): "C4", (3, 0, 0, 0): "D2_face",
        (1, 2, 0, 0): "D2_mixed", (0, 3, 2, 0): "D3", (3, 2, 0, 2): "D4",
        (3, 0, 8, 0): "T", (3, 6, 8, 6): "O"}


def hnf(n):
    for a in range(1, n+1):
        if n % a:
            continue
        for b in range(1, n//a+1):
            if (n//a) % b:
                continue
            for i, j, k in product(range(a), range(a), range(b)):
                yield ((a, i, j), (0, b, k), (0, 0, n//(a*b)))


def rotations():
    for perm in permutations(range(3)):
        for signs in product((1, -1), repeat=3):
            q = np.eye(3, dtype=np.int64)[list(perm)]*signs
            if np.dot(q[0], np.cross(q[1], q[2])) != 1 or np.trace(q) == 3:
                continue
            kind = ({0: 2, 1: 3, -1: int(perm != (0, 1, 2))})[int(np.trace(q))]
            yield q, kind, bool(np.all(q.sum(axis=1) == q[0].sum()))


def literal(parent, n, h, unscaled_mask, rots):
    mat = BASIS[parent]@h
    # adj(A) R A / det(A) is integral exactly when R A generates
    # the same lattice as A. The determinant ratio is one.
    u, v, w = mat.transpose(2, 0, 1)
    adj = np.stack((np.cross(v, w), np.cross(w, u), np.cross(u, v)), axis=1)
    det = (u*adj[:, 0, :]).sum(axis=1)
    assert (det == {"sc": n, "fcc": 2*n, "bcc": 4*n}[parent]).all()
    signature = np.zeros((len(h), 4), dtype=np.int16)
    diagonal = np.ones(len(h), dtype=bool)
    for r, kind, long_axis in rots:
        fixed = np.all((adj@r@mat) % det[:, None, None] == 0, axis=(1, 2))
        signature[:, kind] += fixed
        if long_axis:
            diagonal &= fixed

    groups, inverse = np.unique(signature, return_inverse=True, axis=0)
    inverse = inverse.reshape(-1)
    for unscaled, mask in [(False, np.ones(len(h), bool)), (True, unscaled_mask)]:
        counts = Counter()
        frequencies = np.bincount(inverse[mask], minlength=len(groups))
        for row, freq in zip(groups, frequencies):
            key = NAME[tuple(row)]
            count, extra = divmod(int(freq)*(1+int(sum(row))), 24)
            assert extra == 0
            counts[key] += count
        expected = profile(parent, n, unscaled)
        assert (int(mask.sum()), {k: counts[k] for k in TYPES}) == expected, (parent, n, unscaled)
        assert (diagonal & mask).sum() == fixed_counts(parent, n, unscaled)["D3"]
        yield int(unscaled), int(mask.sum()), sum(counts.values()), *[counts[k] for k in TYPES]


def published(directory):
    for seq, parents in [("300782", ["sc"]), ("159842", ["fcc", "bcc"])]:
        rows = (directory/("b"+seq+".txt")).read_text().splitlines()
        known = dict(tuple(map(int, s.split())) for s in rows if s.strip() and not s.startswith("#"))
        assert list(known) == list(range(1, 1001))
        for n, total in known.items():
            for parent in parents:
                assert sum(profile(parent, n)[1].values()) == total
        print(seq, "matched", len(known), "entries for", parents, file=sys.stderr)


def run():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=64)
    parser.add_argument("--tables", type=Path)
    args = parser.parse_args()
    if not 1 <= args.through <= 128:
        parser.error("choose 1 through 128 for this direct check")
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("parent", "index", "unscaled", "oriented", "classes", *TYPES))
    rots = list(rotations())
    assert len(rots) == 23 and sum(t for _, _, t in rots) == 5
    total, small = 0, 0
    for n in range(1, args.through+1):
        h = np.array(list(hnf(n)), dtype=np.int64)
        unscaled = np.gcd.reduce(h.reshape(-1, 9), axis=1) == 1
        total += len(h)
        small += int(unscaled.sum())
        for p in PARENTS:
            for row in literal(p, n, h, unscaled, rots):
                out.writerow((p, n, *row))
    print("Direct checks for each parent", total, "cells of which", small,
          "had no common scale", file=sys.stderr)
    if args.tables:
        published(args.tables)


if __name__ == "__main__":
    run()
