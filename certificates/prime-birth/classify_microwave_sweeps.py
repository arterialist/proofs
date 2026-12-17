#!/usr/bin/env python3
"""Apply the frozen 810-bit readers to the next ten configurations per campaign."""
import argparse
import csv
from pathlib import Path
import re
import sys
import zipfile

import numpy as np

from common_microwave_grid import read_common
from microwave_reflections import BLOCKS, DATES, Q, SUMS, read_member, readers, verified_path

FILES = {**BLOCKS, "low2": (617890750, 792777096), "high2": (2924531279, 3040645757)}
HASH = {**SUMS, "low2": "1b4c240d3094bdd0cb3890435dc9e8e55f9f9b20a16c3551c89177622b5d4e15",
        "high2": "2d774de9ac5ea11574ced514ece4828e3ea595f62faa35106225746f0de416e0"}
THRESHOLDS = (56.62, .79229)


def evaluate(bits):
    assert bits.shape == (6, 135)
    mirror, agreement = np.mean([readers(row, 33) for row in bits], axis=0)
    return mirror, agreement, int(mirror > THRESHOLDS[0]), int(agreement > THRESHOLDS[1])


def acquire(f, s, g):
    mhz, signal = read_common(f, s, g)
    bits = []
    for band in range(6):
        zone = (mhz >= band*1000) & (mhz <= (band+1)*1000)
        values = signal[zone][::16]
        bends = values[:-2*Q]-2*values[Q:-Q]+values[2*Q:]
        assert (len(bends)-3)//4 == 33
        bits.append(np.where(bends[:135] >= 0, 1., -1.))
    return np.array(bits)


def shuffled(bits, group, i, p):
    result = []
    for b, values in enumerate(bits, 4):
        seed = 9300000+100000*group+1000*i+10*abs(p)+b
        result.append(np.random.Generator(np.random.PCG64(seed)).permutation(values))
    return np.array(result)


def run(root, fetch):
    if fetch:
        root.mkdir(exist_ok=True, parents=True)
    data = {k: verified_path(root, k, fetch, FILES, HASH)
            for k in ("directory", "low2", "high2")}
    with zipfile.ZipFile(data["directory"]) as z:
        listing = z.infolist()
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("loss", "index", "file_dBm", "device_dBm", "mirror", "agree",
                     "mirror_high", "agree_high", "shuf_mirror", "shuf_agree",
                     "shuf_mirror_high", "shuf_agree_high"))
    for g, name in enumerate(DATES):
        pattern = (rf"Nonlinear port raw data for submission/{DATES[name]} "
                   rf"1 port {name} loss/with diode/(11[0-9])_(-[0-9]+)dBm\.mat")
        used = set()
        with data[name+"2"].open("rb") as fd:
            for info in listing:
                hit = re.fullmatch(pattern, info.filename)
                if not hit:
                    continue
                i, p = map(int, hit.groups())
                assert (i, p) not in used
                used.add((i, p))
                f, s = read_member(fd, FILES[name+"2"][0], info)
                raw = acquire(f, s, g)
                row = [name, i, p, p+35]
                for bits in (raw, shuffled(raw, g, i, p)):
                    a, b, x, y = evaluate(bits)
                    row.extend([f"{a:.10f}", f"{b:.10f}", x, y])
                writer.writerow(row)
        assert len(used) == 50


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    run(args.data, args.fetch)
