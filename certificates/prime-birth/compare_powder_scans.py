#!/usr/bin/env python3
"""Compare two copper X-ray powder scans from the same known phase.

Each text file contains 2-theta in degrees and intensity. Use a regular
ascending grid and separate columns with whitespace or a comma. Comment
lines start with '#'. The cell belongs to the first specimen. Use the same
basis and crystal frame for both specimens. This is an initial estimate
for review. Confirm results by diffraction refinement.
"""

import json
import math
from argparse import ArgumentParser
from pathlib import Path

import numpy as np
from fit_mineral_groups import predict
from mineral_groups import SYSTEMS, space
from mineral_metric import obspeaks, reference_lines, solve
from mineral_scans import basis
from predict_missing_peaks import predict_one

FIELDS = ["a_A", "b_A", "c_A", "alpha_deg", "beta_deg", "gamma_deg"]


def cell_parameters(reference, delta):
    """Return lengths and angles from a change in the reciprocal metric."""
    b = basis(reference)
    m = np.eye(3) + delta
    if not np.isfinite(m).all() or np.linalg.eigvalsh(m).min() <= 0:
        raise ValueError("estimated reciprocal metric must be positive definite")
    gram = b.T @ np.linalg.solve(m, b)
    lengths = np.sqrt(np.diag(gram))
    normalized = gram / np.outer(lengths, lengths)
    cosines = normalized[[1, 0, 0], [2, 2, 1]]
    angles = np.rad2deg(np.arccos(np.clip(cosines, -1, 1)))
    return np.r_[lengths, angles]


def check_reference(system, cell):
    if cell.shape != (6,) or not np.isfinite(cell).all():
        raise ValueError("provide three finite lengths and three angles")
    lengths, angles = cell[:3], cell[3:]
    if np.any(lengths <= 0) or np.any(angles <= 0) or np.any(angles >= 180):
        raise ValueError("lengths must be positive and angles strictly between 0 and 180 degrees")
    if math.prod(2 * math.ceil(v) + 1 for v in lengths) > 500_000:
        raise ValueError("cell too large for the in-memory reciprocal index search")
    if np.linalg.cond(basis(cell)) > 1e6:
        raise ValueError("reference axes nearly coplanar")
    if system == "monoclinic":
        if np.sum(np.abs(angles - 90) > 1e-5) != 1:
            raise ValueError("one non-right angle is needed to infer the monoclinic unique axis")
    elif system != "triclinic":
        expected = [90, 90, 120 if system == "hexagonal" else 90]
        if not np.allclose(angles, expected, atol=1e-5, rtol=0):
            raise ValueError(f"expected conventional angles {expected} for {system}")
    if system in ("tetragonal", "hexagonal", "cubic"):
        repeated = lengths if system == "cubic" else lengths[:2]
        if not np.allclose(repeated, repeated[0], rtol=1e-5, atol=0):
            raise ValueError(f"check conventional equal length axes for {system}")


def read_xy(path, *, low_only=False):
    """Read two numeric columns. Exclude high angles before processing any intensity."""
    rows = []
    with path.open(encoding="utf-8-sig") as file:
        for number, line in enumerate(file, 1):
            content = line.partition("#")[0].strip()
            if not content:
                continue
            cols = content.replace(",", " ").split()
            if len(cols) != 2:
                raise ValueError(f"{path}, line {number} needs exactly two columns")
            angle = float(cols[0])
            if not np.isfinite(angle) or not 0 < angle < 180:
                raise ValueError(f"{path}, line {number} requires 0 < 2theta < 180")
            if low_only and angle > 44:
                continue
            rows.append((angle, float(cols[1])))
    if len(rows) < 20:
        raise ValueError(f"{path} has too few readings")
    x, y = np.asarray(rows).T
    dx = np.diff(x)
    if not np.isfinite(y).all() or np.any(dx <= 0):
        raise ValueError(f"{path} needs finite intensities and increasing angles")
    step = np.median(dx)
    if step < 1e-5 or np.max(abs(dx / step - 1)) > 0.02:
        raise ValueError(f"{path} needs a regular scan grid in degrees")
    return x, y


