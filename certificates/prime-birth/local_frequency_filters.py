#!/usr/bin/env python3
"""Read local frequency statistics from a sparse one-bit projection.

Reproduces a-test-of-local-frequency-filters.md. NumPy, SciPy, assertions.
The decoder sees one mask, signs, frequency scale and the window. The prime,
zero and random-matrix calculations are independent score references.
"""
import argparse
import csv
from math import ceil, floor, log, pi, sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.fft import fft, fftfreq, fftshift, next_fast_len
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
from scipy.linalg import cholesky
from scipy.special import roots_legendre

from one_projection import load
from reflect_signs import timeseries

BAND = .85
SEED = 240600
HEIGHTS = (256, 1024, 4096, 8192)
WINDOWS = ("one", "two")
LAMBDAS = (.25, 1.)
KAPPA = 2/3
ALPHA = sqrt(2/pi)
BASE_INT = quad(lambda t: np.exp(-2*t*t/(1-t*t)), -1., 1.,
                epsabs=1e-13, epsrel=1e-13)[0]


def bump(x):
    q = np.asarray(x)**2
    return np.exp(-q/np.maximum(1-q, 1e-12))


def window(t, shape):
    if shape == "one":
        return bump(t/.4)/sqrt(.4*BASE_INT)
    assert shape == "two"
    return (bump((t+.3)/.09)+1j*bump((t-.3)/.09))/sqrt(.18*BASE_INT)


class Grid:
    def __init__(self, r):
        self.r = r
        self.L = log(r)
        self.q = ceil(self.L)
        self.delta = 1/(r*self.q)
        self.radius = floor(BAND*self.L/(2*self.delta))
        self.t = np.arange(-self.radius, self.radius+1)*self.delta
        self.length = next_fast_len(ceil(4*self.L/self.delta))
        bins = r*self.delta*self.length/(2*pi)
        self.idx = np.arange(ceil(bins), floor(2*bins)+1)
        self.x = self.idx*(2*pi/(self.delta*self.length))
        self.step = self.L/(self.delta*self.length)
        assert self.step <= .25 and r <= self.x[0] < self.x[-1] <= 2*r
        self.y = self.x/r
        self.g = np.sinc(self.y/(2*pi))**4


def kernel_correction(grid):
    # Integral of e(K(u)/kappa)*cos(y*u), with y=x/R.
    result = np.zeros_like(grid.y)
    t, weights = roots_legendre(64)
    for j in (0, 1):
        u = j+(1+t)/2
        k = 2/3-u*u+u**3/2 if j == 0 else (2-u)**3/6
        z = k/KAPPA
        # factor 2 from evenness cancels interval half from mapping
        result += np.cos(np.outer(grid.y, u)) @ (weights*(2/pi)*(np.arcsin(z)-z))
    return result


def observe(omega, grid, seed):
    a, b = np.random.Generator(np.random.PCG64(seed)).standard_normal((2, len(omega)))
    w = np.sinc(omega/(2*pi*grid.r))**2
    coeff = -(a-1j*b)*w*np.exp(1j*omega*(grid.t[0]+1/grid.r))
    y, err = timeseries(omega, coeff, grid.delta, len(grid.t))
    maskseed = 3000000+10000*(seed-SEED)+grid.r
    keep = np.random.Generator(np.random.PCG64(maskseed)).random(len(y)) < 1/grid.q
    return np.flatnonzero(keep), np.where(y[keep] >= 0, 1., -1.), err


