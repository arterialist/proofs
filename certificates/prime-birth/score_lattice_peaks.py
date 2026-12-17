#!/usr/bin/env python3
"""Compare the peaks computed by read_lattice_spectrum.py to known ordinates."""
from pathlib import Path
import csv

from mpmath import im, zetazero


def run():
    with Path(__file__).with_name("lattice_peaks.csv").open() as f:
        rows = list(csv.DictReader(f))
    ref = [float(im(zetazero(j))) for j in range(1, 12)]
    assert ref[-1] > 50.3 and all(b-a > .6 for a, b in zip(ref, ref[1:]))
    for d in ("2", "3", "4"):
        for start in ("4", "8"):
            for rate in ("32", "64"):
                group = [row for row in rows if row["d"] == d
                         and row["start"] == start and row["rate"] == rate]
                values = [float(row["displayed"]) for row in group]
                hits = [j+1 for v in values for j, expected in enumerate(ref)
                        if abs(v-expected) <= .30]
                assert len(set(hits)) == len(hits)
                location = min(values[:3], key=lambda v: abs(v-ref[0]))
                print(d, start, rate, "first three nearest", f"{location:.5f}",
                      "total hits", len(hits), "matched indices", hits)


if __name__ == "__main__":
    run()
