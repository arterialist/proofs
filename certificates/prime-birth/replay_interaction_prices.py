"""Small replay of the frozen test. Requires SciPy. Optional NumPy sieve."""
import argparse
import csv
from math import log, sqrt
from pathlib import Path
from statistics import fmean
from prime_error_from_prices import grid, reconstruct, report


def check_targets(data):
    """Check psi(x) by summing in disjoint cells, independently of the C++."""
    import numpy as np
    x = np.array([row[0] for row in data], dtype=np.int64)
    limit = int(x[-1])
    flags = np.ones(limit+1, dtype=np.bool_)
    flags[:2] = False
    for i in range(2, int(sqrt(limit))+1):
        if flags[i]:
            flags[i*i::i] = False
    ix = np.flatnonzero(flags)
    del flags
    cell = np.searchsorted(x, ix)
    sums = np.bincount(cell, np.log(ix), minlength=len(x))
    for p in ix:
        r = int(p)**2
        if r > limit:
            break
        while r <= limit:
            sums[np.searchsorted(x, r)] += log(p)
            r *= int(p)
    truth = (np.cumsum(sums)-x)/np.sqrt(x)
    error = max(abs(truth-np.array([row[2] for row in data])))
    print("Maximum target discrepancy", error)
    assert error < 2e-8


def replay():
    with Path(__file__).with_name("interaction-holdout.csv").open() as stream:
        rows = csv.reader(stream)
        assert next(rows) == ["x", "half_2", "same_2", "double_2", "same_4",
                              "lower_2", "upper_2", "same_1", "psi"]
        data = []
        for x, band in grid("holdout"):
            row = next(rows)
            assert int(row[0]) == x and len(row) == 9
            estimates = reconstruct(x, list(map(int, row[1:8])))
            truth = (float(row[-1])-x)/sqrt(x)
            data.append((x, band, truth, *estimates))
        assert len(data) == 2048 and next(rows, None) is None
    return data


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required for replay")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-targets", action="store_true")
    args = parser.parse_args()
    values = replay()
    report(values)
    misses = sum(row[2]*row[5] < 0 for row in values)
    win = fmean(abs(row[2]-row[5]) < abs(row[2]) for row in values)
    improvement = 1-sqrt(fmean((row[2]-row[5])**2 for row in values)/
                         fmean(row[2]**2 for row in values))
    print("Wrong signs, closer than zero, RMSE reduction", misses, win, improvement)
    assert misses == 261 and round(win, 4) == 0.7749
    assert abs(improvement-0.59529694) < 0.000001
    if args.check_targets:
        check_targets(values)
