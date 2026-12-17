#!/usr/bin/env python3
"""Mask new mineral groups and score after freezing predictions.

Use the same RRUFF Figshare archive as mineral_scans.py. Keep it and the
prepared data outside version control. Uses conventional axis labels.
"""

import csv
import hashlib
import json
import re
import sys
import zipfile
from argparse import ArgumentParser
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from mineral_scans import COMPONENTS, DIGEST, basis, cell, tensor, truth

SYSTEMS = ("monoclinic", "orthorhombic", "tetragonal", "hexagonal", "cubic")


def cases(archive):
    if hashlib.sha256(archive.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("unexpected RRUFF archive")
    with zipfile.ZipFile(archive) as z:
        data = json.load(z.open("rruff_powder_xrd.json"))
    groups = defaultdict(list)
    for r in data:
        system = r.get("##CELL PARAMETERS", "").partition("crystal system: ")[2].strip().lower()
        name = r["##NAMES"]
        if system in SYSTEMS and name != "Calcite":
            groups[(system, name)].append(r)
    for (system, name), records in sorted(groups.items()):
        ordered = sorted(records, key=lambda r: r["##RRUFFID"])
        for target in ordered[1:]:
            yield system, name, ordered[0], target


def space(system, reference):
    """Frobenius orthonormal basis. First component is always common scale."""
    e = np.eye(3)
    unit = e / np.sqrt(3)
    if system == "cubic":
        return unit[None]
    if system == "monoclinic":
        # One non-right conventional angle determines the unique axis.
        i = int(np.argmax(np.abs(reference[3:] - 90)))
        a = basis(reference).T
        z = a[i] / np.linalg.norm(a[i])
        x = a[(i + 1) % 3]
        x = x - (x @ z) * z
        x /= np.linalg.norm(x)
        y = np.cross(z, x)
    else:
        x, y, z = e
    x2, y2, z2 = [np.outer(a, a) for a in (x, y, z)]
    result = [unit, (2 * z2 - x2 - y2) / np.sqrt(6)]
    if system in ("monoclinic", "orthorhombic"):
        result.append((x2 - y2) / np.sqrt(2))
    if system == "monoclinic":
        result.append((np.outer(x, y) + np.outer(y, x)) / np.sqrt(2))
    s = np.array(result)
    assert np.allclose(np.einsum("ijk,ljk->il", s, s), np.eye(len(s)))
    return s


def project(s, t):
    return np.einsum("ijk,ilm,lm->jk", s, s, t)


def prepare(archive, folder):
    folder.mkdir(exist_ok=True, parents=True)
    counts = Counter()
    names = defaultdict(set)
    seen = set()
    for system, name, ref, t in cases(archive):
        i, j = ref["##RRUFFID"], t["##RRUFFID"]
        if j in seen or not re.fullmatch("R[0-9]+", j):
            raise ValueError("unexpected id")
        seen.add(j)
        try:
            reference = cell(ref)
            basis(reference)
        except (ValueError, np.linalg.LinAlgError):
            print("reference parse failure", i, file=sys.stderr)
            reference = np.full(6, np.nan)
        np.savez(
            folder / (j + ".npz"),
            system=system,
            name=name,
            ref=i,
            target=j,
            reference=reference,
            ref_x=ref["x"],
            ref_y=ref["y"],
            x=t["x"],
            y=t["y"],
        )
        counts[system] += 1
        names[system].add(name)
    print([(s, len(names[s]), counts[s]) for s in SYSTEMS], file=sys.stderr)
    assert [counts[s] for s in SYSTEMS] == [149, 101, 48, 94, 83]


def shape(x):
    return x - np.eye(3) * np.trace(x) / 3


def score(archive, predictions):
    with predictions.open() as f:
        rows = list(csv.DictReader(f))
    results = {r["target"]: r for r in rows}
    assert len(results) == len(rows) == 475
    table = csv.writer(sys.stdout, lineterminator="\n")
    methods = ("copy", "scalar", "restricted", "direct", "full", "projected")
    table.writerow(
        (
            "system",
            "name",
            "ref",
            "target",
            "fit_status",
            "full_status",
            *methods,
            "shape_copy",
            "shape_restricted",
            "outside_symmetry",
            "projection_defect",
        )
    )
    counts = Counter()
    for system, name, ref, t in cases(archive):
        i, j = ref["##RRUFFID"], t["##RRUFFID"]
        row = results.pop(j)
        assert [row[k] for k in ("name", "ref", "system")] == [name, i, system]
        record = [system, name, i, j, row["fit_status"], row["full_status"]]
        try:
            reference = cell(ref)
            actual = truth(reference, cell(t))
            sp = space(system, reference)
        except (ValueError, np.linalg.LinAlgError):
            print("unscored", name, i, j, file=sys.stderr)
            table.writerow([system, name, i, j, "unscored", "unscored"] + [""] * 10)
            continue
        est = tensor([float(row["fit_" + k]) for k in COMPONENTS])
        scalar = float(row["scalar"]) * np.eye(3)
        direct = float(row["direct"]) * np.eye(3)
        full = tensor([float(row["full_" + k]) for k in COMPONENTS])
        projected = project(sp, full)
        if row["fit_status"] != "ok":
            assert not np.any(est) and not np.any(scalar)
        if row["full_status"] != "ok":
            assert not np.any(full)
        if system == "cubic":
            assert np.linalg.norm(est - scalar) < 1e-10
        assert np.linalg.norm(est - project(sp, est)) < 1e-10
        metrics = [0.0, scalar, est, direct, full, projected]
        errors = [np.linalg.norm(z - actual) for z in metrics]
        shape_copy = np.linalg.norm(shape(actual))
        shape_error = np.linalg.norm(shape(est - actual))
        outside = actual - project(sp, actual)
        diff = errors[4] ** 2 - errors[5] ** 2 - np.linalg.norm(full - projected) ** 2
        assert np.isclose(diff, -2 * np.sum(outside * (full - projected)), atol=1e-10)
        errors.extend([shape_copy, shape_error, np.linalg.norm(outside), diff])
        if not np.all(np.isfinite(errors)):
            raise ValueError(j)
        table.writerow([*record, *(f"{v:.11g}" for v in errors)])
        counts[system] += 1
    assert not results
    print("Scored", dict(counts), file=sys.stderr)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    operation = parser.add_mutually_exclusive_group(required=True)
    operation.add_argument("--prepare", type=Path)
    operation.add_argument("--score", type=Path)
    args = parser.parse_args()
    if args.prepare:
        prepare(args.archive, args.prepare)
    else:
        score(args.archive, args.score)
