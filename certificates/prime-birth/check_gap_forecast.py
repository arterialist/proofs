#!/usr/bin/env python3
"""Measure the fifteen settings of gap_forecast.csv and score all five models."""
from pathlib import Path
import csv
import subprocess
import sys
import tempfile

import numpy as np

from same_pitch import evaluate


def measure():
    here = Path(__file__).resolve().parent
    with (here/"gap_forecast.csv").open() as f:
        forecasts = list(csv.DictReader(f))
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("k", "power", "lower", "upper", "products", "pairs", "independent",
                    "measured", "difference", "limit", "adjusted", "even_gaps",
                    "all_congruences", "omitted_bound", "cutoff_change", "diagonal_error"))
    errors = []
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/"products"
        subprocess.run(["c++", "-O3", "-std=c++17", str(here/"product_kernel.cpp"),
                        "-o", str(exe)], check=True)
        for row in forecasts:
            k, j = int(row["k"]), int(row["power"])
            a, b = float(row["lower"]), float(row["upper"])
            result = []

            class Capture:
                @staticmethod
                def writerow(data):
                    result.append(data)

            evaluate(Capture, exe, k, a, b, j, shifted_pairs=False)
            (kr, jr, i, m, count, count2, near, predicted, obs, delta, limit, adjust,
             tail, cutoff, diag, _) = result[0]
            assert len(result) == 1 and (kr, jr, i, m, count2) == (k, j, 0, 0, count)
            models = [row[x] for x in ("limit", "adjusted", "even_gaps", "all_congruences")]
            assert max(abs(float(t)-float(s)) for t, s in zip((limit, adjust), models)) < 1e-9
            table.writerow((k, j, a, b, count, near, predicted, obs, delta, *models,
                            tail, cutoff, diag))
            sys.stdout.flush()
            expected = np.array([0.] + list(map(float, models)))
            errors.append((k, expected[1], np.abs(expected-float(delta))))
    for k in (2, 3, 4):
        print("MAE for", k, np.mean([e for m, _, e in errors if m == k], axis=0),
              file=sys.stderr)
    print("normalized MAE", np.mean([e/d for _, d, e in errors], axis=0), file=sys.stderr)
    print("beats density adjustment", sum(e[4] < e[2] for _, _, e in errors), file=sys.stderr)


if __name__ == "__main__":
    measure()
