#!/usr/bin/env python3
"""A preregistered numerical test of single-recording pair statistics.

Run with assertions. Needs NumPy, SciPy and Odlyzko's zeros1.gz. See
building-blocks/successor-and-division/a-test-of-reflected-signs.md.
"""
import argparse
import csv
from math import floor, log, pi, sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.fft import irfft, next_fast_len, rfft
from scipy.integrate import quad

from one_projection import load, scrambled

SEED = 840100
Q = 4
LENGTHS = (.5, 1., 2., 4.)
HEIGHTS = (256, 1024, 4096)
KAPPA = 2/3
PRE = pi**2*KAPPA**2/8
A = 83701/1260


def P(x):
    u = abs(x)
    k = 2/3-u*u+u**3/2 if u <= 1 else max(0, 2-u)**3/6
    return KAPPA*np.arcsin(min(1., k/KAPPA))


B = sum(quad(lambda x: (10*P(x)+3*P(x+1))**2, k, k+1,
             epsabs=1e-12, epsrel=1e-12)[0] for k in range(-3, 2))


def curve(c):
    return B+A*(c*c/3 if c <= 1 else c-1+1/(3*c))


def timeseries(omega, weights, step, size):
    """Real part of sum weights * exp(i omega j step). See one_projection.py."""
    n = next_fast_len(size, real=True)
    mid = (size-1)/2
    k = np.rint(omega*step*n/pi).astype(int)
    delta = (omega*step-k*(pi/n))*mid
    assert np.max(np.abs(delta)) <= pi/4
    k %= 2*n
    conj = np.where(k <= n, 1, -1)
    index = np.minimum(k, 2*n-k)
    positions = np.arange(size)/mid-1
    coeff = weights*np.exp(1j*delta)
    out, power = np.zeros(size), np.ones(size)
    for j in range(17):
        bins = (np.bincount(index, coeff.real, minlength=n+1)
                + 1j*np.bincount(index, conj*coeff.imag, minlength=n+1))
        bins[[0, n]] *= 2
        out += power*irfft(bins, n=2*n, norm="forward", overwrite_x=True)[:size]/2
        coeff *= (1j/(j+1))*delta
        power *= positions
    error = 0.
    for j in (0, 1, size//3, size//2, size-2, size-1):
        direct = (weights*np.exp((1j*j*step)*omega)).real.sum()
        error = max(error, abs(out[j]-direct))
    rel = error/max(1., abs(out).max())
    assert rel < 2e-10, rel
    return out, rel


def corner(left, right):
    """Sum by i+j with 0 <= i <= j, rounded later for integer input.

    A strict pair i<j first separates into the left and right children of
    exactly one dyadic block. All pairs between the children form a convolution.
    """
    n = len(left)
    assert len(right) == n and n > 0
    m = 1 << (n-1).bit_length()
    a, b = np.zeros(m), np.zeros(m)
    a[:n], b[:n] = left, right
    result = np.zeros(2*m)
    result[::2] = a*b
    size = 1
    while size < m:
        aa = a.reshape(-1, 2*size)[:, :size]
        bb = b.reshape(-1, 2*size)[:, size:]
        freq = rfft(aa, n=2*size)
        freq *= rfft(bb, n=2*size)
        result.reshape(-1, 4*size)[:, size:3*size] += irfft(freq, n=2*size)
        size *= 2
    return result[:2*n-1]


def reflected(a, b, radius):
    """Exact integer counts in the used size range, checked against direct sums."""
    size = len(a)
    assert len(b) == size == 4*radius+1+Q//2
    shift = 2*radius+1
    rem = size-shift
    length = next_fast_len(2*size-1, real=True)
    f = rfft(a, n=length)
    f *= f if a is b else rfft(b, n=length)
    result = irfft(f, n=length)
    # Drop the two triangles for which the sites are >2*radius apart.
    cut = corner(a[:rem], b[shift:])
    if a is b:
        cut *= 2
    else:
        cut += corner(b[:rem], a[shift:])
    result[shift:shift+len(cut)] -= cut
    values = result[2*radius:2*(size-radius):2]
    out = np.rint(values)
    assert len(out) == 2*radius+1+Q//2 and np.max(abs(out-values)) < 1e-4
    for pos in (0, 1, radius, 2*radius, 2*radius+Q//2):
        j = pos+radius
        direct = np.sum(a[j-radius:j+radius+1]*b[j-radius:j+radius+1][::-1])
        assert out[pos] == direct
    return out


def check_algorithm():
    rng = np.random.default_rng(197303)
    for r in (1, 2, 7, 15, 16, 17, 31, 53, 100):
        a, b = rng.integers(-1, 2, (2, 4*r+1+Q//2)).astype(float)
        for x, y in ((a, a), (a, b), (b, a)):
            want = np.array([sum(x[i:i+2*r+1]*y[i:i+2*r+1][::-1])
                             for i in range(len(x)-2*r)])
            assert np.array_equal(reflected(x, y, r), want)


def measure(a, b, r, N, p=1.):
    u = reflected(a, b, r)/(Q*sqrt(N)*p*p)
    z = 10*u[:-Q//2]+3*u[Q//2:]
    return z-z.mean()


def thinning(s, r, N, seed):
    result = []
    masks = np.random.Generator(np.random.PCG64(seed+2000000)).random((4, len(s)))
    for mul in (1, 4):
        p = mul*N**(-.25)/2
        keep = masks < p
        a, b, c, d = s*keep
        v = measure(a, b, r, N, p)
        w = measure(c, d, r, N, p)
        result.extend((int(keep.any(axis=0).sum()), PRE*(v*w).mean()))
    return result


def prediction(rho, N):
    j = np.arange(-floor(Q*N), floor(Q*N)+1)
    u = np.arcsin(np.clip(rho, -1, 1))
    return (KAPPA**2/Q)*((1-abs(j)/(Q*N))*(10*u[abs(j)]+3*u[abs(j+Q)])**2).sum()

def run(path):
    omega = load(path)
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("seed", "spectrum", "R", "c", "sites", "reflected",
                    "finite", "zeta_limit", "read_p", "sparse_p",
                    "read_4p", "sparse_4p"))
    cache = {}
    worst = 0.
    for seed in range(SEED, SEED+24):
        real, imag = np.random.Generator(np.random.PCG64(seed)).standard_normal(
            (2, len(omega)))
        for tag, freq in (("zeta", omega), ("control", scrambled(omega, seed))):
            for R in HEIGHTS:
                delta = 1/(R*Q)
                Nmax = max(LENGTHS)*log(R)*R
                rmax = floor(Q*Nmax/2)
                # Use the second difference analytically. The omitted common
                # scale is positive. The phase shifts each bend to its center.
                w = np.sinc(freq/(2*pi*R))**2
                amp = -(real-1j*imag)*w*np.exp(1j*freq/R)
                y, err = timeseries(freq, amp, delta, 4*rmax+1+Q//2)
                worst = max(worst, err)
                signs = np.where(y >= 0, 1., -1.)
                if tag == "zeta" and R in cache:
                    rho = cache[R]
                else:
                    rho, err = timeseries(freq, w*w/np.sum(w*w),
                                          delta, floor(Q*Nmax)+Q+1)
                    assert abs(rho[0]-1) < 1e-13
                    rho[0] = 1.
                    if tag == "zeta":
                        cache[R] = rho
                    worst = max(worst, err)
                for c in LENGTHS:
                    N = c*log(R)*R
                    r = floor(Q*N/2)
                    start = 2*(rmax-r)
                    s = signs[start:start+4*r+1+Q//2]
                    v = measure(s, s, r, N)
                    score = PRE*(v*v).mean()
                    guess = prediction(rho, N)
                    if R == 4096 and c == 1:
                        k, vs, k4, vs4 = thinning(s, r, N, seed)
                        extra = [k, f"{vs:.7f}", k4, f"{vs4:.7f}"]
                    else:
                        extra = [""]*4
                    theory = f"{curve(c):.7f}" if tag == "zeta" else ""
                    table.writerow([seed, tag, R, c, len(s), f"{score:.7f}",
                                    f"{guess:.7f}", theory, *extra])
            sys.stdout.flush()
        print(seed, "max scaled synthesis discrepancy", worst, file=sys.stderr)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zeros", type=Path)
    args = parser.parse_args()
    check_algorithm()
    run(args.zeros)