def support(data, system, low_only):
    ref = obspeaks(data["ref_x"], data["ref_y"])
    target = obspeaks(data["x"], data["y"])
    modes = None if system == "triclinic" else space(system, data["reference"])
    a, _, rows, _, ids, _ = reference_lines(data["reference"], ref, 0.085, modes)
    use = (a < (43.5 if low_only else 74)) & (
        np.min(abs(target[0][None, :] - a[:, None]), axis=1) < 0.8
    )
    theta = np.deg2rad(a[use] / 2)
    response = np.column_stack((np.cos(theta), np.tan(theta)[:, None] * rows[use]))
    count = len(set(ids[use]))
    if count < response.shape[1] or np.linalg.matrix_rank(response) < response.shape[1]:
        raise ValueError(
            "too few independent directions near target peaks to fit with displacement"
        )
    return {
        "detected_reference_peaks": len(ref[0]),
        "detected_target_peaks": len(target[0]),
        "reference_peaks_with_candidates": count,
        "parameters_including_displacement": response.shape[1],
    }


def estimate(system, reference, ref_scan, target_scan, *, low_only=False):
    check_reference(system, reference)
    if low_only and system == "triclinic":
        raise ValueError("the low-angle forecast was tested only for the five higher symmetries")
    rx, ry = read_xy(ref_scan)
    x, y = read_xy(target_scan, low_only=low_only)
    data = {"system": system, "reference": reference, "ref_x": rx, "ref_y": ry, "x": x, "y": y}
    summary = {
        "system": system,
        "reference": dict(zip(FIELDS, reference.tolist())),
        "target_2theta_deg": [float(x[0]), float(x[-1])],
        "support": support(data, system, low_only),
        "caution": [
            "Assumes a common phase, axis convention, copper radiation and small changes.",
            "Ambiguous line assignments can produce convincing wrong answers. Verify by refinement.",
        ],
    }
    if np.array_equal(rx, x) and np.array_equal(ry, y):
        summary["caution"].append("Both input scans are identical.")
    if low_only:
        status, rows = predict_one(data)
        if status != "ok":
            raise ValueError(
                "no reliable low-angle fit or no reference lines from 48 to 73 degrees"
            )
        summary["forecast_columns"] = [
            "reference_peak_id",
            "weight",
            "observed_reference_deg",
            "uniform_deg",
            "directional_deg",
        ]
        summary["forecast"] = [[int(i), *rest] for i, *rest in rows]
        summary["caution"].append(
            "Rows for the same peak are alternative assignments, not extra peaks."
        )
        return summary
    if system == "triclinic":
        scalar, change, spread = solve(data)
    else:
        scalar, change, spread = predict(system, data)
    for key, delta in (("uniform", scalar * np.eye(3)), ("directional", change)):
        summary[key] = dict(zip(FIELDS, cell_parameters(reference, delta).tolist()))
    summary["reciprocal_metric_change"] = change.tolist()
    summary["sensitivity_to_fit_settings"] = float(spread)
    summary["caution"].append(
        "Sensitivity is the largest distance of three fits from their average. It is not a calibrated error bar."
    )
    if np.linalg.norm(change) <= spread:
        summary["caution"].append("The fit spread is at least as large as the estimated change.")
    return summary


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("--system", required=True, choices=("triclinic", *SYSTEMS))
    parser.add_argument("--cell", required=True, type=float, nargs=6, metavar=tuple(FIELDS))
    parser.add_argument(
        "--low-only",
        action="store_true",
        help="use only target angles through 44 degrees and forecast peaks from 48 to 73 degrees",
    )
    args = parser.parse_args()
    try:
        result = estimate(
            args.system,
            np.asarray(args.cell),
            args.reference,
            args.target,
            low_only=args.low_only,
        )
        print(json.dumps(result, indent=2, allow_nan=False))
    except (ValueError, OSError, np.linalg.LinAlgError, FloatingPointError) as why:
        parser.error(str(why))


if __name__ == "__main__":
    main()
