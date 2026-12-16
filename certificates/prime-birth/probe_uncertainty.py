#!/usr/bin/env python3
"""Exact finite-grid bounds for max readings and planned rescans.

For reproducibility the examples use integer picometers and np.int64 with
all intermediate quantities safely below 2**63. No reading is interpreted
as an original NIST estimate of the physical surface or actual probe.
"""

import argparse
import csv
from pathlib import Path
import sys

import numpy as np

def probe(h, costs):
    return (h[None, :]-costs).max(axis=1)


def closure(upper, dist):
    return (upper[:, None]+dist).min(axis=0)


def bands(dist, costs, low, high, floor=None, ceiling=None):
    """All pointwise extrema; finite costs. Python None means no extra prior."""
    upper = (high[:, None]+costs).min(axis=0)
    if ceiling is not None:
        upper = np.minimum(upper, ceiling)
    h = closure(upper, dist)
    if np.any(probe(h, costs) < low) or (floor is not None and np.any(h < floor)):
        raise ValueError("Inconsistent lower bound")
    a = None if floor is None else (floor[None, :]-dist).max(axis=1)
    for row, level in zip(costs, low):
        threshold = row+level
        ok = h >= threshold
        local = (threshold[None, ok]-dist[:, ok]).min(axis=1)
        a = local if a is None else np.maximum(a, local)
    assert a is not None and np.all(a <= h)
    return a, h


def effective_cost(costs, dist):
    return np.stack([(row[:, None]+dist).min(axis=0) for row in costs])


def design(dist, costs, lower, upper, noise):
    """Entry (i,j) bounds the residual ambiguity at site i due to reading j."""
    q = effective_cost(costs, dist)
    result = []
    for i, a in enumerate(lower):
        low = np.minimum(upper, a+dist[i])
        result.append(probe(low, costs)+q[:, i]-a+noise*2)
    return np.minimum(np.stack(result), (upper-lower)[:, None])


def cover(matrix, width, faults=0):
    """Minimum size for ACTIVE rows accepting intervals of locations."""
    n = len(matrix)
    need = 2*faults+1
    ranges = []
    for i in range(n):
        accepted = np.flatnonzero(matrix[i] <= width)
        if len(accepted) < need:
            return None
        left, right = accepted[0], accepted[-1]
        assert len(accepted) == right-left+1
        ranges.append((right, left))
    selected = set()
    for right, left in sorted(ranges):
        deficit = need-sum(left <= j <= right for j in selected)
        for j in range(right, left-1, -1):
            if deficit <= 0:
                break
            if j not in selected:
                selected.add(j)
                deficit -= 1
    return sorted(selected)


def worst_pair(i, width, lower, upper, dist):
    """Two old-data-compatible surfaces realizing a spread of width at i."""
    a = lower[i]
    assert 0 <= width <= upper[i]-a
    small = np.minimum(upper, a+dist[i])
    big = np.maximum(small, a+width-dist[:, i])
    return small, big


def validate(h, dist, costs, low, high):
    assert np.all(h[None, :]-h[:, None] <= dist)
    actual = probe(h, costs)
    assert np.all((low <= actual) & (actual <= high))


def best_regular(active, target):
    """Smallest k and first offset for floor((j*n+offset)/k) in 0..n-1."""
    n = active.shape[1]
    if not len(active):
        return []
    intervals = []
    for row in active:
        good = np.flatnonzero(row <= target)
        if not len(good):
            return None
        a, b = int(good[0]), int(good[-1])
        assert len(good) == b-a+1
        intervals.append((a, b))
    for k in range(1, n+1):
        # Offset modulo n must belong to [k*a, k*(b+1)) modulo n.
        allowed = (1 << n)-1
        for a, b in intervals:
            size = k*(b+1-a)
            if size < n:
                shift = (k*a) % n
                mask = ((1 << size)-1) << shift
                allowed &= mask | (mask >> n)
                if not allowed:
                    break
        if allowed:
            offset = (allowed & -allowed).bit_length()-1
            result = [(j*n+offset)//k for j in range(k)]
            assert np.all(active[:, result].min(axis=1) <= target)
            return result
    raise AssertionError("Full grid should work")


def disjoint_count(active, target):
    """Independent lower certificate for the one-cover problem."""
    intervals = []
    for row in active:
        idx = np.flatnonzero(row <= target)
        intervals.append((int(idx[-1]), int(idx[0])))
    end, count = -1, 0
    for right, left in sorted(intervals):
        if left > end:
            end, count = right, count+1
    return count


def evaluate(z, lab, slope, broad, sharp, half, error, pattern, table):
    n = len(z)
    x = np.arange(n, dtype=np.int64)
    d = np.abs(x[None, :]-x[:, None])
    dist = slope*d
    initial = broad*d*d
    future = sharp*d*d
    # These are simulated measurements of a surrogate surface.
    perturb = np.zeros_like(x) if pattern == "exact" else np.where(x % 2, -4, 4)
    data = probe(z, initial) + perturb
    low, high = data-error, data+error
    validate(z, dist, initial, low, high)
    lower, upper = bands(dist, initial, low, high)
    width = upper-lower
    assert np.all((lower <= z) & (upper >= z))
    matrix = design(dist, future, lower, upper, error)
    complete = matrix.min(axis=1)
    i = int(np.argmax(complete))
    critical = int(complete[i])
    small, big = worst_pair(i, critical, lower, upper, dist)
    for h in (small, big):
        validate(h, dist, initial, low, high)
    assert big[i]-small[i] == critical
    assert np.all(np.abs(probe(big, future)-probe(small, future)) <= 2*error)
    for target in (100, half//2, half, 2*half):
        active = matrix[width > target]
        selected = cover(active, target)
        uniform = best_regular(active, target)
        impossible = np.count_nonzero(complete > target)
        if selected is None:
            assert impossible and uniform is None
            num = regular = guaranteed = achieved = "impossible"
            locations = ""
        else:
            assert not impossible
            num, regular = len(selected), len(uniform)
            assert num <= regular and num == disjoint_count(active, target)
            guaranteed = int(matrix[:, selected].min(axis=1).max()
                             if num else width.max())
            assert guaranteed <= target
            # Verify with an actual noisy second scan in this model.
            extra = future[selected, :]
            out = probe(z, extra) - perturb[selected]
            a, h = bands(dist, np.vstack((initial, extra)),
                         np.r_[low, out-error], np.r_[high, out+error])
            assert np.all((a <= z) & (h >= z))
            achieved = int((h-a).max())
            assert achieved <= guaranteed
            locations = " ".join(map(str, selected))
        table.writerow((lab, pattern, target, slope, broad, sharp, error, width.max(),
                        i, critical, len(active), impossible, num, regular,
                        guaranteed, achieved, locations))


def main():
    from staircase_recovery import images

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("example", "perturbation", "target_pm", "slope_pm",
                    "broad_pm", "sharp_pm", "noise_pm", "old_width_pm",
                    "witness_index", "full_floor_pm", "active", "unresolved_full",
                    "minimum", "regular_minimum", "guarantee_pm",
                    "realized_width_pm", "selected_indices"))
    # Data access only. No marked terraces are used.
    for lab, slope, broad, sharp, half in (("A_0005", 235, 6, 69, 378),
                                          ("B_0013", 586, 36, 429, 756)):
        v = images(args.folder, lab, args.fetch).mean(axis=(0, 1))
        z = np.rint(1000*(v-v[0])).astype(np.int64)
        for pattern in ("exact", "alternating"):
            evaluate(z, lab, slope, broad, sharp, half, 5, pattern, table)


if __name__ == "__main__":
    main()
