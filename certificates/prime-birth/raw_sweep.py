"""Every exposed corner through 1024 for the raw Suzuki dial.

Compute the height from the arithmetic side of the identity. This script
uses python-flint 0.9.0 and the independently reconstructed gains as a check.
"""

import argparse
import csv
from math import gcd
from pathlib import Path

from flint import arb, ctx


def knots(stop):
    root = arb(1)/4
    d = (root.digamma()-arb.pi().log())/2
    constant = (arb.pi()**2+8*arb.const_catalan())/4
    terms = [1/(2*j+2*root)**2 for j in range(80)]
    slope = moment = arb(0)
    period = 1
    for n in range(2, stop+1):
        gain = n//gcd(n, period)
        if gain == 1:
            continue
        period *= gain
        t = arb(n).log()
        x = arb(n).sqrt()
        y = arb(1)/(n*n)
        value = arb(0)
        for term in reversed(terms):
            value = value*y+term
        # Omitted positive terms in value are at most (4/3)*4^(-80).
        value += arb(0, 2*arb(1)/4**80)
        background = 4*(x+1/x-2)+d*t+constant-value/x
        f = background-(slope*t-moment)
        assert f > 0 and f < arb("0.094") and f.rad() < arb("1e-28")
        yield n, gain, t, f
        weight = arb(gain).log()/x
        slope += weight
        moment += t*weight


def upper_envelope(points):
    # Each entry is (first winning tilt, slope, intercept, n).
    hull = []
    for n, _, t, f in points:
        intercept = f-t*t/2
        while hull:
            prev, s, b, _ = hull[-1]
            cross = (b-intercept)/(t-s)
            if prev is None or cross > prev:
                break
            assert cross < prev
            hull.pop()
        hull.append((cross if hull else None, t, intercept, n))
    return hull


def main(path):
    left = arb(2).log()
    right = arb(1024).log()+arb(1)/2
    assert arb(3072).log() > right + arb(1)/2
    points = list(knots(3072))
    winners = {}
    hull = upper_envelope(points)
    measure = arb(0)
    for i, (a, t, _, n) in enumerate(hull):
        b = hull[i+1][0] if i+1 < len(hull) else None
        if a is not None and a > right or b is not None and b < left:
            continue
        if a is None or a < left:
            a = left
        else:
            assert a > left
        if b is None or b > right:
            b = right
        else:
            assert b < right
        assert b > a
        winners[n] = (a, b)
        measure += b-a
        if n <= 1024:
            assert b < right
            if n > 2:
                assert a > left
    assert (measure-(right-left)).contains(0)
    assert measure.rad() < arb("1e-22")
    at_most = [p for p in points if p[0] <= 1024]
    with Path(__file__).with_name("zeros_to_clock.csv").open() as f:
        verified = {int(r["n"]): int(r["gain"]) for r in csv.DictReader(f) if r["gain"] != "1"}
    assert verified == {n: p for n, p, _, _ in at_most}
    seen = [n for n in verified if n in winners]
    print("All corners, visible, visible primes, visible repeats",
          len(verified), len(seen), sum(n == verified[n] for n in seen),
          sum(n != verified[n] for n in seen))
    print("Visible through 1024", seen)
    if path is not None:
        with path.open("w", newline="") as f:
            out = csv.writer(f, lineterminator="\n")
            out.writerow(["n", "gain", "distance_signal", "first_tilt", "last_tilt"])
            for n, p, _, value in at_most:
                interval = (["%.13f" % float(y.mid()) for y in winners[n]]
                            if n in winners else ["", ""])
                out.writerow([n, p, "%.13f" % float(value.mid()), *interval])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path)
    ctx.prec = 144
    main(parser.parse_args().csv)
