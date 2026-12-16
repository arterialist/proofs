"""Wave resolution comparison. Python 3.10+, NumPy, SciPy, C++17.

Example from the root (output directory must exist):
python3 certificates/prime-birth/wave_resolution.py /tmp/measurement

This invokes only the adjacent source and a local C++ compiler. The large
Gaussian samples stream through memory. No downloads or persistent samples.
"""
import argparse
from collections import defaultdict
from contextlib import ExitStack
import csv
import math
import os
from pathlib import Path
import subprocess

import numpy as np
from scipy import fft, special


FINE = 16
COARSE = 12
REPEATS = 32
SEED = 2026121702
HEADER = ["model", "log2_scale", "block", "minus_log2_cutoff", "window",
          "gap_sum", "contacts", "gaps", "boxes"]


def constants():
    # Truncation error in the log product is bounded by 5/(10**7-1),
    # by summing an n^-2 majorant over all remaining integers.
    mask = np.ones(10**7, dtype=bool)
    mask[:2] = False
    for p in range(2, math.isqrt(len(mask))+1):
        if mask[p]:
            mask[p*p::p] = False
    x = np.flatnonzero(mask).astype(float)
    for k, target in [(2, 0.23844336586870632), (3, 0.2179378006571266)]:
        a = 1/k
        gamma = (2*np.pi)**a/np.pi**2*np.cos(np.pi*a/2)*special.gamma(1-a)
        product = np.exp(np.log1p(-2/x**k + 2/x**(k+1) - x**-2).sum())
        estimate = special.zeta(2-a)*gamma*product
        assert abs(estimate - target) < 1.e-12
        print("k, density, variance constant", k, 1/special.zeta(k), estimate,
              flush=True)


def spectrum(n, exponent):
    # Embed n stationary increments into a circulant of size 2n.
    # exponent is 2H. Use log1p and expm1 to reduce cancellation.
    j = np.arange(1, n, dtype=np.float64)
    backward = np.empty_like(j)
    backward[0] = -1
    backward[1:] = np.expm1(exponent*np.log1p(-1/j[1:]))
    corr = .5*j**exponent * (np.expm1(exponent*np.log1p(1/j)) + backward)
    assert np.max(corr) < 0
    row = np.concatenate(([1.], corr, [0.], corr[::-1]))
    eigen = fft.rfft(row, workers=4)
    assert np.max(abs(eigen.imag)) < 1.e-10 and np.min(eigen.real) > 0
    return np.sqrt(eigen.real)


def gaussian(executable, directory):
    n = 64*(1<<FINE)
    for k in (1, 2, 3):
        nu = 1/(2*k)
        rng = np.random.Generator(np.random.PCG64(SEED+k))
        weights = spectrum(n, 2*nu) if k > 1 else None
        gaussian_sample(executable, directory, weights, k, rng, f"f{k}")


def gaussian_sample(executable, directory, weights, k, rng, label):
    n = 64*(1<<FINE)
    downsample = 1<<(FINE-COARSE)
    nu = 1/(2*k)
    with ExitStack() as stack:
        sinks = []
        for logsize in [FINE, COARSE]:
            dest = stack.enter_context((directory/f"{label}_{logsize}.csv").open("wb"))
            sink = stack.enter_context(subprocess.Popen(
                [str(executable), "gaussian", str(k), str(logsize)],
                stdin=subprocess.PIPE, stdout=dest))
            sinks.append(sink)
        for block in range(REPEATS):
            if weights is None:
                x = rng.standard_normal(n)
            else:
                z = fft.rfft(rng.standard_normal(2*n), workers=4)
                z *= weights
                x = fft.irfft(z, workers=4, overwrite_x=True)[:n]
            y = x.reshape(-1, downsample).sum(axis=1) / downsample**nu
            sinks[0].stdin.write(memoryview(np.ascontiguousarray(x)))
            sinks[1].stdin.write(memoryview(np.ascontiguousarray(y)))
            if (block+1) % 8 == 0:
                print("Completed model, replicate", label, block+1, flush=True)
        for sink in sinks:
            sink.stdin.close()
            assert sink.wait() == 0


