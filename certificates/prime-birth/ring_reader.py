#!/usr/bin/env python3
"""A simulated low-bandwidth detector for an ideal filled Fermi ring.

Run with NumPy and Numba. A plan and analysis accompany the CSV.
The sampling and inference functions are deliberately separate.
"""
from math import sqrt
import csv
import sys

import numpy as np
from numba import njit


PREFIXES = (32, 128, 512, 2048, 8192)
BANDS = (8, 16, 32, 64)


def rng(seed):
    return np.random.Generator(np.random.PCG64(seed))


def reflection(sample, n, shots):
    """Independent Verblunsky coefficients of the circular unitary ensemble."""
    u = sample.random((shots, n))
    # Squared magnitude has law Beta(1,n-1-k) at k<n-1, and is 1 at the end.
    u[:, :-1] = np.sqrt(-np.expm1(np.log1p(-u[:, :-1])/np.arange(n-1, 0, -1)))
    u[:, -1] = 1.
    return u*np.exp(2j*np.pi*sample.random((shots, n)))


@njit
def first_modes(alpha, b):
    """Szego recurrence to degree b, then Newton identities."""
    shots, n = alpha.shape
    out = np.empty((shots, b), np.complex128)
    p = np.empty(b+1, np.complex128)
    q = np.empty(b+1, np.complex128)
    for r in range(shots):
        p[:] = q[:] = 0.
        p[0] = q[0] = 1.
        for k in range(n):
            a = alpha[r, k]
            for j in range(min(k+1, b), 0, -1):
                old = p[j-1]
                p[j] = old-a.conjugate()*q[j]
                q[j] -= a*old
            p[0] = -a.conjugate()
        for j in range(1, b+1):
            v = -j*q[j]
            for k in range(1, j):
                v -= out[r, k-1]*q[j-k]
            out[r, j-1] = v
    return out


@njit
def energy(y, last):
    """Return the squared moduli of the coefficients for each input record."""
    shots, b = y.shape
    out = np.empty((shots, last+1))
    a = np.empty(last+1, np.complex128)
    for r in range(shots):
        a[0] = 1.
        out[r, 0] = 1.
        for m in range(1, last+1):
            v = 0.j
            for j in range(1, min(m, b)+1):
                v -= y[r, j-1]*a[m-j]
            a[m] = v/m
            out[r, m] = a[m].real**2+a[m].imag**2
    return out


def baseline(b, last, noise):
    h = np.zeros(last+1)
    h[0] = 1
    weights = 1+noise**2/np.arange(1, b+1)
    for j in range(1, last+1):
        length = min(j, b)
        h[j] = np.dot(weights[:length], h[j-length:j][::-1])/j
    return h


def reader(y, noise):
    """Observe only a complex block of low harmonics and the read noise RMS."""
    b = y.shape[1]
    first, last = 2*b+1, 5*b//2+1
    p = baseline(b, last, 0.)
    h = baseline(b, last, noise)
    threshold = p[first:]**2/2
    cumulative = np.cumsum(energy(y, last), axis=0)

    def decode(values):
        hits = np.flatnonzero(values > threshold)
        return int(hits[0]+first-1) if len(hits) else -1

    result = []
    for shots in PREFIXES:
        residual = h-cumulative[shots-1]/shots
        delta = np.diff(residual[first-1:])
        result.append((shots, decode(delta), decode(residual[first:])))
    return result


def consistency():
    # Check truncated updates against full polynomials with explicit roots.
    worst = 0.
    for n in (4, 7, 12, 15):
        alpha = reflection(rng(70123+n), n, 8)
        b = n//2
        seen = first_modes(alpha, b)
        for row, observed in zip(alpha, seen):
            p = np.array([1.+0.j])
            for a in row:
                p = np.r_[0, p]-a.conjugate()*np.r_[p[::-1].conj(), 0]
            roots = np.roots(p[::-1])
            assert np.max(abs(abs(roots)-1)) < 1e-9
            expected = np.sum(np.conj(roots)[:, None]**np.arange(1, b+1), axis=0)
            worst = max(worst, np.max(abs(expected-observed)))
        # If every mode up through degree n is given, the last coefficient
        # has unit modulus and the following coefficients vanish.
        full = energy(first_modes(alpha, n+3), n+3)
        assert np.max(abs(full[:, n]-1)) < 1e-9 and np.max(full[:, n+1:]) < 1e-16
    print("worst direct trace check", worst, file=sys.stderr)
    assert worst < 1e-9


def run():
    consistency()
    truth = rng(119703)
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("record", "B", "noise_rms", "shots", "N", "difference", "raw"))
    for i in range(64):
        b = BANDS[i//16]
        n = int(truth.integers(2*b, 5*b//2+1))
        source = reflection(rng(130000+2*i), n, PREFIXES[-1])
        clean = first_modes(source, b)
        error = rng(130001+2*i).standard_normal(clean.shape+(2,))
        noisy = clean + (.20/sqrt(2))*(error[:, :, 0]+1j*error[:, :, 1])
        for noise, observed in ((0., clean), (.20, noisy)):
            for shots, diff, raw in reader(observed, noise):
                table.writerow((i, b, noise, shots, n, diff, raw))
        sys.stdout.flush()
        if i % 16 == 15:
            print("completed B =", b, file=sys.stderr)


if __name__ == "__main__":
    run()
