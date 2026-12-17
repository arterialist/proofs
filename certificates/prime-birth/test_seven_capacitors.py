#!/usr/bin/env python3
"""Simulate the two RC networks, score the declared rule and check SPICE decks."""
from argparse import ArgumentParser
import csv
from itertools import combinations
from pathlib import Path
import re
import subprocess
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
EDGES = {"F": ((0, 1), (2, 3), (0, 2), (1, 3)),
         "B": ((0, 1), (2, 3), (0, 1), (4, 5))}
TIME = np.log(2.)
PAIRS = np.array(list(combinations(range(7), 2)))
EXPECTED = {"F": np.array([1/14+25/128]*4+[4/7]*3),
            "B": np.array([1/14+34/128]*2+[1/14+40/128]*4+[4/7])}


def laplacian(name, resistors):
    # Seven spokes to the same floating center. Eliminate the center by
    # current balance. One column pair per added edge. All units normalized.
    g = 1/resistors
    u = g[..., :7]
    matrix = (np.eye(7)*u[..., None, :]
              -u[..., :, None]*u[..., None, :]/u.sum(axis=-1)[..., None, None])
    for j, (a, b) in enumerate(EDGES[name]):
        e = np.eye(7)[a]-np.eye(7)[b]
        matrix += g[..., 7+j, None, None]*np.outer(e, e)
    return matrix


def readings(name, resistors, caps, times):
    # Similarity by C^(1/2) preserves each diagonal of the evolution.
    root = np.sqrt(caps)
    matrix = laplacian(name, resistors)/(root[..., :, None]*root[..., None, :])
    eigenvalues, vectors = np.linalg.eigh(matrix)
    decay = np.exp(-eigenvalues[..., None, :]*times[..., :, None])
    return np.sum(vectors**2*decay, axis=-1), eigenvalues


def predicted_b(values):
    middle = (values >= .302) & (values <= .475)
    return np.any(middle[..., PAIRS], axis=-1)


def ideal():
    for name in EDGES:
        raw, rates = readings(name, np.ones(11), np.ones(7), np.full(7, TIME))
        assert np.max(abs(rates-[0, 1, 1, 1, 3, 3, 5])) < 2e-14
        assert np.max(abs(raw-EXPECTED[name])) < 1e-14
        assert (predicted_b(raw) == (name == "B")).all()
    for a, b in ((.03, .7), (.5, 1.7), (1., 1.), (13., 2.), (37., 19.)):
        resistors = np.array([1.]*7+[1/a]*2+[1/b]*2)
        spectra = [np.linalg.eigvalsh(laplacian(name, resistors)) for name in EDGES]
        assert np.max(abs(spectra[0]-spectra[1])) < 1e-12


def stress(out):
    rng = np.random.default_rng(17122026)
    n = 4096
    out.writerow(("scale", "network", "draws", "incorrect_pairs", "pairs",
                  "draws_with_error", "max_voltage_error", "smallest_margin"))
    for scale in (1, 2, 5, 10):
        def deviation(k):
            return rng.uniform(-scale*.01, scale*.01, (n, k))

        for name in EDGES:
            v, _ = readings(name, 1+deviation(11), 1+deviation(7), TIME*(1+deviation(7)))
            v += deviation(7)
            mistakes = predicted_b(v) != (name == "B")
            # Distance into the correct region for each individual reading.
            target = EXPECTED[name]
            margins = np.where(target < .302, .302-v,
                               np.where(target > .475, v-.475, np.minimum(.475-v, v-.302)))
            out.writerow((scale, name, n, mistakes.sum(), mistakes.size,
                          mistakes.any(axis=-1).sum(), f"{np.max(abs(v-target)):.10f}",
                          f"{np.min(margins):.10f}"))
            if scale == 1:
                assert not mistakes.any() and np.min(margins) > 0


def deck(name):
    pins = " ".join(f"p{j}" for j in range(1, 8))
    params = " ".join(f"u{j}=0" for j in range(1, 8))
    lines = [f"Network {name} - seven independent copies, one initial condition per copy",
             "* Run with ngspice -b. No connection between copies except ground.",
             ".options reltol=1e-9 abstol=1e-13 vntol=1e-10",
             f".subckt net {pins} params: {params}"]
    for j in range(1, 8):
        lines.extend([f"R{j} p{j} center 1k", f"C{j} p{j} 0 1u IC={{u{j}}}"])
    for j, (a, b) in enumerate(EDGES[name], start=8):
        lines.append(f"R{j} p{a+1} p{b+1} 1k")
    lines.append(".ends net")
    for i in range(1, 8):
        nodes = " ".join(f"d{i}v{j}" for j in range(1, 8))
        lines.append(f"X{i} {nodes} net u{i}=1")
    lines.append(".tran 0.25u 710u 0 0.25u uic")
    for i in range(1, 8):
        lines.append(f".meas tran local_{i} FIND v(d{i}v{i}) AT=693.1471805599453u")
    lines.append(".end")
    return "\n".join(lines)+"\n"


def spice(binary, out):
    out.writerow(("network", "node", "nominal", "ngspice", "difference"))
    for name in EDGES:
        path = HERE/("seven_"+name+".cir")
        assert path.read_text() == deck(name)
        run = subprocess.run([binary, "-n", "-b", str(path)], capture_output=True, text=True)
        results = dict(re.findall(r"(?m)^local_(\d)\s*=\s*([-+\deE.]+)", run.stdout))
        if run.returncode or len(results) != 7:
            raise RuntimeError(run.stdout[-1800:]+"\n"+run.stderr[-1000:])
        values = np.array([float(results[str(j)]) for j in range(1, 8)])
        for j, (v, target) in enumerate(zip(values, EXPECTED[name]), 1):
            out.writerow((name, j, f"{target:.12f}", f"{v:.12f}", f"{v-target:.4g}"))
        assert max(abs(values-EXPECTED[name])) < 1e-4
        assert (predicted_b(values) == (name == "B")).all()


def run():
    parser = ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--deck", choices=tuple(EDGES))
    group.add_argument("--spice", help="path to ngspice")
    args = parser.parse_args()
    out = csv.writer(sys.stdout, lineterminator="\n")
    if args.deck:
        print(deck(args.deck), end="")
    else:
        ideal()
        if args.spice:
            spice(args.spice, out)
        else:
            stress(out)


if __name__ == "__main__":
    run()
