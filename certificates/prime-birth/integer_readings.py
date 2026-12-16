"""Single-record verification. Run with Python 3.10+, NumPy and assertions on.

See integer-readings-design.md for the fixed cases. This finite test is separate
from the asymptotic arguments in one-noisy-record.md. No external data needed.
"""
from collections import Counter
from itertools import combinations
from math import isqrt, pi

import numpy as np

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
LENGTHS = (4096, 65536, 1048576)
PROBES = sorted(set(PRIMES)
                | {p*p for p in PRIMES}
                | {p*q for p, q in combinations(PRIMES, 2)}
                | {p*p*q for p in PRIMES for q in PRIMES})
CUT = 1/(8*pi)
CASES = ("clean", "noise1", "noise8", "single", "row")
METHODS = ("baseline", "products")


def products(roots):
    terms = [1]
    for r in roots:
        terms.extend([r*x for x in terms])
    return terms


def counts(length, roots, deletion):
    """Integer counts via exact placement in arrival bins."""
    assert length**2 < 2**53 and len(set(roots)) == len(roots) and deletion not in roots
    bins = np.zeros(length+1, dtype=np.int64)
    terms = products(roots)
    for v in terms:
        m = np.arange(1, isqrt(length*length//v)+1, dtype=np.int64)
        if not m.size:
            continue
        m = m[m % deletion != 0]
        squares = v*(m*m)
        ceiling = np.sqrt(squares).astype(np.int64)
        ceiling += ceiling*ceiling < squares
        assert np.all((ceiling-1)**2 < squares) and np.all(squares <= ceiling**2)
        # Consecutive arrivals within a given term are at least one apart.
        assert np.all(ceiling[1:] > ceiling[:-1])
        bins[ceiling] += 1
    record = np.cumsum(bins[1:])
    check = set(int(i) for i in np.geomspace(1, length, 65)) | set(LENGTHS)
    for t in check:
        if t <= length:
            m = [isqrt(t*t//v) for v in terms]
            assert record[t-1] == sum(k-k//deletion for k in m)
    return record.astype(float)


def add_wave(signal, n, w, coeff):
    factor = 1 if w == 4 else 2
    phase = n*(2*pi/np.sqrt(w))
    signal += factor*(coeff.real*np.cos(phase)-coeff.imag*np.sin(phase))


def conditions(order, rng):
    length = max(LENGTHS)
    roots, deletion = order[:7], order[7]
    alpha = 1-1/deletion
    record = counts(length, roots, deletion)
    yield "clean", record
    noise = rng.standard_normal(length)
    yield "noise1", record+noise
    yield "noise8", record+8*noise
    wave = record+2*noise
    n = np.arange(1, length+1, dtype=float)

    def missing(p):
        return -alpha/((p-1)*(1-np.exp(-2j*pi/p)))

    line = alpha/(2j*pi)
    add_wave(wave, n, roots[0], -line)
    add_wave(wave, n, deletion**2, -missing(deletion))
    add_wave(wave, n, order[8], line)
    add_wave(wave, n, order[9]**2, missing(order[9]))
    yield "single", wave
    damaged = wave.copy()
    for q in roots[1:6]:
        add_wave(damaged, n, roots[0]*q, -line)
    yield "row", damaged


def amplitudes(signal, check, probes=PROBES):
    """Off-grid Fourier means via centered Taylor terms at the nearest FFT bin."""
    length = len(signal)
    n = np.arange(1, length+1, dtype=float)
    t = n/length
    residual = signal-t*(2*signal.sum()/(length+1))
    position = length/np.sqrt(probes)
    nearest = np.rint(position).astype(np.int64)
    reflected = nearest > length//2
    indices = np.where(reflected, length-nearest, nearest)
    tail = position-nearest
    phase = np.exp(-1j*pi*(2*nearest/length+tail))/length
    weights = residual.copy()
    result = np.zeros(len(position), dtype=np.complex128)
    for j in range(20):
        bins = np.fft.rfft(weights)[indices]
        bins[reflected] = bins[reflected].conj()
        result += bins*phase
        phase *= (-2j*pi/(j+1))*tail
        weights *= t-.5
    discrepancy = 0.
    if check:
        for idx in [0, 1, 2, 5, len(probes)//2, len(probes)-1, int(np.argmax(abs(tail)))]:
            direct = np.mean(residual*np.exp((-2j*pi/np.sqrt(probes[idx]))*n))
            discrepancy = max(discrepancy, abs(direct-result[idx]))
        assert discrepancy < 1.e-7
    return dict(zip(probes, result)), discrepancy


def read(scores):
    singles = {p: -scores[p].imag > CUT for p in PRIMES}
    k = sum(singles.values())

    def verdict(r, d):
        return "?" if r and d else "R" if r else "D" if d else "K"

    baseline, repeated = {}, {}
    for p in PRIMES:
        baseline[p] = verdict(singles[p], abs(scores[p*p]) > CUT)
        rs = sum(-scores[p*q].imag > CUT for q in PRIMES if p != q)
        ds = sum(scores[p*p*q].imag > CUT for q in PRIMES)
        repeated[p] = verdict(2*rs > k, 2*ds > k)
    return baseline, repeated


def run():
    if not __debug__:
        raise RuntimeError("use Python without -O")
    ordering = np.random.default_rng(271828)
    lists = [ordering.permutation(PRIMES).tolist() for _ in range(16)]
    errors = np.random.default_rng(1618033)
    totals = Counter()
    worst = 0.
    for i, order in enumerate(lists):
        truth = dict(zip(order, "R"*7+"D"+"K"*7))
        for label, signal in conditions(order, errors):
            for length in LENGTHS:
                scores, delta = amplitudes(signal[:length], i == 0 or length == min(LENGTHS))
                worst = max(worst, delta)
                for name, decisions in zip(METHODS, read(scores)):
                    totals[length, label, name, "all"] += int(decisions == truth)
                    totals[length, label, name, "ok"] += sum(
                        decisions[p] == truth[p] for p in PRIMES)
                    totals[length, label, name, "?"] += list(decisions.values()).count("?")
        print("complete:", i+1, flush=True)
    print(len(PROBES), "distinct frequencies, max direct comparison error", worst)
    print("prefix, case, (correct/240, complete/16, conflicts) baseline then products")
    for length in LENGTHS:
        for case in CASES:
            print(length, case, *[tuple(totals[length, case, name, t] for t in ("ok", "all", "?"))
                                  for name in METHODS])


if __name__ == "__main__":
    run()
