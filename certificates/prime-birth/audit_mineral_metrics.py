#!/usr/bin/env python3
"""After-scoring checks for the 31 held-out triclinic specimens.

Strip the uniform part, compare a direction-scrambling diagnostic, and check
metric errors through direct Gram matrices. No model refitting.
"""
import csv
import sys
from argparse import ArgumentParser
from collections import defaultdict
from itertools import permutations, product
from pathlib import Path

import numpy as np
from mineral_scans import COMPONENTS, basis, cell, pairs, tensor, truth


def symmetry_rotations():
    for order in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            r = np.eye(3)[list(order)]*signs
            if np.linalg.det(r) > 0:
                yield r


def centered(a):
    return a - np.trace(a)/3*np.eye(3)


def audit(archive, predicted):
    with predicted.open() as f:
        data = {row["target"]: row for row in csv.DictReader(f)}
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("name", "target", "shape_copy", "shape_fit", "beats_oracle_scale",
                    "shape_alignment", "rotations_strictly_better"))
    rotations = np.array(list(symmetry_rotations()))
    stats = defaultdict(list)
    alignment = defaultdict(list)
    for split, name, ref, sample in pairs(archive):
        if split != "test":
            continue
        i = sample["##RRUFFID"]
        row = data.pop(i)
        b0, b = cell(ref), cell(sample)
        y = truth(b0, b)
        estimate = tensor([float(row[k]) for k in COMPONENTS])
        uniform = float(row["scale"])*np.eye(3)
        c, u, t = (np.linalg.norm(v-y) for v in (0, uniform, estimate))
        # Independent similarity-invariant formula for the distance to copying.
        r, s = basis(b0), basis(b)
        q = np.linalg.solve(s.T@s, r.T@r)-np.eye(3)
        assert abs(c**2-np.trace(q@q)) < 1e-12
        a, p = centered(y), centered(estimate)
        energy = np.linalg.norm(a)
        shape_error = np.linalg.norm(a-p)
        assert abs(t*t-(shape_error**2+np.trace(y-estimate)**2/3)) < 1e-12
        shifted = rotations@p@rotations.transpose(0, 2, 1)
        cos = np.sum(shifted*a, axis=(1, 2))/max(energy*np.linalg.norm(p), 1e-22)
        actual = np.sum(p*a)/max(energy*np.linalg.norm(p), 1e-22)
        assert abs(cos.mean()) < 1e-10
        better = int(sum(cos > actual+1e-9))
        table.writerow((name, i, f"{energy:.9g}", f"{shape_error:.9g}",
                        int(t < energy), f"{actual:.9g}", better))
        stats[name].append([c, u, t, energy, shape_error, actual])
        alignment[name].append(np.r_[actual, cos])
    assert not data
    whole = np.array([a for g in stats.values() for a in g])
    groups = np.stack([np.median(g, axis=0) for g in stats.values()])
    for label, values in (("specimens", whole), ("name medians", groups)):
        c, u, t, energy, error, angle = values.T
        print(label, "direction wins", sum(error < energy), "oracle wins", sum(t < energy),
              "positive", sum(angle > 0), "medians", np.median(values, axis=0),
              "median relative", np.median(t/c), "ratio medians", np.median(t)/np.median(c),
              file=sys.stderr)
    omitted = []
    for key in stats:
        z = np.array([a for k, group in stats.items() if k != key for a in group])
        m = np.median(z, axis=0)
        omitted.append(m[0]-m[2])
    print("Omit one mineral. Median error advantage range", min(omitted), max(omitted),
          file=sys.stderr)
    rng = np.random.default_rng(314159)
    group = np.stack([np.mean(g, axis=0) for g in alignment.values()])
    draws = rng.integers(1, 25, size=(100000, len(group)))
    null = group[np.arange(len(group)), draws].mean(axis=1)
    print("Mean shape alignment by mineral", np.mean(group[:, 0]),
          "permutations matching or beating it", sum(null >= np.mean(group[:, 0])),
          "signed-permutation 95% range", np.quantile(null, [.025, .975]), file=sys.stderr)
    blocks = groups[rng.integers(0, len(groups), size=(50000, len(groups)))]
    delta = np.median(blocks[:, :, 0], axis=1)-np.median(blocks[:, :, 2], axis=1)
    print("Resampled mineral median difference", np.quantile(delta, [.025, .5, .975]),
          file=sys.stderr)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("predictions", type=Path, nargs="?",
                        default=Path(__file__).with_name("mineral_predictions.csv"))
    args = parser.parse_args()
    audit(args.archive, args.predictions)
