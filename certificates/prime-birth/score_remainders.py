#!/usr/bin/env python3
"""Score precomputed peaks. This step alone requests zero ordinates."""
from pathlib import Path

import mpmath as mp
import numpy as np

HERE = Path(__file__).resolve().parent


def ratios(a, d):
    n = 2**17
    u = np.arange(len(a))/(len(a)-1)
    freq = 2*np.pi*d*32*np.arange(n//2+1)/n
    amp = abs(np.fft.rfft(a*np.sin(np.pi*u)**2, n=n))

    def nearby(x):
        return np.max(amp[abs(freq-x) <= .20])

    return np.array([nearby(v) for v in (9.057, 11.784, 27.280)])/nearby(14.135)


def run():
    with mp.workdps(24):
        roots = np.array([float(mp.im(mp.zetazero(k))) for k in range(1, 12)])
    assert roots[-1] > 50.25 and min(np.diff(roots)) > .5
    first = np.genfromtxt(HERE/"remainder_peaks.csv", names=True, delimiter=",")
    second = np.genfromtxt(HERE/"grid_peaks.csv", names=True, delimiter=",",
                           dtype=None, encoding="utf-8")
    a = np.genfromtxt(HERE/"remainder_trace.csv", names=True, delimiter=",")
    b = np.genfromtxt(HERE/"grid_profiles.csv", names=True, delimiter=",")
    print("reference ordinates", roots[:-1])
    for name in ("multiples", "all_gaps", "square", "cube"):
        d = 3 if name == "cube" else 2
        for step in (32, 64):
            if name == "multiples":
                found = first["twice_angular_frequency"][first["step"] == step]
            else:
                found = second["displayed"][(second["step"] == step)&(second["series"] == name)]
            pairs = abs(found[:, None]-roots)
            i, j = np.nonzero(pairs <= (.25 if d == 3 else .20))
            # For these settings the disjoint matching intervals and separation
            # prevent any ambiguous assignments.
            assert len(set(i)) == len(i) and len(set(j)) == len(j)
            print(name, step, "matches", len(i), "zero indices", j+1,
                  "first", min(abs(found[:3]-roots[0])), "worst", max(pairs[i, j]))
        sig = a["signal"] if name == "multiples" else b[name]
        print("amplitude ratios", ratios(sig[::2], d))
    for step in (32, 64):
        values = {row["series"]: row["angular"] for row in second
                  if row["step"] == step and row["rank"] == 1}
        print("frequency ratio", step, values["cube"]/values["square"])


if __name__ == "__main__":
    run()
