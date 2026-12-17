#!/usr/bin/env python3
"""Infer a relative triclinic reciprocal metric from two powder scans.

Only reference cell parameters and the two scans enter solve(). The model
includes a relative displacement term and allows ambiguous Miller indices.
Use mineral_scans.py to mask records before prediction and to score afterward.
"""

import csv
import sys
from argparse import ArgumentParser
from itertools import product
from math import pi
from pathlib import Path

import numpy as np
from mineral_scans import COMPONENTS, basis, components, tensor
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import minimize
from scipy.signal import find_peaks


def obspeaks(x, y):
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    if x.shape != y.shape or len(x) < 20 or np.any(np.diff(x) <= 0):
        raise ValueError("unusable grid")
    # Smooth in degrees, keep a few more candidates than reference lines.
    dx = float(np.median(np.diff(x)))
    z = gaussian_filter1d(np.asarray(y, float), max(0.9, 0.017 / dx))
    med = np.median(z)
    amp = np.median(abs(z - gaussian_filter1d(z, 0.16 / dx)))
    i, props = find_peaks(
        z, prominence=max(4 * amp, 0.28 * med), distance=max(2, round(0.062 / dx))
    )
    keep = np.argsort(props["prominences"])[::-1][:190]
    h = props["prominences"][keep]
    i = i[keep]
    if len(h) < 8:
        raise ValueError("few peaks")
    shift = 0.5 * (z[i - 1] - z[i + 1]) / (z[i - 1] + z[i + 1] - 2 * z[i])
    angle = x[i] + shift * dx
    order = np.argsort(angle)
    a = angle[order]
    w = h[order] / h.max()
    tan = np.tan(np.deg2rad(a / 2))
    split = (1.54439 / 1.54059 - 1) * tan * 360 / pi
    # likely second member of a doublet
    secondary = np.any(
        (abs(a[:, None] - a[None, :] - split[:, None]) < 0.025) & (w[:, None] < 0.8 * w[None, :]),
        axis=1,
    )
    return a, w, secondary


def candidates(cell, high=90):
    """All geometrically possible lines, with a unit directional quadratic form."""
    b = basis(cell)
    top = 2 * np.sin(np.deg2rad((high + 0.5) / 2)) / 1.54059
    ranges = [range(-m, m + 1) for m in np.ceil(cell[:3] * top).astype(int)]
    ijk = np.asarray([p for p in product(*ranges) if p > (0, 0, 0)])
    u = ijk @ np.linalg.inv(b)
    q = np.linalg.norm(u, axis=1)
    sel = np.where((q <= top) & (q > 0.02))[0]
    sel = sel[np.argsort(q[sel])]
    angle = 2 * np.rad2deg(np.arcsin(q[sel] * 1.54059 / 2))
    vec = u[sel] / q[sel, None]
    x, y, z = vec.T
    A = np.stack((x * x, y * y, z * z, 2 * x * y, 2 * x * z, 2 * y * z), axis=1)
    return angle, A, ijk[sel]


