#!/usr/bin/env python3
"""Finite prime-product interference at four bands and six height scales.

See a-test-of-close-prime-products.md. Requires NumPy and SciPy. Uses no zeros.
"""
from functools import lru_cache
from math import ceil, isqrt, log, pi, sqrt
import csv
import sys

import numpy as np
from scipy.fft import fft
from scipy.signal import fftconvolve

BANDS = ((.10, .49), (.30, .70), (.40, .80), (.40, .98))
POWERS = tuple(range(12, 23, 2))
SEEDS = tuple(range(610800, 610816))


@lru_cache(maxsize=1)
def primes():
    n = ceil(2**max(POWERS)/(2*pi))
    good = np.ones(n+1, bool)
    good[:2] = False
    for j in range(2, isqrt(n)+1):
        if good[j]:
            good[j*j::j] = False
    return np.flatnonzero(good)


def shape(u, band):
    a, b = band
    v = ((2*u-a-b)/(b-a))**2
    return np.exp(-v/np.maximum(1-v, 1e-15))


@lru_cache(maxsize=None)
def predict(band, steps):
    v = np.arange(steps)/steps
    w = shape(v, band)
    var = np.sum(v*w*w)/steps
    conv = fftconvolve(w, w)/steps
    density = conv**2/(var*var*steps)
    s = np.arange(len(conv))/steps
    # Prefix tails yield the ramp integral for arbitrary thresholds.
    mass = np.cumsum(density[::-1])[::-1]
    weighted = np.cumsum((density*s)[::-1])[::-1]
    return weighted, mass


def prediction(band, L, steps):
    weighted, mass = predict(band, steps)
    def ramp(t):
        k = np.ceil(t*steps).astype(int)
        return weighted[k]-t*mass[k]
    u = (np.arange(2048)+.5)/2048
    check = np.mean((8/3)*np.sin(pi*u)**4*ramp(1+np.log1p(u)/L))
    return max(0., ramp(np.array(1.))), max(0., check)


def four_prime_integral(p, c, R):
    """Independent check of the continuous fourth moment for small arrays.

    Enumerate unordered pairs of primes, then every pair of such products.
    Kernel below is the exact cosine transform of the normalized time window.
    """
    j, k = np.triu_indices(len(p))
    prod = p[j]*p[k]
    weight = c[j]*c[k]*np.where(j == k, 1, 2)
    total = 0.
    for i in range(0, len(weight), 96):
        block = prod[i:i+96, None]
        x = (R/(2*pi))*np.log1p((block-prod)/prod)
        kernel = np.sinc(x)
        for shift, v in ((1, 2/3), (2, 1/6)):
            kernel += v*(np.sinc(x-shift)+np.sinc(x+shift))
        kernel *= np.cos(3*pi*x)
        total += np.sum(weight[i:i+96, None]*kernel*weight)
    return total


def sample(R, L, omega, c, band, density, *, sixth=False):
    """Uniform grid on [R,2R); arbitrary frequencies via a block Taylor expansion."""
    spread = band[1]-band[0]
    order = 3 if sixth else 2
    wanted = ceil((order*spread+.25)*density*R*L/(2*pi))
    block = min(131072, 1 << max(8, (wanted-1).bit_length()))
    n = block*ceil(wanted/block)
    dt = R/n
    bins = 2*block
    mid = (block-1)/2
    index = np.rint(omega*(dt*bins/(2*pi))).astype(int)
    residual = (omega*dt-index*(2*pi/bins))*mid
    assert np.max(abs(residual)) <= pi/4
    index %= bins
    j = np.arange(block)
    arg = j/mid-1
    s2 = s4 = s6 = worst = 0.
    # No significant contribution can reach the nearest aliases at this grid.
    for base in range(0, n, block):
        values = np.zeros(block, dtype=complex)
        phase = np.exp(-1j*omega*(R+base*dt)+1j*(-residual))
        coeff = c*phase
        power = np.ones(block)
        for k in range(17):
            binsum = (np.bincount(index, coeff.real, minlength=bins)
                      + 1j*np.bincount(index, coeff.imag, minlength=bins))
            values += power*fft(binsum, overwrite_x=True)[:block]
            coeff *= (-1j/(k+1))*residual
            power *= arg
        if base in (0, block*(n//block//2), n-block):
            for pos in (0, block//3, block-1):
                target = np.sum(c*np.exp(-1j*omega*(R+(base+pos)*dt)))
                worst = max(worst, abs(values[pos]-target))
        if sixth:
            weights = (2**16/12870)*np.sin(pi*(base+j)/n)**16
        else:
            weights = (8/3)*np.sin(pi*(base+j)/n)**4
        energy = abs(values)**2
        s2 += np.sum(weights*energy)
        s4 += np.sum(weights*energy**2)
        if sixth:
            s6 += np.sum(weights*energy**3)
    if sixth:
        return np.array([s2/n, s4/n, s6/n]), n, worst
    return s2/n, s4/n, n, worst

def record(writer, j, band, seed=None):
    R = 2**j
    L = log(R/(2*pi))
    p = primes()
    u = np.log(p)/L
    keep = (band[0] < u) & (u < band[1])
    p, u = p[keep], u[keep]
    c = u*shape(u, band)/np.sqrt(p)
    V = np.sum(c*c)
    assert V > 0
    ind = 2-np.sum(c**4)/V**2
    # Normalize before the transform, so the mean squared modulus target is 1.
    c = c/sqrt(V)
    if seed is not None:
        angle = np.random.Generator(np.random.PCG64(seed)).uniform(0, 2*pi, len(p))
        c = c*np.exp(1j*angle)
    omega = np.log(p)
    d, dc = prediction(band, L, 2**16)
    d2, dc2 = prediction(band, L, 2**17)
    assert max(abs(d-d2), abs(dc-dc2)) < 2e-8
    m2, m4, n, err = sample(R, L, omega, c, band, 1.)
    m2a, m4a, n2, err2 = sample(R, L, omega, c, band, 1.35)
    if n2 == n:
        m2a, m4a, n2, err2 = sample(R, L, omega, c, band, 2.)
    assert n2 > n
    diff = max(abs(m2-m2a), abs(m4-m4a))
    assert max(err, err2, diff) < 1e-5
    exact = ""
    if j == 12:
        checked = four_prime_integral(p, c, R)
        assert abs(m4-checked) < 1e-9
        exact = f"{abs(m4-checked):.3e}"
    writer.writerow((j, *band, seed if seed is not None else "primes", len(p), n, n2,
                     *[f"{v:.9f}" for v in (V, m2, ind, m4, ind-m4, d2, dc2)],
                     f"{diff:.3e}", f"{max(err, err2):.3e}", exact))
    sys.stdout.flush()


def run():
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("power", "lower", "upper", "input", "primes", "sites", "refined",
                    "V", "second", "independent_fourth", "fourth", "difference",
                    "limit", "density_adjusted", "mesh_error", "sample_error",
                    "expanded_error"))
    for j in POWERS:
        for band in BANDS:
            record(table, j, band)
        print("finished height", 2**j, file=sys.stderr)
    for seed in SEEDS:
        record(table, 18, BANDS[-1], seed)


if __name__ == "__main__":
    run()
