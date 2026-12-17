#!/usr/bin/env python3
"""Controlled broad-peak experiment with a common reciprocal metric.

Uses the fixed eight-site geometry in six_powder_lines.py. Fits Poisson
profiles by Fisher scoring, with a separate positive area per reflection.
This is a simulation with known reference, background and nominal width.
"""
import csv
import sys
import numpy as np

from six_powder_lines import reference, design, metrics, tensor

V = reference()
K = (V*V).sum(axis=1)
ROWS = design(V)*.001  # Parameters measured in thousandths
ALL = ((0,), (1,), (2,), (3,), (4, 5), (6,), (7,), (8, 9), (10,), (11,))
SIX = ALL[:5]
ISOLATED = tuple(g for g in ALL if len(g) == 1)


def bins(g):
    # Disjoint observation windows, 171 channels per observed line.
    n = len(g)*171
    return np.mean(K[list(g)])+(np.arange(n)-n//2)*.02


def peaks(g, center, area, sigma):
    """Gaussian probabilities conditional on the recorded window."""
    t = bins(g)
    density = np.exp(-.5*((t-center[..., None])/sigma)**2)
    density /= density.sum(axis=-1, keepdims=True)
    return area[..., None]*density


def simulate(groups, rng, target, area, width, exposure):
    centers = K+np.einsum("ji,tik,jk->tj", V, target, V)
    result = {}
    for g in groups:
        z = peaks(g, centers[:, g], area[:, g], width[:, g, None])
        result[g] = rng.poisson(exposure*(3.+z.sum(axis=1)))
    return result


def local_data(g, center, area, y, background):
    """Score and expected negative Hessian in (line centers, log areas)."""
    z = peaks(g, center, area, .5)
    average_t = (z@bins(g))/area
    d = z*(bins(g)-average_t[..., None])/.25
    jac = np.concatenate((d, z), axis=1)
    mean = background+z.sum(axis=1)
    score = (jac @ (y/mean-1)[..., None])[..., 0]
    info = (jac/mean[:, None]) @ jac.transpose(0, 2, 1)
    return score, info


def fit(groups, observed, exposure, steps=12):
    """Joint fit. Neither line intensities nor shifts are supplied."""
    n = len(observed[groups[0]])
    size = 6+sum(map(len, groups))
    beta = np.zeros((n, size))
    maps = {}
    start = 6
    for g in groups:
        j = np.zeros((2*len(g), size))
        j[:len(g), :6] = ROWS[list(g)]
        j[len(g):, start:start+len(g)] = np.eye(len(g))
        maps[g] = j
        start += len(g)
    for _ in range(steps):
        score = np.zeros_like(beta)
        info = np.zeros((n, size, size))
        for g in groups:
            j = maps[g]
            loc = beta @ j.T
            center = K[list(g)]+loc[:, :len(g)]
            area = (500*exposure)*np.exp(loc[:, len(g):])
            s, h = local_data(g, center, area, observed[g], exposure*3)
            score += s @ j
            info += j.T @ h @ j
        update = np.linalg.solve(info, score[..., None])[..., 0]
        beta += update/np.maximum(1, np.abs(update[:, 6:]).max(axis=1)/.45)[:, None]
    return tensor(beta[:, :6]*.001), np.max(np.abs(update), axis=1)


def centroids(observed, exposure):
    c = []
    for g in SIX:
        b = bins(g)
        for i in g:
            use = np.abs(b-K[i]) <= .45
            z = observed[g][:, use]-3*exposure
            mass = z.sum(axis=1)
            c.append((z @ (b[use]-K[i]))/np.where(mass > 0, mass, np.nan))
    return tensor(np.stack(c, axis=1) @ np.linalg.inv(ROWS[:6]).T*.001)


def run():
    bins_used = np.concatenate([bins(g) for g in ALL])
    assert np.all(np.diff(bins_used) > .019)
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("seed", "exposure", "mismatch", "method", "trials", "finite", "below_0.001",
                    "median", "p95", "max", "win_vs_six", "win_vs_eight", "win_vs_matched_cost",
                    "final_updates_over_0.00001"))
    for seed, exposure, mismatch in [(170629, 1, False), (170630, 4, False), (170631, 4, True)]:
        rng = np.random.default_rng(seed)
        n = 512
        target = metrics(rng, n)
        area = rng.uniform(400, 600, size=(n, 12))
        width = rng.uniform(.4, .6, size=(n, 12)) if mismatch else np.full((n, 12), .5)
        obs = simulate(ALL, rng, target, area, width, exposure)
        more = simulate(SIX, rng, target, area, width, 2*exposure)
        estimates = {"centroid": (centroids(obs, exposure), None),
                     "six": fit(SIX, obs, exposure),
                     "six_double": fit(SIX, more, 2*exposure),
                     "eight": fit(ISOLATED, obs, exposure),
                     "twelve": fit(ALL, obs, exposure)}
        errors = {key: np.linalg.norm(a-target, axis=(1, 2)) for key, (a, _) in estimates.items()}
        for name, error in errors.items():
            finite = np.isfinite(error)
            q = np.quantile(error[finite], [.5, .95, 1])
            step = estimates[name][1]
            wins = [int((error < errors[base]).sum()) if name != base else ""
                    for base in ("six", "eight", "six_double")]
            table.writerow((seed, exposure, int(mismatch), name, n, int(finite.sum()),
                            int((error < .001).sum()), *(f"{v:.9g}" for v in q), *wins,
                            int((step > 1e-5).sum()) if step is not None else ""))
        sys.stdout.flush()


if __name__ == "__main__":
    run()
