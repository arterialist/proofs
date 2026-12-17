#!/usr/bin/env python3
"""Score all nine fields. Check the matrix by independent integration."""

import csv
from collections import defaultdict
from pathlib import Path

import numpy as np
from binary_apertures import fields, matrix
from scipy.integrate import simpson


def check():
    groups = defaultdict(list)
    with Path(__file__).with_name("binary_aperture_tests.csv").open() as f:
        for r in csv.DictReader(f):
            groups[r["mask"], r["rule"]].append(r)
    assert len(groups) == 4

    x = np.linspace(0, 1, 2049)
    phi = fields(x)
    target = simpson(phi[:, None, :] * phi[None, :, :], x=x, axis=-1)
    print("Reference matrix", target, sep="\n")
    for group, rows in groups.items():
        assert len(rows) == 9

        def extract(col, rows=rows):
            return np.array([float(r[col]) for r in rows])

        def gram(col, rows=rows, extract=extract):
            return matrix(dict(zip([r["signal"] for r in rows], extract(col))))

        e = extract("energy")
        np.testing.assert_allclose(gram("energy"), target, atol=1e-9, rtol=0)
        for name in ("estimate", "selected_estimate"):
            values = extract(name)
            err = abs(values / e - 1)
            print(
                group,
                name,
                "median, max, matrix",
                np.median(err),
                max(err),
                np.linalg.norm(gram(name) - target) / np.linalg.norm(target),
            )
        print("Max change from grid", max(abs(extract("difference_from_coarser"))))
        if group != ("prime", "high"):
            continue
        n = extract("pixels")
        m = extract("selected")
        h = extract("hits")
        a = extract("selected_hits")
        t = 2 * extract("threshold")
        assert np.all(h >= a)
        print("Readout", m[0] / n[0], "hits", sum(a), "of", sum(h))
        expected = extract("limit_fraction")
        finite = extract("finite_fraction")
        print("Model wins", sum(abs(finite - h / n) < abs(expected - h / n)))
        print(
            "Mean absolute errors", np.mean(abs(expected - h / n)), np.mean(abs(finite - h / n))
        )
        print("Refinement", max(abs(extract("finite_grid_change"))))
        print("Blind estimate", gram("estimate"), sep="\n")
        prob = 0.0001
        for label, empty in (("all", n - h), ("selected", m - a)):
            bias = t * prob * empty / n
            fluctuation = t * np.sqrt(empty * prob * (1 - prob)) / n
            print(
                label,
                "false positive bias and standard deviation ranges",
                min(bias),
                max(bias),
                min(fluctuation),
                max(fluctuation),
            )


if __name__ == "__main__":
    check()