def reference_lines(cell, peaks, unres, modes=None):
    """Score possible assignments to the reference peaks, allowing chance overlaps."""
    a, w, secondary = peaks
    cut = (a > 5.4) & (a < 74) & ~secondary & (w > 0.006)
    a, w = a[cut], w[cut]
    ang, A, _ijk = candidates(cell)
    if modes is not None:
        # Count coincident directions only once when their responses agree
        # throughout the allowed subspace. Keep accidental length ties with
        # different responses distinct. The original triclinic path is unchanged.
        A = A @ np.array([components(t) for t in modes]).T
        combined = np.round(np.column_stack((ang, A)), 8)
        keep = np.sort(np.unique(combined, axis=0, return_index=True)[1])
        ang, A = ang[keep], A[keep]
    # candidate shifts derived from wavelength offset and unresolved doublet
    j, k = np.where(abs(a[:, None] - ang[None, :]) < 0.32)
    n = len(a)
    diff = a[j] - ang[k]
    t = np.tan(np.deg2rad(a / 2))
    split = (1.54439 / 1.54059 - 1) * t * 360 / pi
    u = split * 0.333 * np.exp(-((split / unres) ** 2))
    dist = (np.searchsorted(ang, a + 0.7) - np.searchsorted(ang, a - 0.7)) / 1.4
    W = np.clip((w / 0.12) ** 0.3, 0.25, 1.5)

    def fitfun(x, band):
        # Mix a narrow peak at the best alignment and a chance coincidence.
        res = (diff - u[j] - x[0] - x[1] * (a[j] - 30) / 30) / band
        h = np.exp(-0.5 * res**2) / (2.50663 * band)
        den = 0.42 * (dist + 0.4) + np.bincount(j, h, minlength=n)
        score = np.sum(W * np.log(den)) - 0.5 * ((x[0] / 0.098) ** 2 + (x[1] / 0.046) ** 2)
        grad = h * res / band * (W / den)[j]
        return -score, np.array(
            [-grad.sum() + x[0] / 0.098**2, -grad @ ((a[j] - 30) / 30) + x[1] / 0.046**2]
        )

    seeds = []
    for shift in np.arange(-0.14, 0.141, 0.035):
        res = minimize(fitfun, [shift, 0], args=(0.023,), jac=True, method="BFGS")
        res = minimize(fitfun, res.x, args=(0.012,), jac=True, method="BFGS")
        seeds.append(res)
    sol = min(seeds, key=lambda r: r.fun)
    x = sol.x
    res = diff - u[j] - x[0] - x[1] * (a[j] - 30) / 30
    sig = 0.010 + 0.00009 * a
    h = np.exp(-0.5 * (res / sig[j]) ** 2) / (2.50663 * sig[j])
    den = 0.34 * (dist + 0.4) + np.bincount(j, h, minlength=n)
    rel = h / den[j]
    ix = (rel > 0.07) & (abs(res) < 0.05)
    j = j[ix]
    k = k[ix]
    rel = rel[ix]
    if len(set(j)) < A.shape[1] + 1 or np.linalg.matrix_rank(A[k]) < A.shape[1]:
        raise ValueError("insufficient directions")
    return a[j], w[j], A[k], rel, j, res[ix]


def by_pairs(ap, bp):
    """Infer an angle offset and an isotropic shift from line pairs alone."""
    a, wa, sa = ap
    b, wb, sb = bp
    cut = (a < 75) & (a > 6) & (wa > 0.007) & ~sa
    a = a[cut]
    wa = wa[cut]
    j, k = np.where(abs(b[None, :] - a[:, None]) < 0.8)
    d = b[k] - a[j]
    z = wb[k] / wa[j]
    prob = np.exp(-0.25 * np.log(z) ** 2) * np.where(sb[k], 0.3, 1.0)
    w = np.clip((wa / 0.08) ** 0.3, 0.25, 2.0)
    s = np.tan(np.deg2rad(a / 2)) * 180 / np.pi
    c = np.cos(np.deg2rad(a / 2))
    X = np.stack([c, s * 0.001], axis=1)

    def fit(v, band):
        std = np.sqrt(band**2 + (s * 0.00075) ** 2)
        res = (d - (X @ v)[j]) / std[j]
        h = prob * np.exp(-0.5 * res**2) / std[j]
        den = np.bincount(j, h, minlength=len(a)) + 2.0
        loss = -w @ np.log(den) + 0.5 * ((v[0] / 0.121) ** 2 + (v[1] / 5.0) ** 2)
        g = h * res / std[j] * (w / den)[j]
        return loss, -X[j].T @ g + v / np.array([0.121, 5.0]) ** 2

    best = []
    for slope in (-9.0, -4.0, 0.0, 4.0, 9.0):
        for z in (-0.08, 0.035, 0.13):
            r = minimize(fit, [z, slope], args=(0.048,), jac=True, method="BFGS")
            r = minimize(fit, r.x, args=(0.018,), jac=True, method="BFGS")
            best.append(r)
    v = min(best, key=lambda r: r.fun).x
    return v


