"""Finite log-scale correction and held-back arithmetic interval.

The simulation can be run and recorded before any new prime data:
python3 certificates/prime-birth/wave_next_range.py /tmp/fresh predict
python3 certificates/prime-birth/wave_next_range.py /tmp/fresh score
"""

import argparse
from pathlib import Path
import subprocess

import numpy as np
from scipy import fft

import wave_resolution as base

SCALES = (10, 12, 14)


def corrected_spectrum(j):
    # Increments on a 2^-FINE grid after rescaling their standard deviation
    # by 2^(FINE/2), to use the same integrated profile routine as Brownian.
    n = 64*(1<<base.FINE)
    step = 2.**(-j-base.FINE)
    logscale = j*np.log(2.)
    a = np.arange(1, n, dtype=np.float64)
    pos = a*step
    assert pos[-1] < np.log(2.)
    # Negative centered second difference of x log x.
    delta = np.empty_like(a)
    delta[0] = 2*np.log(2.)
    v = a[1:]
    delta[1:] = v*np.log1p(-1/(v*v)) + np.log1p(2/(v-1))
    # Smooth part of B''(x) after adding 1/(2x). For x near zero,
    # expm1 avoids the cancellation in the denominator of the exponential.
    smooth = np.exp(.5*pos) - np.exp(-.5*pos)/np.expm1(2*pos) + .5/pos
    corr = (-.5*delta+step*smooth)/logscale
    first = (-np.log(step)+1-np.euler_gamma-np.log(2*np.pi)+1.75*step)/logscale
    assert np.max(corr)<0
    row = np.concatenate(([first],corr,[0.],corr[::-1]))
    eigen = fft.rfft(row, workers=4)
    assert np.max(abs(eigen.imag)) < 1.e-10 and np.min(eigen.real)>0
    print("Scale, increment variance, minimum eigenvalue", j, first, eigen.real.min(),
          flush=True)
    return np.sqrt(eigen.real)


def predict(executable, directory):
    files = []
    for j in SCALES:
        label = f"rotation_{j}"
        rng = np.random.Generator(np.random.PCG64(2026121800+j))
        base.gaussian_sample(executable, directory, corrected_spectrum(j), 1, rng, label)
        for size in (base.FINE, base.COARSE):
            name = f"{label}_{size}.csv"
            f = directory/name
            f.write_text(f.read_text().replace("FBM_1_2,", f"{label},"))
            files.append(name)
    base.summarize_files(directory, files, "wave_predictions")


def score(executable, directory):
    files = ["pr.csv","int.csv"]
    for command,name in zip(("primes","integers"),files):
        with (directory/name).open("wb") as f:
            subprocess.run([str(executable),command], stdout=f, check=True)
    base.summarize_files(directory, files, "wave_next_range")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("action", choices=("predict","score"))
    args = parser.parse_args()
    d = args.directory.resolve()
    d.mkdir(parents=True, exist_ok=True)
    program = base.build(d, fresh=True)
    (predict if args.action == "predict" else score)(program,d)
