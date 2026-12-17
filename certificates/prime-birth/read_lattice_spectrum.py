#!/usr/bin/env python3
"""Read integer lattice counts as waves. This step has no zero inputs."""
from pathlib import Path
import csv
import sys

import numpy as np

from find_remainder_peaks import peaks


def run():
    with Path(__file__).with_name("lattice_profiles.csv").open() as f:
        rows = list(csv.DictReader(f))
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("d", "start", "rate", "rank", "angular", "displayed", "amplitude"))
    for d in (2, 3, 4):
        a = [x for x in rows if int(x["dimension"]) == d]
        grid = [x for x in a if int(x["step"]) >= 0]
        sparse = [x for x in a if int(x["root"]) >= 1]
        assert all(int(x["root"])**d == int(x["index"]) for x in sparse)
        assert [int(x["step"]) for x in grid] == list(range(897))
        index = np.array([int(x["index"]) for x in grid])
        measured = np.array([int(x["integer"])/int(x["index"])**(d*d)
                             for x in grid])/index**(.5/d)
        print("d", d, "power samples", len(sparse), "up to", sparse[-1]["index"],
              "min/max", min(measured), max(measured), file=sys.stderr)
        for start in (4, 8):
            for rate in (32, 64):
                result, _ = peaks(measured[(start-4)*64::64//rate], rate, d)
                for order, (loc, value) in enumerate(result):
                    table.writerow((d, start, rate, order+1, f"{loc/d:.10f}",
                                    f"{loc:.10f}", f"{value:.10g}"))


if __name__ == "__main__":
    run()
