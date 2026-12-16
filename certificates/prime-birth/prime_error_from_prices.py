"""A frozen reconstruction from four costs and two independent comparisons.

Python 3.10+, SciPy. Use the C++ executable from interaction_prices.cpp.
No zeros, measured counts, or target values enter the reconstruction.
The C++ simulator itself uses prime numbers to compute the design costs.
"""

import argparse
import csv
from io import StringIO
from math import log, log2, sqrt
from pathlib import Path
import random
from statistics import correlation, fmean
import subprocess

from scipy.optimize import brentq
from scipy.special import expi, zeta

from several_omitted_readings import movable, retained


def measurements(binary, requests):
    source = "".join(f"{n} {k}\n" for n, k in requests)
    result = subprocess.run([str(binary)], input=source, text=True,
                            stdout=subprocess.PIPE, check=True)
    data = list(csv.DictReader(StringIO(result.stdout)))
    assert [(int(a["N"]), int(a["k"])) for a in data] == requests
    return data


def crosscheck(binary):
    known = {}
    for n in [*range(3, 801), *range(807, 20000, 157), 100000]:
        for k in range(1, 10):
            try:
                free, bound = movable(n, k)
            except ValueError:
                break
            if len(free) == bound:
                known[n, k] = len(retained(n, k))-len(free)
    for row, value in zip(measurements(binary, list(known)), known.values()):
        assert int(row["saving"]) == value
    print(len(known), "cost comparisons against explicit banks")


def grid(sample):
    if sample == "development":
        for e in range(13, 24):
            for j in range(192):
                yield 2**e+int((j+0.5)*2**e/192), e
    else:
        rng = random.Random(20261217)
        for e in (24, 25):
            step = 2**e//1024
            for j in range(1024):
                yield 2**e+j*step+rng.randrange(step), e


def li(x):
    return float(expi(log(x)))


def saddle(x, k):
    a = brentq(lambda v: v*v*log(x/v)-k*log(x*v), 1, 2*sqrt(k))
    return x/a, x*a


def experiments(x):
    lo, hi = saddle(x, 2)
    # The reference passes through the two limiting scales. Two additional
    # prices give the finite-scale version. Every four-price estimator uses
    # exactly two of the outer prices, plus the same two central ones.
    return [(x*x//2, 2), (x*x, 2), (x*x*2, 2), (x*x, 4),
            (int(lo*lo), 2), (int(hi*hi), 2), (x*x, 1)]


def asymptotic(x, k, saving):
    z, w = saddle(x, k)
    raw = (saving-(k*li(z)+li(w)-li(x)))*log(x)/sqrt(x)
    return raw-(1-2*k+k**0.75-k**0.25)


# Gram's series for the smooth Riemann R function. Only zeta at positive
# integers is used. This is a fixed table of weights, not a fitted model.
ZETA = [float(zeta(i+1., 1.)) for i in range(1, 101)]


def riemann_r(x):
    p, y, v = 1., 1., log(x)
    for i, b in enumerate(ZETA, 1):
        p *= v/i
        delta = p/(i*b)
        y += delta
        if delta < 1e-16*y:
            break
    return y


def bias(x, k):
    """Heuristic local minimum bias. No coefficients learned from the data."""
    z, w = saddle(x, k)
    a, b = log(z), log(w)
    c = k/(z*a)*(1-0.5/a-0.5/b)
    v = k*k/a**2+(w/z)/b**2
    h = brentq(lambda r: c*c*r**3-v*log(z/r), 1, z)
    # Janson, Louchard and Martin-Lof use W(t) - t^2/2.
    mean = 0.6955289995 if k == 1 else 0.9961930199
    return mean*2**(-1/3)*c*h*h


def adjusted(x, k, saving):
    z, w = saddle(x, k)
    extra = k*sum(riemann_r(x**(1/j))-riemann_r(z**(1/j))
                  for j in range(2, int(log2(x))+1))
    trend = k*riemann_r(z)+riemann_r(w)-riemann_r(x)-extra
    weight = log(x)/sqrt(x)
    return (saving-trend)*weight, (saving-trend+bias(x, k))*weight


def reconstruct(x, savings):
    # The only empirical inputs here are seven integer price differences.
    req = experiments(x)
    u, v, w, t = [asymptotic(sqrt(n), k, s)
                  for (n, k), s in zip(req[:4], savings[:4])]
    reference = (2**0.75*u+v+2**0.25*w-t)/4
    z, q = saddle(x, 2)
    a = 2*sqrt(z/x)*log(x)/log(z)
    b = sqrt(q/x)*log(x)/log(q)
    values = [adjusted(sqrt(req[i][0]), req[i][1], savings[i])
              for i in (4, 1, 5, 3)]

    def combine(u, v, w, t):
        return (a*u+v+b*w-t)/(2*a*b)

    uncorrected, corrected = [combine(*column) for column in zip(*values)]
    one = adjusted(x, 1, savings[6])[1]
    return reference, uncorrected, corrected, one


def evaluate(binary, sample):
    locations = list(grid(sample))
    data = measurements(binary, [pair for x, _ in locations for pair in experiments(x)])
    out = []
    for j, (x, e) in enumerate(locations):
        rows = data[7*j:7*j+7]
        estimates = reconstruct(x, [int(r["saving"]) for r in rows])
        target = (float(rows[1]["psi"])-x)/sqrt(x)
        out.append((x, e, target, *estimates))
    return out


def report(data):
    print("band, size, zero, reference, adjusted w/o bias, corrected, one cost, mean residual, r")
    for group in sorted({row[1] for row in data})+[None]:
        block = [v for v in data if group is None or v[1] == group]
        y = [v[2] for v in block]
        final = [v[5] for v in block]
        residual = [v-t for v, t in zip(final, y)]
        rmse = [sqrt(fmean(t*t for t in y))]
        for col in range(3, 7):
            rmse.append(sqrt(fmean((v[col]-v[2])**2 for v in block)))
        print(group or "all", len(block),
              *(f"{v:.6f}" for v in (*rmse, fmean(residual), correlation(y, final))))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required for checks")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("sample", choices=("check", "development", "holdout"))
    parser.add_argument("--save", type=Path, help="new CSV file for individual errors")
    args = parser.parse_args()
    if args.sample == "check":
        crosscheck(args.binary.resolve())
    else:
        values = evaluate(args.binary.resolve(), args.sample)
        report(values)
        if args.save:
            with args.save.open("x", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(("x", "band", "truth", "reference", "adjusted", "corrected", "one"))
                writer.writerows(values)
