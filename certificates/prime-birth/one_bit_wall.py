#!/usr/bin/env python3
"""Predict short-return range before looking up the physical layout."""
import argparse
import csv
from pathlib import Path
import sys
import zipfile

import numpy as np

from microwave_reflections import BLOCKS, SUMS, POWERS, read_member, verified_path

WALL = {**BLOCKS, "wall": (2522733335, 2555770903)}
HASHES = {**SUMS, "wall": "04c9466b8f638760b26acdd277735efa4080d8124a88263cefa54683caf7b6e6"}
PREFIX = "Nonlinear port raw data for submission/20180125 1 port low loss/with diode/"
BINS = 2**18
FREQ = 4+np.arange(601)/100
DISTANCE = 299792458*np.arange(BINS//2+1)/(2e7*BINS)
WINDOW = np.flatnonzero((2*DISTANCE >= .06) & (2*DISTANCE <= 2))


def real_z(f, signal):
    s = np.interp(FREQ, f, signal)
    assert np.min(abs(1-s)) > 0
    return ((1+s)/(1-s)).real


def sign(values):
    return np.where(values >= 0, 1., -1.)


def estimate(series):
    weights = np.hanning(len(series))
    values = (series-series.mean())*weights
    power = np.abs(np.fft.rfft(values, n=BINS))
    j = WINDOW[np.argmax(power[WINDOW])]
    for k in (j-1, j, j+1):
        direct = abs(np.sum(values*np.exp(-2j*np.pi*k*np.arange(len(series))/BINS)))
        assert abs(power[k]-direct) <= 1e-10*max(1., direct)
    return j, DISTANCE[j]


def run(root, fetch):
    if fetch:
        root.mkdir(exist_ok=True, parents=True)
    directory = verified_path(root, "directory", fetch)
    wall = verified_path(root, "wall", fetch, WALL, HASHES)
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("file_dBm", "device_dBm", "reader", "length", "bin", "metres"))
    with zipfile.ZipFile(directory) as z, wall.open("rb") as fd:
        for p in POWERS:
            traces = []
            for tag in ("Srad-SOA", "Srad"):
                info = z.getinfo(f"{PREFIX}{tag}_{p}dBm.mat")
                f, s = read_member(fd, WALL["wall"][0], info, complex_signal=True)
                traces.append(real_z(f, s))
            response, reference = traces
            diff = response-reference
            bend = response[30:]-2*response[15:-15]+response[:-30]
            for label, values in (("paired_bit", sign(diff)), ("paired_real", diff),
                                  ("single_bend", sign(bend))):
                j, d = estimate(values)
                table.writerow((p, p+35, label, len(values), j, f"{d:.9f}"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    run(args.data, args.fetch)
