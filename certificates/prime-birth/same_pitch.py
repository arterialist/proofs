#!/usr/bin/env python3
"""Test disjoint prime bands and products through six factors. See
a-test-of-the-same-pitch-from-different-primes.md. NumPy, SciPy and C++17.
The largest sorted array needs about 1.21 GB. No files of zeros are used.
"""
import csv
from math import ceil, comb, factorial, isqrt, log, pi, prod
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np
from scipy.signal import fftconvolve


CASES = [
    (2, .59, .71, range(18, 23, 2)),
    (3, .25, .495, range(18, 29, 2)),
    (4, .20, .332, range(26, 35, 2)),
    (5, .16, .249, range(34, 41, 2)),
    (6, .14, .199, range(42, 47, 2)),
]
NORMAL = 2**16/comb(16, 8)
TAIL = prod(j*j/(48*48-j*j) for j in range(1, 9))/(48*pi)


def shape(x, a, b):
    u = ((2*x-a-b)/(b-a))**2
    return np.exp(-u/np.maximum(1-u, 1e-16))


def target(k, a, b, height, n):
    u = np.arange(n)/n
    w = shape(u, a, b)
    var = np.sum(u*w*w)/n
    conv = w
    for _ in range(k-1):
        conv = fftconvolve(conv, w)/n
    s = np.arange(len(conv))/n
    scale = conv**2/(n*var**k)
    tail = np.cumsum(scale[::-1])[::-1]
    stail = np.cumsum((s*scale)[::-1])[::-1]

    def value(x):
        idx = np.ceil(x*n).astype(int)
        return stail[idx]-x*tail[idx]

    r = (np.arange(2048)+.5)/2048
    alt = np.mean(NORMAL*np.sin(pi*r)**16*value(1+np.log1p(r)/log(height/(2*pi))))
    return var, value(np.array(1.)), alt


def bands(a, b, height, var, split):
    lim = log(height/(2*pi))
    end = ceil(np.exp(lim*(b+(.26 if split else 0))))
    good = np.ones(end+1, bool)
    good[:2] = False
    for p in range(2, isqrt(end)+1):
        if good[p]:
            good[p*p::p] = False
    primes = np.flatnonzero(good)
    u = np.log(primes)/lim

    def band(h):
        active = (u > a+h) & (u < b+h)
        p = primes[active]
        c = u[active]*shape(u[active]-h, a, b)/np.sqrt(p)
        v = var if split else np.sum(c*c)
        assert len(p) and v > 0
        return p, c/np.sqrt(v)

    data = [[band(0)]]
    if split:
        data.extend([band(-h), band(h)] for h in (.13, .26))
        total = np.concatenate([p for row in data for p, _ in row])
        assert len(np.unique(total)) == len(total)
    return data


def diagonal(row, k):
    if len(row) == 2:
        return prod(np.sum(c*c) for _, c in row)
    coeff = np.array([1.])
    for x in row[0][1]:
        series = [x**(2*j)/factorial(j)**2 for j in range(k+1)]
        coeff = np.convolve(coeff, series)[:k+1]
    return factorial(k)**2 * coeff[k]


def direct_time(k, height, data):
    # Small independent check using the original waves, no product expansion.
    n = 2**20
    result = np.zeros((len(data), len(data)))
    for base in range(0, n, 8192):
        r = np.arange(base, base+8192)/n
        t = (1+r)*height

        def signal(pc):
            p, c = pc
            out = np.zeros(len(t), complex)
            for i in range(0, len(p), 64):
                v = np.exp(-1j*t[:, None]*np.log(p[i:i+64]))
                out += np.sum(v*c[i:i+64], axis=1)
            return out

        values = np.array([signal(row[0])**k if len(row) == 1
                           else prod(map(signal, row)) for row in data])
        weight = NORMAL*np.sin(pi*r)**16/n
        result += np.real((values*weight) @ values.conj().T)
    return result


def evaluate(table, exe, k, a, b, j, *, shifted_pairs=True):
    height = 2**j
    v1 = np.array(target(k, a, b, height, 2**15))
    v2 = np.array(target(k, a, b, height, 2**16))
    assert np.max(abs(v1-v2)) < 1e-8
    var, theory, adjusted = v2
    data = bands(a, b, height, var, k == 2 and shifted_pairs)
    groups = len(data)
    args = [f"{groups} {height}"]
    counts = []
    for row in data:
        total = (comb(len(row[0][0])+k-1, k) if len(row) == 1
                 else prod(len(p) for p, _ in row))
        counts.append(total)
        args.append(f"{k if len(row) == 1 else 0} {total}")
        for p, c in row:
            args.append(str(len(p)))
            args.extend(f"{x} {y:.17g}" for x, y in zip(p, c))
    answer = subprocess.run([exe], check=True, text=True, input="\n".join(args)+"\n",
                            stdout=subprocess.PIPE).stdout.splitlines()
    lines = iter(answer)
    exact = [diagonal(row, k) for row in data]
    norms = []
    errors = []
    for moment in exact:
        measured, norm = map(float, next(lines).split())
        errors.append(abs(moment-measured))
        assert errors[-1] < 1e-10
        norms.append(norm)
    check = direct_time(k, height, data) if j == 18 and k == 3 else None
    matrix = np.zeros((groups, groups))
    for i in range(groups):
        for m in range(i, groups):
            near, value, cutoff = next(lines).split()
            delta = float(value)
            matrix[i, m] = matrix[m, i] = delta
            predicted = exact[i] if i == m else 0.
            observed = predicted-delta
            err = ""
            if check is not None:
                error = abs(observed-check[i, m])
                assert error < 2e-8
                err = f"{error:.3e}"
            table.writerow((k, j, i, m, counts[i], counts[m], near,
                            *[f"{v:.12f}" for v in (predicted, observed, delta,
                                                  theory, adjusted)],
                            *[f"{v:.3e}" for v in (TAIL*norms[i]*norms[m],
                                                  float(cutoff), max(errors[i], errors[m]))],
                            err))
    assert next(lines, None) is None
    print(k, j, "products", counts, "measured", matrix, "predicted", theory,
          "adjusted", adjusted, file=sys.stderr)
    if groups > 1:
        print("eigenvalues", np.linalg.eigvalsh(matrix), file=sys.stderr)
    sys.stdout.flush()


def main():
    path = Path(__file__).resolve().with_name("product_kernel.cpp")
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/"products"
        subprocess.run(["c++", "-O3", "-std=c++17", str(path), "-o", str(exe)], check=True)
        table = csv.writer(sys.stdout, lineterminator="\n")
        table.writerow(("k", "log2_height", "i", "j", "count_i", "count_j", "near",
                        "independent", "measured", "difference", "limit", "adjusted",
                        "omitted_bound", "cutoff_change", "diagonal_error", "time_error"))
        for k, a, b, powers in CASES:
            for j in powers:
                evaluate(table, exe, k, a, b, j)


if __name__ == "__main__":
    main()
