#!/usr/bin/env python3
"""Predict relative reciprocal metrics with symmetry constraints imposed in the fit.

Reads only the masked scans prepared by mineral_groups.py. Estimates with
the earlier method are retained separately, including its fallback rule.
"""

import csv
import sys
from argparse import ArgumentParser
from pathlib import Path

import numpy as np
from mineral_groups import space
from mineral_metric import by_pairs, obspeaks, reference_lines, solve
from mineral_scans import COMPONENTS, components
from scipy.optimize import minimize


def constrained(lines, bp, initial, corr, error, modes, *, with_displacement=False):
    """Reduced fit in orthonormal coordinates. modes[:1] gives the scalar fit."""
    a, wa, coefficients, rel, ids, dev = lines
    b, wb, sb = bp
    j, k = np.where(abs(b[None, :] - a[:, None]) < 0.8)
    d = b[k] - a[j] + corr * dev[j]
    prob = np.exp(-0.27 * np.log(wb[k] / wa[j]) ** 2) * np.where(sb[k], 0.28, 1.0) * rel[j]
    n = int(ids.max()) + 1
    w = np.zeros(n)
    w[ids] = np.clip((wa / 0.085) ** 0.3, 0.35, 1.6)
    s = np.tan(np.deg2rad(a / 2)) * 180 / np.pi
    direct = coefficients[:, : len(modes)]
    x = np.column_stack((np.cos(np.deg2rad(a / 2)), direct * (s * 0.001)[:, None]))
    start = np.zeros(1 + len(modes))
    start[:2] = initial[0], initial[1] * np.sqrt(3.0)
    # A Gaussian penalty on the distance from the preliminary uniform fit.
    # All non-scalar directions get equal weight in Frobenius coordinates.
    prior = np.full_like(start, 2.3 + 0.2 * abs(initial[1]))
    prior[:2] = 0.048, 4.2 + 0.25 * abs(initial[1])

    def cost(v, band):
        std = np.hypot(band, 0.00015 * s)
        residual = (d - (x @ v)[j]) / std[j]
        weights = prob * np.exp(-0.5 * residual**2) / std[j]
        den = np.bincount(ids[j], weights, minlength=n) + 2.3
        score = -w @ np.log(den) + 0.5 * np.sum(((v - start) / prior) ** 2)
        delta = weights * residual / std[j] * (w / den)[ids[j]]
        gradient = -x[j].T @ delta + (v - start) / prior**2
        return score, gradient

    v = start.copy()
    for bandwidth in (0.060, 0.035, 0.022, error):
        res = minimize(cost, v, args=(bandwidth,), jac=True, method="BFGS")
        if not np.isfinite(res.fun):
            raise ValueError("fit failed")
        v = res.x
    metric = np.einsum("i,ijk->jk", v[1:] * 0.001, modes)
    if with_displacement:
        return metric, v[0]
    return metric


def predict(system, d):
    modes = space(system, d["reference"])
    ref = obspeaks(d["ref_x"], d["ref_y"])
    target = obspeaks(d["x"], d["y"])
    initial = by_pairs(ref, target)
    fits, scales = [], []
    for unres, corr, band in ((0.069, 0.0, 0.009), (0.085, 0.32, 0.014), (0.102, 0.60, 0.021)):
        lines = reference_lines(d["reference"], ref, unres, modes)
        fit = constrained(lines, target, initial, corr, band, modes)
        size = constrained(lines, target, initial, corr, band, modes[:1])
        fits.append(fit)
        scales.append(np.trace(size) / 3)
    estimate = np.mean(fits, axis=0)
    scalar = float(np.mean(scales))
    if (
        not np.isfinite(scalar)
        or not np.isfinite(estimate).all()
        or np.linalg.eigvalsh(estimate).min() <= -1
        or scalar <= -1
    ):
        raise ValueError("invalid reciprocal metric")
    if system == "cubic":
        assert np.allclose(estimate, np.eye(3) * scalar, atol=1e-11, rtol=0)
        estimate = np.eye(3) * scalar
    spread = max(np.linalg.norm(a - estimate) for a in fits)
    return scalar, estimate, spread


def attempt(fn, *args):
    try:
        return ("ok", *fn(*args))
    except (ValueError, np.linalg.LinAlgError, FloatingPointError):
        return "fallback", 0.0, np.zeros((3, 3)), 0.0


def run():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    files = sorted(args.folder.glob("*.npz"))
    if not files:
        parser.error("no masked groups")
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(
        (
            "system",
            "name",
            "ref",
            "target",
            "fit_status",
            "full_status",
            "scalar",
            *("fit_" + k for k in COMPONENTS),
            "spread",
            "direct",
            *("full_" + k for k in COMPONENTS),
        )
    )
    for i, path in enumerate(files, 1):
        with np.load(path, allow_pickle=False) as record:
            ids = [str(record[k]) for k in ("system", "name", "ref", "target")]
            d = {k: record[k] for k in ("reference", "ref_x", "ref_y", "x", "y")}
        status, scale, fit, spread = attempt(predict, ids[0], d)
        full_status, direct, full, _ = attempt(solve, d)
        data = [scale, *components(fit), spread, direct, *components(full)]
        table.writerow([*ids, status, full_status, *(f"{a:.12g}" for a in data)])
        if i % 50 == 0 or i == len(files):
            print("Predicted", i, "of", len(files), file=sys.stderr, flush=True)
            sys.stdout.flush()


if __name__ == "__main__":
    run()
