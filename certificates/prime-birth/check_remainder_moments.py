#!/usr/bin/env python3
"""Compare fixed point power sums with the floating point staircase calculation."""
import csv
from math import prod
from pathlib import Path
import subprocess
import sys

import mpmath as mp

HERE = Path(__file__).resolve().parent


def twin():
    """Recompute the twin prime constant via the tail after prime 97."""
    small = [n for n in range(2, 101) if all(n % d for d in range(2, n))]
    product = prod(1-mp.mpf(1)/(p-1)**2 for p in small if p > 2)
    # log zeta with small factors removed, then invert to extract the prime sum.
    tail = {}
    for r in range(35, 1, -1):
        s = mp.log(mp.zeta(r))+mp.fsum(mp.log1p(-mp.mpf(p)**(-r)) for p in small)
        tail[r] = s-mp.fsum(tail[j]/(j//r) for j in range(2*r, 36, r))
    return product*mp.exp(-mp.fsum((2**r-2)*v/r for r, v in tail.items()))


def samples(filename):
    with (HERE/filename).open() as f:
        return {mp.mpf(row["log_x"]): row for row in csv.DictReader(f)}


def run():
    mp.mp.dps = 95
    c = twin()
    assert abs(c-mp.mpf("0.6601618158468695739278121100145557")) < mp.mpf("1e-34")
    base = mp.euler+mp.log(2*mp.pi)-1-mp.mpf(11)/6
    cfg = {key: (1, d, mp.zeta(d), base-d*mp.zeta(d, derivative=1)/mp.zeta(d))
           for key, d in [("square", 2), ("cube", 3)]}
    cfg["all_gaps"] = 2, 2, 2*c, base
    cfg["multiples"] = 10, 2, 8*c/3, base-3*mp.log(5)/4
    gap, grids = samples("remainder_trace.csv"), samples("grid_profiles.csv")
    heights = [4, 6, 8, 10, 12, 14, 16, 17, 17.5, 18]
    points = {str(int(mp.exp(y))): y for y in heights}
    result = subprocess.check_output([sys.argv[1], *points], text=True)
    worst = {k: 0 for k in cfg}
    bound = 0
    seen = set()
    for n, name, terms, bits, *values in csv.reader(result.splitlines()):
        y = points[n]
        assert (y, name) not in seen
        seen.add((y, name))
        x = mp.exp(y)
        stride, d, norm, offset = cfg[name]
        scale = x**(1-mp.mpf(1)/(2*d))
        expected = gap[y]["signal"] if name == "multiples" else grids[y][name]
        coefs = [a*(stride*mp.mpf(2)**int(bits)/x)**j/2**96
                 for j, a in enumerate([1, -6, 9, -4])]
        g = -2*norm*mp.fsum(h*int(v) for h, v in zip(coefs, values))
        if stride == 1:
            g += norm/x
        delta = abs(scale*(g-y-offset)-mp.mpf(expected))
        worst[name] = max(delta, worst[name])
        bound = max(bound, 2*norm*int(terms)*scale*mp.fsum(map(abs, coefs)))
    assert len(seen) == len(points)*len(cfg)
    for key, err in worst.items():
        print(key, "largest scaled discrepancy", mp.nstr(err, 7))
    print("largest fixed point truncation bound", mp.nstr(bound, 7))
    assert bound < mp.mpf("1e-11") and max(worst.values()) < mp.mpf("1e-6")


if __name__ == "__main__":
    run()
