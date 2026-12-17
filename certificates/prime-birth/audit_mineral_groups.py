#!/usr/bin/env python3
"""Summarize the symmetry test. No new predictions or refits are performed."""

import csv
from argparse import ArgumentParser
from collections import defaultdict
from pathlib import Path

import numpy as np
from mineral_groups import SYSTEMS

FIELDS = (
    "copy",
    "scalar",
    "restricted",
    "direct",
    "full",
    "projected",
    "shape_copy",
    "shape_restricted",
)


def summary(rows, label):
    values = np.array([[float(r[k]) for k in FIELDS] for r in rows])
    groups = defaultdict(list)
    for row, values_one in zip(rows, values):
        groups[row["system"], row["name"]].append(values_one)
    grouped = np.array([np.median(group, axis=0) for group in groups.values()])
    print(
        label,
        "fallback reduced, full",
        *(sum(r[k] != "ok" for r in rows) for k in ("fit_status", "full_status")),
    )
    for name, m in (("pairs", values), ("groups", grouped)):
        print(name, len(m), "medians x 1e3", np.round(1e3 * np.median(m, axis=0), 6))
        c, s, t, d, f, p, base, shape = m.T
        print(
            "restricted wins and ties vs copy, scalar, direct, full, projected",
            [(int(sum(t < a - 1e-12)), int(sum(abs(t - a) <= 1e-12))) for a in (c, s, d, f, p)],
        )
        print(
            "shape wins",
            sum(shape < base - 1e-12),
            "median ratio vs copy, scalar",
            *(np.median(t[a > 0] / a[a > 0]) if np.any(a > 0) else None for a in (c, s)),
        )
    print(
        "max outside, max absolute projection defect",
        *(max(abs(float(r[k])) for r in rows) for k in ("outside_symmetry", "projection_defect")),
    )
    print("projection losses", sum(values[:, 5] > values[:, 4] + 1e-10))
    if label != "combined":
        return
    rng = np.random.default_rng(271828)
    deltas = []
    for _ in range(40):
        block = grouped[rng.integers(0, len(grouped), size=(1000, len(grouped))), :3]
        med = np.median(block, axis=1)
        deltas.extend(med[:, :2] - med[:, 2:3])
    print(
        "resampled group advantage over copy, scalar",
        np.quantile(deltas, [0.025, 0.5, 0.975], axis=0),
    )
    print(
        "shape exceptions",
        [(r["system"], r["target"]) for r in rows if float(r["outside_symmetry"]) > 1e-7][:20],
    )


def run():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "table",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("mineral_group_scores.csv"),
    )
    args = parser.parse_args()
    with args.table.open() as f:
        all_rows = list(csv.DictReader(f))
    rows = [r for r in all_rows if r["fit_status"] != "unscored"]
    print("All", len(all_rows), "scored", len(rows), FIELDS)
    summary([r for r in rows if r["system"] != "cubic"], "combined")
    for system in SYSTEMS:
        summary([r for r in rows if r["system"] == system], system)


if __name__ == "__main__":
    run()
