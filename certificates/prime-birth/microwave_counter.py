#!/usr/bin/env python3
"""Sensitivity checks on the 810-bit holdout. No new classification threshold fit."""
import argparse
import csv
from pathlib import Path
import re
import sys
import zipfile

import numpy as np

from classify_microwave_sweeps import FILES, HASH, acquire
from microwave_reflections import DATES, read_member, verified_path
from read_microwave import count_adjacent, encode

FLIPS = np.array([0., .001, .005, .01, .02, .05, .10])
PRECISION = (4, 6, 8, 10, 12, 14)


def reselect(f, samples):
    # Independently construct indices in integer sixteenths of a MHz from 4 GHz.
    # The first common site in a band is the first multiple of seven.
    coords = [7*((16000*b+6)//7)+112*j for b in range(6) for j in range(143)]
    wanted = 4+np.asarray(coords)/16000
    native = np.rint((wanted-4)/(f[1]-f[0])).astype(int)
    assert np.max(abs(f[native]-wanted)) < 1e-12
    return samples[native]


def distribution(bits, rates, width=135):
    """Joint DP in observed last sign and accumulated agreements.

    An interior flip affects two overlapping pairs. The count is not binomial.
    Each frame starts a new band and contributes no crossing comparison.
    """
    assert len(bits) % width == 0
    shape = (len(rates), 1+len(bits)-len(bits)//width)
    zero = np.zeros(shape)
    one = np.zeros(shape)
    zero[:, 0] = 1.
    length = 1
    for j, bit in enumerate(bits):
        p = (1-rates if bit else rates)[:, None]
        if j % width == 0:
            mass = zero[:, :length]+one[:, :length]
            one[:, :length] = mass*p
            zero[:, :length] = mass*(1-p)
        else:
            length += 1
            a = one[:, :length].copy()
            b = zero[:, :length].copy()
            a[:, 1:] += zero[:, :length-1]
            b[:, 1:] += one[:, :length-1]
            zero[:, :length] = (1-p)*a
            one[:, :length] = p*b
    result = zero+one
    assert np.max(abs(result.sum(axis=1)-1)) < 2e-13
    return result


def check_dp():
    # Exhaust all 256 ways to corrupt a specific two-band word.
    word = np.array([1, 1, 0, 1, 0, 0, 0, 1])
    exact = np.zeros((len(FLIPS), 7))
    for i in range(256):
        flips = (i >> np.arange(8)) & 1
        n = flips.sum()
        b = (word ^ flips).reshape(2, 4)
        a = (b[:, :-1] == b[:, 1:]).sum()
        exact[:, a] += FLIPS**n*(1-FLIPS)**(8-n)
    assert np.allclose(distribution(word, FLIPS, 4), exact, atol=1e-14, rtol=0)
    assert count_adjacent([1]*810) == 804
    assert count_adjacent(j % 2 for j in range(810)) == 0
    assert count_adjacent(j//135 % 2 for j in range(810)) == 804


def audit(root):
    check_dp()
    data = {k: verified_path(root, k, False, FILES, HASH)
            for k in ("directory", "low2", "high2")}
    with zipfile.ZipFile(data["directory"]) as z:
        listing = z.infolist()
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("loss", "index", "file_dBm", "agreements",
                     *[f"round_{n}" for n in PRECISION],
                     *[f"flip_{p:g}_correct" for p in FLIPS],
                     *[f"known_{p:g}_correct" for p in FLIPS]))
    for g, name in enumerate(DATES):
        pattern = (rf"Nonlinear port raw data for submission/{DATES[name]} "
                   rf"1 port {name} loss/with diode/(11[0-9])_(-[0-9]+)dBm\.mat")
        with data[name+"2"].open("rb") as fd:
            for info in listing:
                hit = re.fullmatch(pattern, info.filename)
                if not hit:
                    continue
                i, power = map(int, hit.groups())
                f, s = read_member(fd, FILES[name+"2"][0], info)
                raw = reselect(f, s)
                bits = list(encode(raw))
                assert np.array_equal(np.array(bits)*2-1, acquire(f, s, g).ravel())
                a = count_adjacent(bits)
                row = [name, i, power, a]
                for precision in PRECISION:
                    rounded = np.rint(raw*2**precision).astype(np.int64)
                    row.append(count_adjacent(encode(rounded)))
                prob = distribution(bits, FLIPS)
                d = np.arange(805)
                expected = 402+(a-402)*(1-2*FLIPS)**2
                assert np.max(abs(prob @ d-expected)) < 1e-9
                for threshold in (637.00116, 402+(637.00116-402)*(1-2*FLIPS[:, None])**2):
                    ok = (d > threshold) == g
                    row.extend(f"{v:.10f}" for v in (prob*ok).sum(axis=1))
                writer.writerow(row)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    audit(parser.parse_args().data)
