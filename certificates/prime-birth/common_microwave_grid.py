#!/usr/bin/env python3
"""Post hoc controls for the diode-loaded cavity comparison. No interpolation."""
import argparse
import csv
from pathlib import Path
import re
import sys
import zipfile

import numpy as np

from microwave_reflections import BLOCKS, DATES, Q, read_member, readers, verified_path


def read_common(f, s, g):
    # Common step 7/16 MHz. Low and high native grids step by 1/16 and 7/64.
    step = (7, 4)[g]
    idx = np.arange(6000*16//7+1)
    mhz = idx*(7/16)
    assert np.max(abs(f[idx*step]-(4+mhz/1000))) < 1e-12
    return mhz, s[idx*step]


def compare(mhz, signal, multiple, group, index, p):
    values = []
    sites = 0
    for b in range(6):
        within = (mhz >= b*1000) & (mhz <= (b+1)*1000)
        v = signal[within][::multiple]
        y = v[:-2*Q]-2*v[Q:-Q]+v[2*Q:]
        r = (len(y)-3)//4
        y = y[:4*r+3]
        sites += len(y)
        assert r >= 1
        seed = 9400000+100000*group+1000*index+10*abs(p)+b
        perm = np.random.Generator(np.random.PCG64(seed)).permutation(len(y))
        raw = np.where(y >= 0, 1., -1.)
        balanced = -np.ones(len(y))
        balanced[np.argsort(y, kind="stable")[len(y)//2:]] = 1
        result = [abs(raw.mean())]
        for a in (raw, balanced, balanced[perm]):
            result.extend(readers(a, r))
        values.append(result)
    return [sites, *[f"{x:.10f}" for x in np.mean(values, axis=0)]]


def run(root):
    data = {k: verified_path(root, k, False) for k in ("directory", "low", "high")}
    with zipfile.ZipFile(data["directory"]) as z:
        listing = z.infolist()
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("loss", "index", "file_dBm", "stride_MHz", "sites",
                    "imbalance", "raw", "raw_adjacent", "balanced",
                    "balanced_adjacent", "shuffled", "shuffled_adjacent"))
    for g, name in enumerate(DATES):
        pattern = (rf"Nonlinear port raw data for submission/{DATES[name]} "
                   rf"1 port {name} loss/with diode/(10[0-9])_(-[0-9]+)dBm\.mat")
        with data[name].open("rb") as fd:
            for info in listing:
                hit = re.fullmatch(pattern, info.filename)
                if not hit:
                    continue
                i, p = map(int, hit.groups())
                f, s = read_member(fd, BLOCKS[name][0], info)
                mhz, response = read_common(f, s, g)
                for m in (1, 2, 3, 4, 5, 6, 8, 12, 16, 20, 24):
                    row = compare(mhz, response, m, g, i, p)
                    table.writerow([name, i, p, 7*m/4, *row])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    run(parser.parse_args().data)
