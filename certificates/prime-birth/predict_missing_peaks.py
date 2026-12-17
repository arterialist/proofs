#!/usr/bin/env python3
"""Predict unseen diffraction lines and score them separately.

Run cut, predict, score on the masked input directory from mineral_groups.py.
Only cut sees the full scan. The fitting stage receives no high-angle data
from the new specimen. The two specimens have separate RRUFF numbers.
"""

import csv
import hashlib
import json
import sys
from argparse import ArgumentParser
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from fit_mineral_groups import constrained
from mineral_groups import SYSTEMS, space
from mineral_metric import by_pairs, obspeaks, reference_lines

METHODS = ("copy", "scalar", "restricted")


def cut(folder, work):
    for name in ("low", "high"):
        (work / name).mkdir(exist_ok=True, parents=True)
    for path in sorted(folder.glob("*.npz")):
        with np.load(path, allow_pickle=False) as data:
            ref = {
                k: data[k]
                for k in ("name", "system", "ref", "target", "ref_x", "ref_y", "reference")
            }
            x, y = data["x"], data["y"]
            low = x <= 44
            high = (x >= 45) & (x <= 77)
            np.savez(work / "low" / path.name, **ref, x=x[low], y=y[low])
            np.savez(work / "high" / path.name, x=x[high], y=y[high])


def select(lines, mask):
    return tuple(x[mask] for x in lines)


def predict_one(data):
    if not np.all(data["x"] <= 44):
        raise ValueError("target must contain only low angles")
    system = str(data["system"])
    reference = data["reference"]
    modes = space(system, reference)
    status = "ok"
    try:
        ref = obspeaks(data["ref_x"], data["ref_y"])
        lines = reference_lines(reference, ref, 0.085, modes)
    except (ValueError, np.linalg.LinAlgError):
        return "reference", []
    high = select(lines, (lines[0] >= 48) & (lines[0] <= 73))
    a, h, coeff, rel, ids, _ = high
    if not len(a):
        return "reference", []
    positions = [a]
    try:
        ap = select(ref, ref[0] < 43.5)
        target = obspeaks(data["x"], data["y"])
        train = select(lines, lines[0] < 43.5)
        if len(set(train[4])) < len(modes) + 1 or np.linalg.matrix_rank(train[2]) < len(modes):
            raise ValueError("insufficient directional variation")
        initial = by_pairs(ap, target)
        for subspace in (modes[:1], modes):
            estimate, offset = constrained(
                train, target, initial, 0.32, 0.014, subspace, with_displacement=True
            )
            coords = np.einsum("ijk,jk->i", modes, estimate)
            theta = np.deg2rad(a / 2)
            pos = a + np.cos(theta) * offset + np.rad2deg(np.tan(theta)) * (coeff @ coords)
            if not np.isfinite(pos).all():
                raise ValueError("failed fit")
            positions.append(pos)
    except (ValueError, np.linalg.LinAlgError, FloatingPointError):
        status = "fallback"
        positions = [a, a, a]
    if system == "cubic":
        assert np.allclose(positions[1], positions[2], rtol=0, atol=1e-9)
    weights = np.sqrt(h) * rel / np.bincount(ids, rel)[ids]
    weights /= weights.sum()
    rows = np.column_stack((ids, weights, *positions))
    return status, np.round(rows, 8).tolist()


def predict(work, path):
    result = []
    for i, p in enumerate(sorted((work / "low").glob("*.npz")), 1):
        with np.load(p, allow_pickle=False) as data:
            ids = [str(data[k]) for k in ("system", "name", "ref", "target")]
            status, rows = predict_one(data)
        result.append([*ids, status, rows])
        if i % 100 == 0:
            print("Forecast", i, file=sys.stderr, flush=True)
    assert len(result) == 475
    path.write_text(json.dumps(result, separators=(",", ":"), allow_nan=False) + "\n")
    print(hashlib.sha256(path.read_bytes()).hexdigest(), path.name)
    print(Counter(r[-2] for r in result), file=sys.stderr)


def score(work, path):
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(
        (
            "system",
            "name",
            "ref",
            "target",
            "status",
            "reference_peaks",
            "target_peaks",
            *METHODS,
            *("hit_" + key for key in METHODS),
        )
    )
    cases = []
    for system, name, ref, target, status, rows in json.loads(path.read_text()):
        with np.load(work / "high" / (target + ".npz"), allow_pickle=False) as high:
            try:
                b, _, _ = obspeaks(high["x"], high["y"])
            except ValueError:
                b = np.array([])
        if not len(b):
            status = "no_target_peaks"
        count = len({r[0] for r in rows})
        if not rows or not len(b):
            scores = np.zeros(6)
        else:
            _, weights, *pos = np.array(rows).T
            weights = weights / weights.sum()
            residual = np.abs(np.array(pos)[:, :, None] - b).min(axis=2)
            scores = np.r_[
                np.exp(-0.5 * (residual / 0.04) ** 2) @ weights, (residual <= 0.05) @ weights
            ]
        table.writerow(
            (system, name, ref, target, status, count, len(b), *(f"{a:.11g}" for a in scores))
        )
        cases.append((system, name, status, scores))
    assert len(cases) == 475
    for series in ("combined", *SYSTEMS):
        groups = defaultdict(list)
        statuses = Counter()
        for system, name, status, values in cases:
            if (series == "combined" and system != "cubic") or series == system:
                groups[(system, name)].append(values)
                statuses[status] += 1
        print(series, statuses, file=sys.stderr)
        all_cases = np.array([v for group in groups.values() for v in group])
        by_group = np.array([np.median(np.array(g), axis=0) for g in groups.values()])
        for level, e in (("cases", all_cases), ("groups", by_group)):
            contrast = e[:, [2, 2, 5, 5]] - e[:, [0, 1, 3, 4]]
            print(
                level,
                len(e),
                "median",
                np.round(np.median(e, axis=0), 6),
                "paired gains",
                np.round(np.median(contrast, axis=0), 6),
                "wins",
                (contrast > 1e-10).sum(axis=0),
                "ties",
                (abs(contrast) <= 1e-10).sum(axis=0),
                file=sys.stderr,
            )


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("cut", "predict", "score"))
    parser.add_argument("work", type=Path)
    parser.add_argument("--from-masked", type=Path)
    args = parser.parse_args()
    forecast = args.work / "peak_forecasts.json"
    if args.mode == "cut":
        if not args.from_masked:
            parser.error("use --from-masked for cut")
        cut(args.from_masked, args.work)
    elif args.mode == "predict":
        predict(args.work, forecast)
    else:
        score(args.work, forecast)