def build(directory, fresh=False):
    cxx = os.environ.get("CXX", "c++")
    executable = directory/"measure"
    subprocess.run([cxx, "-std=c++17", "-O3", "-ffp-contract=off",
                    *(["-DFRESH_RANGE"] if fresh else []),
                    str(Path(__file__).with_suffix(".cpp")), "-o", str(executable)],
                   check=True)
    return executable


def jackknife(a, b):
    top, bottom = a.sum(), b.sum()
    assert bottom > 0 and (bottom > b).all()
    ratios = (top-a)/(bottom-b)
    return top/bottom, np.std(ratios)*math.sqrt(len(ratios)-1)


def summary(directory, arithmetic_only=False):
    files = ["int.csv", "pr.csv"]
    if not arithmetic_only:
        files += [f"f{k}_{j}.csv" for k in range(1,4) for j in (FINE, COARSE)]
    summarize_files(directory, files, "wave_resolution", not arithmetic_only)


def summarize_files(directory, files, label, write_blocks=True):
    totals = defaultdict(lambda: np.zeros((17, REPEATS, 5)))
    observed = set()
    raw = []
    for name in files:
        with (directory/name).open() as f:
            for row in csv.reader(f):
                model = row[0]
                scale, i, j = map(int, row[1:4])
                key = (model, scale)
                assert (key,i,j) not in observed
                observed.add((key,i,j))
                totals[key][j,i] = list(map(float, row[4:]))
                raw.append(row)
    if write_blocks:
        with (directory/f"{label}_blocks.csv").open("w", newline="") as f:
            out = csv.writer(f, lineterminator="\n")
            out.writerow(HEADER)
            out.writerows(raw)
    with (directory/f"{label}.csv").open("w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["model","log2_scale","minus_log2_cutoff","window","gap_sum",
                      "contacts","gaps","boxes","gap_fraction","gap_fraction_jackknife",
                      "box_ratio_16","box_ratio_jackknife","gap_ratio_16","gap_ratio_jackknife"])
        for (model,scale), sample in totals.items():
            assert np.all(sample[:,:,0]>0)
            assert np.all(np.diff(sample[:,:,3:],axis=0)>=-1.e-10)
            for j, part in enumerate(sample):
                window, distance, count, gaps, boxes = part.sum(axis=0)
                assert gaps <= boxes+1.e-7 and boxes <= count+1.e-7
                assert abs(distance/window-1)<.05
                share, jshare = jackknife(part[:,3], part[:,4])
                output = [window, distance, count, gaps, boxes, share, jshare]
                if j>=4:
                    br, jbr = jackknife(part[:,4],sample[j-4,:,4])
                    nr, jnr = jackknife(part[:,3],sample[j-4,:,3])
                    output += [br,jbr,nr,jnr]
                fields = [f"{x:.9f}".rstrip("0").rstrip(".") for x in output]
                out.writerow([model,scale,j]+fields+[""]*(11-len(fields)))
                if j==9:
                    print(f"{model:12} {scale:3} boxes {br:.4f} ({jbr:.4f})  "
                          f"gap/box {share:.4f} ({jshare:.4f})  "
                          f"gaps {nr:.4f} ({jnr:.4f})  "
                          f"gaps per unit {gaps/window:.4f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--summary-only", action="store_true",
                        help="read all existing samples from directory")
    args = parser.parse_args()
    directory = args.directory.resolve()
    directory.mkdir(parents=True, exist_ok=True)
    if not args.summary_only:
        constants()
        executable = build(directory)
        for choice, filename in [("integers","int.csv"),("primes","pr.csv")]:
            with (directory/filename).open("wb") as target:
                subprocess.run([str(executable), choice], stdout=target, check=True)
        gaussian(executable, directory)
    summary(directory)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    main()
