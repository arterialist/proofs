#!/usr/bin/env python3
"""Test cell inversion, data checks and optional replay of the frozen predictions.

Run without arguments for synthetic checks. For an archive replay give
the directory containing masked/test, groups and half/peak_forecasts.json.
"""

import csv
import json
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from compare_powder_scans import cell_parameters, check_reference, estimate, read_xy
from mineral_scans import COMPONENTS, tensor, truth


def reject(fn, *args):
    try:
        fn(*args)
    except (ValueError, np.linalg.LinAlgError):
        return
    raise AssertionError(f"expected failure for {fn.__name__}")


def basic(work):
    rng = np.random.default_rng(37)
    for _ in range(500):
        pair = np.column_stack((rng.uniform(3, 25, (2, 3)), rng.uniform(70, 110, (2, 3))))
        change = truth(*pair)
        predicted = cell_parameters(pair[0], change)
        np.testing.assert_allclose(predicted, pair[1], rtol=1e-11)
    a = np.array([5.0, 5.0, 7.0, 90.0, 90.0, 120.0])
    check_reference("hexagonal", a)
    reject(check_reference, "cubic", a)
    reject(cell_parameters, a, -np.eye(3))
    bad = work / "bad.txt"
    bad.write_text("0 1\n10 1\n")
    reject(read_xy, bad)
    x = np.linspace(5, 85, 8001)
    for y in (np.zeros_like(x), np.full_like(x, np.nan)):
        np.savetxt(bad, np.column_stack((x, y)))
        reject(estimate, "hexagonal", a, bad, bad)
    bad.write_text(
        "# example\n" + "".join(f"{t:.2f}, 1\n" for t in x if t <= 44) + "45, hidden\n"
    )
    cropped, _ = read_xy(bad, low_only=True)
    assert cropped[-1] == 44
    reject(read_xy, bad)
    np.savetxt(bad, np.column_stack((x[::-1], x)))
    reject(read_xy, bad)
    print("500 lattice round trips and input checks passed")


def replay(work, root, table, group):
    prepared = root / ("groups" if group else "masked/test")
    ref, new = work / "ref.xy", work / "target.xy"
    results = Counter()
    with Path(__file__).with_name(table).open() as f:
        predictions = {r["target"]: r for r in csv.DictReader(f)}
    if group:
        forecast = {
            r[3]: r[4:] for r in json.loads((root / "half/peak_forecasts.json").read_text())
        }
    for path in sorted(prepared.glob("*.npz")):
        with np.load(path, allow_pickle=False) as d:
            cell = d["reference"]
            for output, prefix, sep in ((ref, "ref_", ","), (new, "", " ")):
                samples = np.column_stack((d[prefix + "x"], d[prefix + "y"]))
                np.savetxt(output, samples, delimiter=sep, fmt="%.17g")
        expected = predictions.pop(path.stem)
        system = expected["system"] if group else "triclinic"
        for low in (False, True) if group else (False,):
            if low:
                status, rows = forecast.pop(path.stem)
            else:
                status = expected["fit_status" if group else "status"]
            mode = "low" if low else "full"
            try:
                result = estimate(system, cell, ref, new, low_only=low)
            except (ValueError, np.linalg.LinAlgError, FloatingPointError) as why:
                results[
                    mode,
                    "frozen fallback" if status != "ok" else "extra rejection",
                    str(why).replace(str(ref), "reference").replace(str(new), "target"),
                ] += 1
                continue
            assert status == "ok", (path, mode)
            if low:
                assert result["forecast"] == rows, path
            else:
                prefix = "fit_" if group else ""
                delta = tensor([float(expected[prefix + k]) for k in COMPONENTS])
                np.testing.assert_allclose(
                    result["reciprocal_metric_change"], delta, rtol=1e-10, atol=1e-12
                )
                np.testing.assert_allclose(
                    truth(cell, np.array(list(result["directional"].values()))),
                    delta,
                    rtol=1e-10,
                    atol=1e-12,
                )
                scalar = float(expected["scalar" if group else "scale"])
                np.testing.assert_allclose(
                    truth(cell, np.array(list(result["uniform"].values()))),
                    scalar * np.eye(3),
                    rtol=1e-10,
                    atol=1e-12,
                )
            results[mode, "matched"] += 1
    assert not predictions
    assert results["full", "matched"] == (457 if group else 30)
    if group:
        assert not forecast and results["low", "matched"] == 449
    print(table, results, flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("replay", nargs="?", type=Path)
    args = parser.parse_args()
    with TemporaryDirectory() as temp:
        folder = Path(temp)
        basic(folder)
        if args.replay:
            replay(folder, args.replay, "mineral_predictions.csv", False)
            replay(folder, args.replay, "mineral_group_predictions.csv", True)
