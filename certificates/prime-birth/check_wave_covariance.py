"""Independent high-precision spot checks of the simulated covariances.

Requires mpmath in addition to the packages of wave_next_range.py.
"""
import mpmath as mp
from scipy import fft

from wave_next_range import SCALES, corrected_spectrum
from wave_resolution import FINE


def background(t):
    if not t:
        return mp.mpf(0)
    q = mp.mpf(1)/4
    return (4*mp.expm1(t/2) + 4*mp.expm1(-t/2)
            + t/2*(mp.digamma(q)-mp.log(mp.pi))
            + (mp.zeta(2, q)-mp.exp(-t/2)*mp.lerchphi(mp.exp(-2*t), 2, q))/4)


def check(j):
    h = mp.mpf(2)**-j
    step = h/(1<<FINE)
    logscale = -mp.log(h)
    row = fft.irfft(corrected_spectrum(j)**2)
    errors = []
    for k in (0, 1, 2, 7, 1024, 111111, (64<<FINE)-1):
        target = (background(abs(k-1)*step) + background((k+1)*step)
                  - 2*background(k*step))/(step*logscale)
        errors.append(abs(float(target)-row[k]))
    v = 2*background(h)/h/logscale
    print("Max error, unit variance, Fourier bound", max(errors), float(v),
          float(3*h*v/(8*logscale)))
    assert max(errors) < 5e-14


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    mp.mp.dps = 55
    for j in SCALES:
        check(j)
