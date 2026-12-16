"""Recover the gain in the remainder clock from 100,000 zeta frequencies.

Python 3.10+, python-flint 0.9.0. Uses Arb balls with directed enclosures.
Takes Andrew Odlyzko's zeros1.gz. No network, no precomputed prime table.
The code checking by gcd runs only after reconstruction.
"""

import argparse
import csv
from gzip import decompress
from hashlib import sha256
from math import comb, factorial, gcd
from pathlib import Path
from time import perf_counter

from flint import acb, arb, ctx


N = 1024
HEIGHT = 74921
M = 26
ODLYZKO = "0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0"


def load(path):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != ODLYZKO:
        raise ValueError("Expected zeros1.gz from the cited table")
    zeros = decompress(raw).decode("ascii").split()
    assert len(zeros) == 100000
    return [arb(v) for v in zeros]


def verify_frequencies(zeros):
    """Disjoint sign changes and a separate count at the upper endpoint."""
    assert arb(HEIGHT).zeta_nzeros() == len(zeros)
    zero_mass = 2 + arb.const_euler() - (4*arb.pi()).log()
    assert zero_mass * (1 + arb(1)/784) < arb("0.047")
    logpi = arb.pi().log()
    eps = arb("4e-9")

    def hardy(y):
        s = acb(arb(1)/2, y)
        theta = (s/2).lgamma().imag-y*logpi/2
        value = acb(0, theta).exp()*s.zeta()
        assert value.imag.contains(0)
        return value.real

    prev = arb(14)
    begin = perf_counter()
    for i, y in enumerate(zeros, 1):
        left, right = y-eps, y+eps
        assert left > prev and right < HEIGHT
        x, z = hardy(left), hardy(right)
        assert x*z < 0, (i, y, x, z)
        prev = right
        if i % 20000 == 0:
            print("Opposite signs", i, "seconds", round(perf_counter()-begin, 1), flush=True)
    print("All positive ordinates through", HEIGHT, "isolated within 4e-9")


def quantize(zeros, digits):
    step = 10**digits
    # The table prints nine decimal places. First restore those decimal
    # integers exactly, then use nearest-even rounding on integer ratios.
    out = []
    for z in zeros:
        q = (z*10**9).unique_fmpz()
        assert q is not None
        unit = 10**(9-digits)
        n, rem = divmod(int(q), unit)
        n += 2*rem > unit or (2*rem == unit and n % 2 == 1)
        out.append(arb(n)/step)
    return out


def constants(zeros, digits):
    h = arb(1)/(N+1)
    m = M
    q = sum((-1)**j*comb(m, j)*(m//2-j)**(m-1) for j in range(m//2+1))
    peak = arb(q)*m/(2*h*factorial(m-1))
    tail = arb("0.047")*HEIGHT**2*(m/(h*HEIGHT))**m
    smooth = 10*h*h/(3*m)
    eps = arb("4e-9")+arb(1)/(2*10**digits)
    total, discard = arb(0), arb(0)
    pairs = []
    for y in quantize(zeros, digits):
        v = 2*(y*h/m).sinc()**m
        total += v
        if v < arb("2e-10"):
            discard += v
        else:
            pairs.append((y, v))
    rounding = eps*(2*len(zeros)*h + total*arb(N).log())
    residual = (tail+smooth+rounding+discard).upper()
    radius = (arb(N).sqrt()*residual/peak).upper()
    print("Places, terms, total weight", digits, len(pairs), total)
    print("Upper bound on error in the log gain", radius)
    return pairs, peak, residual, radius


def signal(n, terms, peak):
    t = arb(n).log()
    spectrum = sum((weight*(y*t).cos() for y, weight in terms), arb(0))
    # sqrt(n) times the smooth second derivative at log(n).
    center = (arb(n)-arb(1)/(n*n-1)-arb(n).sqrt()*spectrum)/peak
    assert center.rad() < arb("1e-15")
    return center


def read_damaged(zeros):
    # Work in increasing n, so a power of a previously seen prime
    # already has a label. No trial division by earlier primes.
    terms, peak, residual, _ = constants(zeros, 3)
    missing = 152
    assert (residual+2*missing)*arb(N).sqrt()/peak < arb("3.46")
    terms = terms[missing:]
    echoes = {}
    output = []
    for n in range(2, N+1):
        center = signal(n, terms, peak)
        bound = (arb(n).sqrt()*(residual+2*missing)/peak).upper()
        threshold = arb(n).log()/2
        assert bound + arb("1e-12") < threshold
        if n in echoes:
            gain = echoes[n]
        elif center > threshold:
            gain = n
            echo = n*n
            while echo <= N:
                assert echo not in echoes
                echoes[echo] = n
                echo *= n
        else:
            assert center < threshold
            gain = 1
        assert (center + arb(0, bound)).contains(arb(gain).log())
        output.append((gain, float(center.mid())))
    print("Reconstructed with", missing, "lowest frequencies removed and 3 places")
    return output


def reconstruct(zeros):
    # This first bound is deliberately for much coarser observations.
    # The uniform error alone suffices for a threshold at log(2)/2.
    assert constants(zeros, 4)[3] < arb("0.075")
    terms, peak, _, max_error = constants(zeros, 7)
    assert max_error < arb("0.0001")
    begin = perf_counter()
    result = []
    for n in range(2, N+1):
        center = signal(n, terms, peak)
        computed = center + arb(0, max_error)
        power = computed.exp().unique_fmpz()
        assert power is not None, (n, computed)
        result.append((int(power), float(center.mid())))
        if n % 128 == 0:
            print("Reconstructed through", n, "seconds", round(perf_counter()-begin, 1),
                  flush=True)
    return result


def check_gains(gains):
    l = 1
    changes = []
    for n, gain in enumerate(gains, 2):
        new = l * (n//gcd(n, l))
        assert new == gain*l
        l = new
        if gain > 1:
            changes.append((n, gain))
    print("Checked steps, nontrivial gains, new primes, later powers",
          len(gains), len(changes), sum(n == p for n, p in changes),
          sum(n != p for n, p in changes))
    print("First 16 changes", changes[:16])
    print("Last 8 changes", changes[-8:])
    print("Final lcm in bits", l.bit_length())


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path)
    parser.add_argument("--trust-table", action="store_true",
                        help="skip independent isolation and assume the stated accuracy")
    parser.add_argument("--csv", type=Path, help="write a short table for plotting")
    args = parser.parse_args()
    ctx.prec = 96
    heights = load(args.table)
    if not args.trust_table:
        verify_frequencies(heights)
    full = reconstruct(heights)
    damaged = read_damaged(heights)
    assert [v[0] for v in full] == [v[0] for v in damaged]
    check_gains([v[0] for v in full])
    if args.csv:
        with args.csv.open("w", newline="") as f:
            table = csv.writer(f, lineterminator="\n")
            table.writerow(["n", "gain", "log_gain_7_places", "log_gain_3_places_drop_152"])
            for n, ((gain, x), (_, y)) in enumerate(zip(full, damaged), 2):
                table.writerow([n, gain, f"{x:.10f}", f"{y:.10f}"])
