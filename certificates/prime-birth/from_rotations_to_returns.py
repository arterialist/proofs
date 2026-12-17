#!/usr/bin/env python3
"""Verify single and simultaneous rotation marks with Cartesian lattice bases."""
import csv
import sys

import numpy as np

from check_cubic_supercells import BASIS, hnf, rotations


def returns(name, n, h, rots):
    a = BASIS[name]@h
    u, v, w = a.transpose(2, 0, 1)
    inverse = np.stack((np.cross(v, w), np.cross(w, u), np.cross(u, v)), axis=1)
    det = n*(2 if name == "fcc" else 4)
    mask = {}
    singles = []
    for r, kind, _ in rots:
        fixed = np.all((inverse@r@a) % det == 0, axis=(1, 2))
        singles.append(int(fixed.sum()))
        if kind == 0:
            mask[int(np.argmax(np.diag(r)))] = fixed
    x, y, z = (mask[j].astype(np.int64) for j in range(3))
    joint = x*y
    assert np.array_equal(joint, x*z) and np.array_equal(joint, y*z)
    # At t = log(2), the common 1/(2N) plus the expression q/128
    # below is the diagonal return. The affine terms cancel from the
    # difference of sums of squares because the two means agree.
    q = 25+15*(x+y)+9*z
    return singles, int(joint.sum()), int(q.sum()), int(q@q)


def run():
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("m", "volume", "nodes", "joint_F", "joint_B", "difference",
                    "triples", "square_return_difference"))
    rots = list(rotations())
    for m in range(1, 64, 2):
        n = 2*m
        h = np.array(list(hnf(n)), dtype=np.int64)
        s1, x1, a1, b1 = returns("fcc", n, h, rots)
        s2, x2, a2, b2 = returns("bcc", n, h, rots)
        triples = sum(1 for a in range(1, m+1) for b in range(1, m//a+1)
                      if m % (a*b) == 0)
        assert len(s1) == len(s2) == 23 and s1 == s2 and a1 == a2
        assert x1-x2 == 2*triples and b1-b2 == 1980*triples
        table.writerow((m, n, len(h), x1, x2, x1-x2, triples,
                        f"{(b1-b2)/(128**2*len(h)):.13g}"))


if __name__ == "__main__":
    run()