def read(grid, sites, signs, shape, correction, check):
    weights = window(grid.t[sites]/grid.L, shape)*signs
    a = np.zeros(grid.length, dtype=complex)
    a[(sites-grid.radius) % grid.length] = weights
    val = fft(a, overwrite_x=True)[grid.idx]
    if check:
        for k in (0, len(val)//3, len(val)//2, len(val)-1):
            want = np.sum(weights*np.exp(-1j*grid.x[k]*grid.t[sites]))
            assert abs(want-val[k]) <= 2e-8*max(1., abs(want))
    c = KAPPA+(11/9-KAPPA*(log(2*pi)+2*log(2)+np.euler_gamma))/grid.L
    assert 0 < c < KAPPA
    m = 2*sqrt(KAPPA/(grid.r*grid.L))*val.real/(ALPHA*np.sqrt(grid.g))
    # The exponents below include the factor 1/2 in exp(D/2).
    half = KAPPA*(1+correction)/(ALPHA**2*grid.g)
    finite = c*(1-1/grid.q+correction)/(ALPHA**2*grid.g)
    for scale in LAMBDAS:
        co = np.cos(sqrt(scale)*m)
        standard = np.mean(np.exp(scale*half)*co)
        adjusted = np.mean(np.exp(scale*finite)*np.cos(sqrt(scale*c/KAPPA)*m))
        yield scale, (co.mean(), standard, adjusted)


def transform_square(shape, refinement):
    # On compact samples, negative times are stored using modular indices.
    rate = 2048*refinement
    count = (128*refinement)*rate
    j = np.arange(-rate//2, rate//2+1)
    v = np.zeros(count, dtype=complex)
    v[j % count] = window(j/rate, shape)/rate
    assert abs(rate*np.vdot(v, v).real-1) < 1e-12
    freq = fftshift(fftfreq(count, 1/rate))
    sq = abs(fftshift(fft(v)))**2
    assert abs(sq.sum()/(count/rate)-1) < 1e-12
    take = abs(freq) <= 300
    return CubicSpline(freq[take], sq[take], extrapolate=False)


def zero_target(omega, grid, squared, radius):
    # Sum |phi|^2 over ordinates near each grid frequency (units of mean gaps).
    x0 = grid.x[0]*grid.L/(2*pi)
    u = omega*grid.L/(2*pi)
    n = len(grid.x)
    step = grid.step
    m = int(radius/step)
    center = np.rint((u-x0)/step).astype(int)
    good = (center >= -m) & (center < n+m)
    shift = center[good]+2*m
    resid = x0+center[good]*step-u[good]
    # Sites receiving contributions are contained in [0, n+4m).
    out = np.zeros(n+4*m)
    for j in range(-m, m+1):
        out += np.bincount(shift+j, squared(resid+j*step), minlength=len(out))
    return out[2*m:2*m+n]


def sine_target(squared, scale, refinement):
    # Nyström evaluation on [-1/2,1/2], after factoring the sinc kernel.
    # The u integral uses a fine trapezoidal grid with two tail cutoffs.
    radius = 128*refinement
    spacing = 1/(6*refinement)
    u = np.arange(-radius*6*refinement, radius*6*refinement)*spacing
    d = -np.expm1(-scale*squared(u))
    assert d.min() > -1e-11
    t, weights = roots_legendre(72*refinement)
    fourier = np.sqrt(weights[:, None]/2)*np.exp(1j*pi*np.outer(t, u))
    mat = (fourier*(spacing*d)) @ fourier.conj().T
    fac = cholesky(np.eye(len(t))-mat, lower=True)
    return np.prod(fac.diagonal().real)**2

def prime_target(grid, shape):
    top = floor(grid.r**BAND)
    marked = np.zeros(top+1, dtype=bool)
    ordinary = np.zeros_like(grid.x)
    powers = np.zeros_like(grid.x)
    # Uniform integration on the support of w for a(s).
    t = np.arange(-2048, 2049)/4096
    weight = np.conj(window(t, shape))/4096
    for p in range(2, top+1):
        if marked[p]:
            continue
        marked[p*p::p] = True
        n = p
        while n <= top:
            a = window(t+log(n)/grid.L, shape) @ weight
            term = (2*log(p)/(sqrt(n)*grid.L)) * (a*np.exp(-1j*grid.x*log(n))).real
            if n == p:
                ordinary += term
            powers += term
            n *= p
    return 1-ordinary, np.log(grid.x/(2*pi))/grid.L-powers


def targets(omega, grids, dest):
    writer = csv.writer(dest, lineterminator="\n")
    writer.writerow(("R", "shape", "energy", "bins", "zero", "prime", "powers",
                     "sine", "zero_refinement", "sine_refinement", "max_pointwise"))
    ref = {}
    for shape in WINDOWS:
        sq1, sq2 = [transform_square(shape, f) for f in (1, 2)]
        sine = {s: (sine_target(sq1, s, 1), sine_target(sq2, s, 2)) for s in LAMBDAS}
        for grid in grids:
            ordinary, powers = prime_target(grid, shape)
            z1 = zero_target(omega, grid, sq1, 128)
            z = zero_target(omega, grid, sq2, 256)
            assert z.min() >= -1e-8
            for s in LAMBDAS:
                v, a, b, v1 = [np.exp(-s*field).mean() for field in
                               (z, ordinary, powers, z1)]
                d1, d = sine[s]
                ref[grid.r, shape, s] = v
                writer.writerow([grid.r, shape, s, len(z),
                                 *[f"{x:.10f}" for x in (v, a, b, d)],
                                 *[f"{x:.4e}" for x in
                                   (abs(v-v1), abs(d-d1), s*np.max(abs(z-powers)))]])
            dest.flush()
    return ref


def run(path, dest):
    omega = load(path)
    grids = [Grid(r) for r in HEIGHTS]
    reference = targets(omega, grids, dest)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("seed", "R", "shape", "energy", "bits", "unadjusted",
                     "asymptotic", "finite", "zero"))
    worst = 0.
    for grid in grids:
        correction = kernel_correction(grid)
        for seed in range(SEED, SEED+24):
            sites, bits, err = observe(omega, grid, seed)
            worst = max(worst, err)
            for label in WINDOWS:
                for energy, values in read(grid, sites, bits, label, correction, seed == SEED):
                    ref = reference[grid.r, label, energy]
                    writer.writerow([seed, grid.r, label, energy, len(bits),
                                     *[f"{v:.10f}" for v in (*values, ref)]])
            sys.stdout.flush()
        print("R", grid.r, "max scaled discrepancy", worst, file=sys.stderr)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zeros", type=Path)
    parser.add_argument("--targets", type=Path, required=True)
    args = parser.parse_args()
    with args.targets.open("w", newline="") as dest:
        run(args.zeros, dest)
