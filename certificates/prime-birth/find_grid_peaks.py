#!/usr/bin/env python3
"""Apply the same peak detector to the grid counts and all-gap diagnostic."""
from pathlib import Path
import csv
import sys

import numpy as np

from find_remainder_peaks import peaks


def run():
    a = np.genfromtxt(Path(__file__).with_name("grid_profiles.csv"),
                      delimiter=",", names=True)
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("series", "step", "rank", "angular", "displayed", "amplitude"))
    for name, d in (("square", 2), ("cube", 3), ("all_gaps", 2)):
        for step in (32, 64):
            result, _ = peaks(a[name][::64//step], step, d)
            for r, (loc, value) in enumerate(result):
                table.writerow((name, step, r+1, f"{loc/d:.10f}", f"{loc:.10f}",
                                f"{value:.10f}"))


if __name__ == "__main__":
    run()
