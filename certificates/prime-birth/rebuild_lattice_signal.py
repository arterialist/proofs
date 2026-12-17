#!/usr/bin/env python3
"""Predict waves, real residues and spurious peaks from the lattice transforms.

Requires python-flint and NumPy. The zeros used here play no role in generating
the original integer counts. Redirect stdout to lattice_waves.csv for the data.
"""
import csv
from math import comb, factorial, prod
from pathlib import Path
import sys

from flint import acb, acb_series, arb, ctx
import numpy as np

from find_remainder_peaks import peaks


def log(*args):
    print(*args, file=sys.stderr)


def derivative(z):
    return acb_series([z, 1], prec=2).zeta()[1]


def q(d, s):
    u = 2**(-s)
    return prod(1-u*2**j for j in range(d+1))


def residue(d, rho, dz):
    r = d*d
    s = rho/d
    h = factorial(r)*q(d, s)/prod(s+j for j in range(r+1))
    return h*prod((s-j).zeta() for j in range(d))/(d*dz)


def real_terms(d, limit=12):
    if d == 2:
        for k in range(1, min(4, limit)+1):
            # Both the numerator and denominator have one simple zero.
            j = k % 2
            ratio = (derivative(-k-j)*acb(-k-1+j).zeta()/(2*derivative(-2*k)))
            yield acb(-k), (-1)**k*comb(4, k)*q(2, acb(-k))*ratio
    else:
        for n in range(1, limit*d//2+1):
            if 2*n % d:
                rho = acb(-2*n)
                yield rho/d, residue(d, rho, derivative(rho))


def table(d):
    here = Path(__file__).resolve().parent
    with (here/"lattice_profiles.csv").open() as f:
        rows = [row for row in csv.DictReader(f) if int(row["dimension"]) == d]
    with (here/"lattice_peaks.csv").open() as f:
        observed = [float(row["displayed"]) for row in csv.DictReader(f)
                    if int(row["d"]) == d and row["start"] == "4" and row["rate"] == "32"]
    return rows, np.array(observed)


def relative(y, z):
    return np.linalg.norm(y-z)/np.linalg.norm(y)


def real_signal(y, d, correction):
    return sum(a*np.exp(y*(u-.5/d)) for u, a in correction)


def wave_signal(y, d, gamma, amp):
    return (2*(np.exp((1j/d)*y[:, None]*gamma)@amp)).real


def check_peaks(data, d, gamma, observed, end):
    result, _ = peaks(data, 32, d)
    loc = np.array([j for j, _ in result])
    hits = np.flatnonzero(np.min(abs(gamma[:, None]-loc), axis=1) <= .30)+1
    log(d, end, "predicted peaks", " ".join(f"{v:.5f}" for v in loc))
    log("matches to zeros", hits)
    if end == 18:
        mask = abs(loc[:, None]-observed) <= .06
        assert max(mask.sum(axis=0)) <= 1 and max(mask.sum(axis=1)) <= 1
        log("matches to original peaks", mask.sum(),
            "errors", np.min(abs(loc[:, None]-observed), axis=0))


def run():
    ctx.prec = 176
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("dimension", "term", "real_exponent", "angular", "a_real", "a_imag"))
    zeros = acb.zeta_zeros(1, 300)
    derivatives = [derivative(z) for z in zeros]
    assert all(z.real == arb("0.5") and z.zeta().contains(0) for z in zeros)
    assert all(abs(t) > 0 for t in derivatives)
    gamma = np.array([float(z.imag) for z in zeros])
    for d in (2, 3, 4):
        reals = list(real_terms(d))
        weights = [residue(d, z, v) for z, v in zip(zeros, derivatives)]
        for j, (s, a) in enumerate(reals+list(zip([r/d for r in zeros], weights))):
            assert a.rel_accuracy_bits() > 90
            out.writerow((d, j+1-len(reals), *(v.str(24, radius=False)
                                              for v in [s.real, s.imag, a.real, a.imag])))
        correction = [(float(s.real), float(a.real)) for s, a in reals]
        amp = np.array([complex(t) for t in weights])
        log("dimension", d, "real terms", correction[:4])
        rows, observed = table(d)
        for kind in ("log", "power"):
            selected = [row for row in rows if int(row["index"]) >= 2
                        and (int(row["step"]) >= 0) == (kind == "log")]
            index = np.array([int(row["index"]) for row in selected])
            y = np.log(index)
            truth = np.array([int(row["integer"])/int(row["index"])**(d*d)
                              for row in selected])/index**(.5/d)
            smooth = real_signal(y, d, correction)
            for count in (3, 10, 30, 100, 300):
                wave = wave_signal(y, d, gamma[:count], amp[:count])
                log(d, kind, len(y), count, "alone, with real, worst absolute",
                    "%.10g %.10g %.10g" % (relative(truth, wave),
                                            relative(truth, wave+smooth),
                                            np.max(abs(truth-wave-smooth))))
                if kind == "log" and count == 100:
                    check_peaks((wave+smooth)[::2], d, gamma, observed, 18)
        for end in (32, 60):
            y = np.log(np.floor(np.exp(4+np.arange((end-4)*32+1)/32)+.5))
            prediction = real_signal(y, d, correction)+wave_signal(y, d, gamma[:100], amp[:100])
            check_peaks(prediction, d, gamma, observed, end)


if __name__ == "__main__":
    run()
