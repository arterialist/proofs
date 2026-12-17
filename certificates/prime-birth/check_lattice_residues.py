#!/usr/bin/env python3
"""Check selected lattice residues using small complex circles and mpmath."""
import csv
from pathlib import Path

import mpmath as mp


def g(s, d):
    q = mp.fprod(1-mp.power(2, j-s) for j in range(d+1))
    beta = mp.beta(s, 1+d*d)
    return q*beta*mp.fprod(mp.zeta(s-j) for j in range(d))/mp.zeta(d*s)


def contour(s, d, nodes):
    # Integrate on the circle using the trapezoidal rule. Negative integer
    # centers are handled as ordinary points of the quadrature, without any
    # special differentiation or trivial-zero cancellation in the formula.
    offsets = [mp.mpf(".025")*mp.expjpi(mp.mpf(2*j)/nodes) for j in range(nodes)]
    return mp.fsum(h*g(s+h, d) for h in offsets)/nodes


def run():
    mp.mp.dps = 52
    worst = 0
    checks = 0
    with Path(__file__).with_name("lattice_waves.csv").open() as f:
        for row in csv.DictReader(f):
            d = int(row["dimension"])
            j = int(row["term"])
            if j > 0 and j not in (1, 2, 3, 10, 30, 100, 300):
                continue
            s = mp.mpc(row["real_exponent"], row["angular"])
            a = mp.mpc(row["a_real"], row["a_imag"])
            if j > 0:
                assert abs(mp.zeta(s*d)) < mp.mpf("1e-18")
            delta = abs(contour(s, d, 32)/a-1)
            assert delta < mp.mpf("1e-19")
            worst = max(delta, worst)
            checks += 1
    assert checks == 49
    for d in (3, 4):
        for k in (1, 2, 3):
            assert abs(contour(-k, d, 32)) < mp.mpf("1e-20")
    print("residues checked", checks, "worst relative difference", mp.nstr(worst, 8))
    print("removable integer poles checked", 6)


if __name__ == "__main__":
    run()
