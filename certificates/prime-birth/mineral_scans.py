#!/usr/bin/env python3
"""Prepare paired RRUFF scans. Only score mode reads held-out target cells.

Source from JARVIS / Figshare 10.6084/m9.figshare.31817977.v1, file 62967574.
Download separately. Keep the archive and the masked scans outside the repo.
"""

import csv
import hashlib
import json
import re
import sys
import zipfile
from argparse import ArgumentParser
from collections import defaultdict
from pathlib import Path

import numpy as np

DIGEST = "139e4ea9319fc7d7e31c08b5599a2afef7e6d9ea375f1076a4947b33bff9d59a"
DEVELOPMENT = {"Albite", "Anorthite", "Axinite-(Fe)"}
COMPONENTS = ("xx", "yy", "zz", "xy", "xz", "yz")


def pairs(archive):
    if hashlib.sha256(archive.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("unexpected archive version")
    with zipfile.ZipFile(archive) as z:
        data = json.load(z.open("rruff_powder_xrd.json"))
    by_name = defaultdict(list)
    for record in data:
        field = record.get("##CELL PARAMETERS", "")
        if field.partition("crystal system: ")[2].strip().lower() == "triclinic":
            by_name[record["##NAMES"]].append(record)
    for name, group in sorted(by_name.items()):
        ordered = sorted(group, key=lambda r: r["##RRUFFID"])
        split = "dev" if name in DEVELOPMENT else "test"
        for record in ordered[1:]:
            yield split, name, ordered[0], record


def cell(record):
    params = record["##CELL PARAMETERS"]
    values = []
    for label in ("a", "b", "c", "alpha", "beta", "gamma"):
        match = re.search(r"(?:^|\s)" + label + r":\s*(\d+(?:\.\d*)?)", params)
        if not match:
            raise ValueError("could not parse " + record["##RRUFFID"])
        values.append(float(match.group(1)))
    return np.array(values)


def basis(parameters):
    """Upper triangular B. Columns are the three reference cell vectors."""
    a, b, c = parameters[:3]
    x, y, z = np.cos(np.deg2rad(parameters[3:]))
    gram = [
        [a * a, a * b * z, a * c * y],
        [a * b * z, b * b, b * c * x],
        [a * c * y, b * c * x, c * c],
    ]
    return np.linalg.cholesky(gram).T


def truth(a, b):
    change = basis(a) @ np.linalg.inv(basis(b))
    return change @ change.T - np.eye(3)


def components(t):
    return np.array([t[0, 0], t[1, 1], t[2, 2], t[0, 1], t[0, 2], t[1, 2]])


def tensor(v):
    a, b, c, d, e, f = v
    return np.array([[a, d, e], [d, b, f], [e, f, c]])


def prepare(archive, folder):
    counts = defaultdict(int)
    names = defaultdict(set)
    for split, name, ref, obs in pairs(archive):
        folder.joinpath(split).mkdir(exist_ok=True, parents=True)
        i, j = ref["##RRUFFID"], obs["##RRUFFID"]
        if not all(re.fullmatch("R[0-9]+", a) for a in (i, j)):
            raise ValueError("unexpected specimen identifier")
        values = {
            "name": name,
            "ref": i,
            "target": j,
            "reference": cell(ref),
            "ref_x": ref["x"],
            "ref_y": ref["y"],
            "x": obs["x"],
            "y": obs["y"],
        }
        if split == "dev":
            values["truth"] = truth(values["reference"], cell(obs))
        np.savez(folder / split / (j + ".npz"), **values)
        counts[split] += 1
        names[split].add(name)
    for split in sorted(counts):
        print(split, len(names[split]), "minerals", counts[split], "predictions", file=sys.stderr)


def score(archive, predictions, split):
    with predictions.open() as f:
        rows = list(csv.DictReader(f))
    by_id = {r["target"]: r for r in rows}
    assert len(by_id) == len(rows)
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(
        (
            "name",
            "ref",
            "target",
            "status",
            "copy",
            "uniform",
            "tensor",
            "ratio_copy",
            "win_copy",
            "win_uniform",
        )
    )
    scores = defaultdict(list)
    for kind, name, ref, obs in pairs(archive):
        if kind != split:
            continue
        i, j = ref["##RRUFFID"], obs["##RRUFFID"]
        row = by_id.pop(j)
        assert row["ref"] == i and row["name"] == name
        try:
            actual = truth(cell(ref), cell(obs))
        except (ValueError, np.linalg.LinAlgError) as error:
            print("Unscored", i, j, error, file=sys.stderr)
            table.writerow([name, i, j, "unscored"] + [""] * 6)
            continue
        est = tensor([float(row[key]) for key in COMPONENTS])
        iso = float(row["scale"]) * np.eye(3)
        if row["status"] != "ok":
            assert not np.any(est) and not np.any(iso)
        norms = [np.linalg.norm(x - actual) for x in (np.zeros_like(est), iso, est)]
        if not np.isfinite(norms).all():
            raise ValueError("missing prediction")
        c, u, t = norms
        scores[name].append(norms)
        table.writerow(
            [
                name,
                i,
                j,
                row["status"],
                *(f"{a:.10g}" for a in norms),
                f"{t / c:.10g}" if c else "",
                int(t < c),
                int(t < u),
            ]
        )
    assert not by_id
    for label, e in [
        ("pairs", np.array([r for group in scores.values() for r in group])),
        ("mineral medians", np.array([np.median(group, axis=0) for group in scores.values()])),
    ]:
        c, u, t = e.T
        print(
            label,
            len(e),
            "copy, uniform, tensor medians",
            np.median(e, axis=0),
            "tensor wins",
            int(sum(t < c)),
            int(sum(t < u)),
            "uniform wins over copy",
            int(sum(u < c)),
            "relative median",
            np.median(t[c > 0] / c[c > 0]),
            file=sys.stderr,
        )


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    task = parser.add_mutually_exclusive_group(required=True)
    task.add_argument("--prepare", type=Path)
    task.add_argument("--score", type=Path, help="predictions CSV")
    parser.add_argument("--split", default="test", choices=("dev", "test"))
    args = parser.parse_args()
    if args.prepare:
        prepare(args.archive, args.prepare)
    else:
        score(args.archive, args.score, args.split)
