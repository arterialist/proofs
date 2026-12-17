#!/usr/bin/env python3
"""Read the packed bend signs. Python 3.10+ standard library only.

This decoder needs no list of prime labels, zero ordinates or random numbers.
The clock step, sampling model, record length and tested range are public.
"""

import argparse
import csv
from math import floor, log, pi, sin, sqrt
from pathlib import Path
import sys

H = 1/8192
COUNT = 131070
J = floor(log(1/H)/H)
MASK = (1 << J)-1
EULER = 0.5772156649015328606
SCALE = 2*log(1/H)/3+11/9-2*(log(2*pi)+2*log(2)+EULER)/3


def recover(raw, stop=1024):
    if not 2 <= stop <= 1024:
        raise ValueError("Choose a limit between 2 and 1024")
    if len(raw) != (COUNT+7)//8:
        raise ValueError("Expected one 16384-byte bend record")
    signs = int.from_bytes(raw, "little")
    if signs >> COUNT:
        raise ValueError("Expected zero padding in the last two bits")
    marked = set()
    for n in range(2, stop+1):
        z = log(n)/H
        k = round(z)
        if k+J > COUNT:
            raise ValueError("Record does not include the requested overlap")
        u = abs(k-z)
        overlap = 2/3-u*u+u**3/2
        # Different sign = -1, same sign = +1.
        differing = ((signs ^ (signs >> k)) & MASK).bit_count()
        correlation = (J-2*differing)/J
        score = -sqrt(n)/log(n)*SCALE/overlap*sin(pi*correlation/2)
        direct = score > 0.75
        repeats = n not in marked and score > 0.5
        if repeats:
            m = n*n
            while m <= stop:
                marked.add(m)
                m *= n
        yield n, score, direct, repeats


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("record", nargs="?", type=Path,
                      default=Path(__file__).with_name("one_bit_trace.bin"))
    args.add_argument("--limit", type=int, default=128)
    args.add_argument("--csv", action="store_true")
    options = args.parse_args()
    rows = list(recover(options.record.read_bytes(), options.limit))
    if options.csv:
        table = csv.writer(sys.stdout, lineterminator="\n")
        table.writerow(("n", "score", "direct", "repeats"))
        for n, score, direct, repeats in rows:
            table.writerow([n, f"{score:.8f}", int(direct), int(repeats)])
    else:
        print("Predicted primes with the repeat rule")
        print(*[n for n, _, _, called in rows if called])
