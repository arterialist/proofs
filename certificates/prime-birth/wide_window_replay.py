#!/usr/bin/env python3
"""Reconstruct GRB 160625B pair histograms from 64- to 129-tick windows.

Python 3.10+, standard library and an executable compiled from wide_windows.cpp.
Run with assertions enabled. Test plan and limitations are in
building-blocks/successor-and-division/predicting-the-recovery-edge.md.
"""

import argparse
from array import array
import csv
from fractions import Fraction as F
from pathlib import Path
from random import Random
import subprocess
import sys
from urllib.error import URLError

from pair_merge import lag_histogram
import time_direction as data
from window_threshold import decode, design

TRIGGER = "160625945"
DIRECTORY = f"fermi/data/gbm/bursts/2016/bn{TRIGGER}/current/"
SOURCES = ["https://heasarc.gsfc.nasa.gov/FTP/"+DIRECTORY,
           "https://nasa-heasarc.s3.amazonaws.com/"+DIRECTORY]
NAI = [f"n{i:x}" for i in range(12)]
BGO = ["b0", "b1"]
D = 16
QUERIES = sorted({(n, d-1+g) for n, g in design(64, 1) for d in range(1, D+1)})


def file_hashes():
    sha = Path(__file__).with_name("gbm_160625945.sha256")
    lines = [line.split() for line in sha.read_text().splitlines()]
    result = {file: digest for digest, file in lines}
    expected = {f"glg_tte_{name}_bn{TRIGGER}_v00.fit" for name in NAI+BGO}
    assert len(lines) == len(result) and set(result) == expected
    return result


def load(folder, detector, fetch):
    name = f"glg_tte_{detector}_bn{TRIGGER}_v00.fit"
    digests = file_hashes()
    for base in SOURCES:
        try:
            raw = data.first.get_data(folder, name, fetch, base=base, digests=digests)
        except URLError:
            if base == SOURCES[-1]:
                raise
            continue
        break
    # Whole-file FITS checksum in addition to the published file manifest.
    block = array("I", raw)
    assert block.itemsize == 4 and len(raw) % 2880 == 0
    if sys.byteorder == "little":
        block.byteswap()
    assert sum(block) % (2**32-1) == 0
    ident = ("NAI_" if detector in NAI else "BGO_")+f"{int(detector[1], 16):02d}"
    assert ("DETNAM  = '"+ident).encode("ascii") in raw[14400:20160]
    return data.records(raw, TRIGGER)


def read_windows(exe, rows, requests):
    calls = f"{len(rows)} {len(requests)}\n"
    calls += "".join(f"{t} {m}\n" for t, m in rows)
    calls += "".join(f"{n} {g}\n" for n, g in requests)
    raw = subprocess.run([str(exe.resolve())], text=True, input=calls,
                         stdout=subprocess.PIPE, check=True)
    output = [tuple(map(int, s.split())) for s in raw.stdout.splitlines()]
    assert [v[:2] for v in output] == requests
    return [{row[:2]: row[j] for row in output} for j in (2, 3)]


def unit_tests(exe):
    """Compare run-length products with direct window sums at each start."""
    rng = Random(20261217)
    rows = [[], [(0, 1)], [(-2, 1), (-2, 0), (3, 0), (9, 1)]]
    for _ in range(15):
        rows.append(sorted((rng.randrange(-25, 26), rng.randrange(2))
                           for _ in range(24)))
    tests = sorted(set(QUERIES) | {(n, g) for n in (1, 2, 3, 7) for g in range(4)})
    for record in rows:
        products = read_windows(exe, record, tests)
        for n in sorted({n for n, _ in tests}):
            x, y = {}, {}
            for t, mark in record:
                for i in range(t-n+1, t+1):
                    y[i] = y.get(i, 0)+1
                    x[i] = x.get(i, 0)+mark
            for width, g in tests:
                if width != n:
                    continue
                for stream, sign in zip(products, (1, -1)):
                    value = sum(c*y.get(i+sign*(n+g), 0) for i, c in x.items())
                    assert value == stream[n, g]
        for stream, P in zip(products, lag_histogram(record, D+1)):
            assert [decode(stream, 64, 1, d) for d in range(1, D+1)] == P[1:]
    print("Compared", len(rows)*len(tests)*2, "products with literal window sums.",
          file=sys.stderr)