def fit_metric(lines, bp, initial, corr, error):
    """Fit shifts jointly. The directional coefficients use units of 0.001."""
    a, wa, A, rel, ids, dev = lines
    b, wb, sb = bp
    n = ids.max() + 1
    j, k = np.where(abs(b[None, :] - a[:, None]) < 0.8)
    d = b[k] - a[j] + corr * dev[j]
    z = wb[k] / wa[j]
    prob = np.exp(-0.27 * np.log(z) ** 2) * np.where(sb[k], 0.28, 1.0) * rel[j]
    w = np.zeros(n)
    w[ids] = np.clip((wa / 0.085) ** 0.3, 0.35, 1.6)
    s = np.tan(np.deg2rad(a / 2)) * 180 / np.pi
    c = np.cos(np.deg2rad(a / 2))
    X = np.column_stack((c, A * (s * 0.001)[:, None]))
    u = np.array([initial[0], initial[1], initial[1], initial[1], 0, 0, 0])
    scale = np.linalg.norm(u[1:4]) / 1.732
    prior = np.array([0.048] + [2.5 + 0.2 * scale] * 3 + [1.65 + 0.17 * scale] * 3)

    def fit(v, band):
        std = np.sqrt(band**2 + (0.00015 * s) ** 2)
        res = (d - (X @ v)[j]) / std[j]
        h = prob * np.exp(-0.5 * res**2) / std[j]
        den = np.bincount(ids[j], h, minlength=n) + 2.3
        loss = -w @ np.log(den) + 0.5 * np.sum(((v - u) / prior) ** 2)
        g = h * res / std[j] * (w / den)[ids[j]]
        return loss, -X[j].T @ g + (v - u) / prior**2

    v = u.copy()
    for sigma in [0.060, 0.035, 0.022, error]:
        r = minimize(fit, v, args=(sigma,), jac=True, method="BFGS")
        v = r.x
    return tensor(v[1:]) * 0.001


def solve(d):
    ap = obspeaks(d["ref_x"], d["ref_y"])
    bp = obspeaks(d["x"], d["y"])
    ini = by_pairs(ap, bp)
    estimates = []
    for unres, corr, err in [(0.069, 0.0, 0.009), (0.085, 0.32, 0.014), (0.102, 0.6, 0.021)]:
        lines = reference_lines(d["reference"], ap, unres)
        estimates.append(fit_metric(lines, bp, ini, corr, err))
    estimate = np.mean(estimates, axis=0)
    if not np.isfinite(estimate).all() or np.min(np.linalg.eigvalsh(estimate)) <= -1:
        raise ValueError("invalid reciprocal metric")
    spread = max(np.linalg.norm(fit - estimate) for fit in estimates)
    return ini[1] * 0.001, estimate, spread


def run():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="masked dev or test directory")
    args = parser.parse_args()
    paths = sorted(args.directory.glob("*.npz"))
    if not paths:
        parser.error("no masked scans found")
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("name", "ref", "target", "status", "scale", *COMPONENTS, "spread"))
    for path in paths:
        with np.load(path, allow_pickle=False) as row:
            data = {key: row[key] for key in ("ref_x", "ref_y", "x", "y", "reference")}
            ids = tuple(str(row[k]) for k in ("name", "ref", "target"))
        try:
            scale, estimate, spread = solve(data)
            status = "ok"
        except (ValueError, np.linalg.LinAlgError, FloatingPointError) as error:
            print(ids[2], error, file=sys.stderr)
            scale, estimate, spread = 0.0, np.zeros((3, 3)), 0.0
            status = "fallback"
        table.writerow(
            (*ids, status, *(f"{u:.10g}" for u in [scale, *components(estimate), spread]))
        )


if __name__ == "__main__":
    run()
