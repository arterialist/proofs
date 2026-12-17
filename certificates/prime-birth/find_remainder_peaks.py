#!/usr/bin/env python3
"""Extract peaks without consulting the zeta function."""
from pathlib import Path
import csv
import sys

import numpy as np


def peaks(y, step, d=2):
    n = 2**17*(step//32)
    window = np.sin(np.pi*np.arange(len(y))/(len(y)-1))**2
    spectrum = 2*abs(np.fft.rfft(y*window, n=n))/np.sum(window)
    grid = (2*d)*np.pi*step*np.arange(len(spectrum))/n
    inside = (grid > 8) & (grid < 50)
    candidates = np.flatnonzero(inside & (spectrum > np.roll(spectrum, 1))
                                & (spectrum >= np.roll(spectrum, -1)))
    chosen = []
    for j in sorted(candidates, key=lambda k: -spectrum[k]):
        if all(abs(grid[j]-loc) >= .9 for loc, _ in chosen):
            chosen.append((grid[j], spectrum[j]))
        if len(chosen) == 10:
            break
    return chosen, np.max(spectrum[inside])


def run():
    source = Path(__file__).with_name("remainder_trace.csv")
    data = np.genfromtxt(source, delimiter=",", names=True)
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("step", "rank", "twice_angular_frequency", "amplitude"))
    for rate in (32, 64):
        a = data[::64//rate]
        assert np.allclose(np.diff(a["log_x"]), 1/rate)
        result, sig = peaks(a["signal"], rate)
        for j, (location, value) in enumerate(result):
            table.writerow((rate, j+1, f"{location:.9f}", f"{value:.9f}"))
        _, control = peaks(a["control"], rate)
        print("control ratio", rate, control/sig, file=sys.stderr)
        for lo in (4, 8, 12, 16):
            z = a["signal"][(a["log_x"] >= lo) & (a["log_x"] < lo+4)]
            print("RMS starting at", lo, np.sqrt(np.mean(z*z)), file=sys.stderr)


if __name__ == "__main__":
    run()