def score(result):
    # after is the first array. All four outputs and both scores are exact.
    after, before = result
    z = []
    for row, start in ((before, 1), (after, 5)):
        baseline = sum(row[9:17])
        assert baseline
        z.extend(F(row[i]*8, baseline) for i in (start, start+1))
    estimates = [[F(num, 1000) for num in series]
                 for series in [[245, 955, 320, 980], [125, 875, 125, 875]]]
    errors = [sum((a-b)**2 for a, b in zip(z, m)) for m in estimates]
    return z, errors


def examine(exe, rows, detector, table):
    products = read_windows(exe, rows, QUERIES)
    reconstructed = []
    for stream in products:
        p = [0]+[decode(stream, 64, 1, d) for d in range(1, D+1)]
        wrapped = {key: value % 65536 for key, value in stream.items()}
        assert p == [0]+[decode(wrapped, 64, 1, d, 65536) for d in range(1, D+1)]
        reconstructed.append(p)
    check = lag_histogram(rows, D+1)
    for i, sign in enumerate(("after", "before")):
        assert reconstructed[i] == check[i]
        stream = products[i]
        for d in range(1, D+1):
            terms = [stream[n, d-1+g] for n, g in ((65, 0), (64, 1), (129, 0), (128, 2))]
            assert 2*terms[0]-2*terms[1]-terms[2]+terms[3] == check[i][d]
            table.writerow([detector, sign, d, *terms, reconstructed[i][d], check[i][d]])
    return reconstructed


def aggregate(results):
    return [[sum(r[i][d] for r in results) for d in range(D+1)] for i in (0, 1)]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("--exe", type=Path, required=True)
    p.add_argument("--fetch", action="store_true")
    p.add_argument("--prior", action="store_true",
                   help="Retrospective check on earlier files only")
    p.add_argument("--readings", type=Path, required=True)
    args = p.parse_args()
    unit_tests(args.exe)
    summary = csv.writer(sys.stdout, lineterminator="\n")
    summary.writerow(("detector", "events", "pha127", "max_tick_error", "after_1_to_4",
                      "before_1", "before_2", "after_5", "after_6", "duration_sse",
                      "half_tick_sse", "half_tick_better", "max_count"))
    results = {}

    def report(key, entries):
        ev = sum(v[0] for v in entries)
        marked = sum(v[1] for v in entries)
        resolution = max(v[2] for v in entries)
        group = aggregate([v[3] for v in entries])
        z, e = score(group)
        summary.writerow([key, ev, marked, f"{resolution:.8f}", sum(group[0][1:5]),
                          *(f"{float(k):.9f}" for k in z+e), int(e[1] < e[0]),
                          max(map(max, group))])
        sys.stdout.flush()
        if len(entries) > 1:
            print(key, "after", group[0][1:], "before", group[1][1:],
                  file=sys.stderr)

    with args.readings.open("w", newline="") as out:
        table = csv.writer(out, lineterminator="\n")
        table.writerow(("detector", "direction", "lag_ticks", "C65_at_lag_minus_1",
                        "C64_at_lag", "C129_at_lag_minus_1", "C128_at_lag_plus_1",
                        "reconstructed", "direct"))
        if args.prior:
            for burst, source, hashes in data.FILES:
                entries = []
                for name in hashes:
                    key = burst+"_"+name.split("_")[2]
                    raw = data.first.get_data(args.folder, name, args.fetch, base=source,
                                              digests=hashes)
                    events, resolution = data.records(raw, burst)
                    rows = [(t, int(c == 127)) for t, c in events]
                    del events
                    hist = examine(args.exe, rows, key, table)
                    item = len(rows), sum(m for _, m in rows), resolution, hist
                    entries.append(item)
                    report(key, [item])
                report(burst, entries)
            return
        for key in NAI+BGO:
            events, resolution = load(args.folder, key, args.fetch)
            rows = [(t, int(c == 127)) for t, c in events]
            del events
            hist = examine(args.exe, rows, key, table)
            results[key] = (len(rows), sum(m for _, m in rows), resolution, hist)
            del rows
            report(key, [results[key]])
            out.flush()
    report("NaI", [results[k] for k in NAI])
    report("BGO", [results[k] for k in BGO])


if __name__ == "__main__":
    main()
