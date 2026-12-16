#!/usr/bin/env python3
"""Read blocks of the prime-power staircase through 1,024 from zeta zeros.

Requires Python 3.10+, python-flint 0.9.0 and zeros_to_clock.py. The logged
readings are decimal strings. The search sees only these strings, and does
not know in advance how many primes there are. Run without -O.
"""

import argparse
import csv
from pathlib import Path

from flint import arb, ctx
from zeros_to_clock import (N, HEIGHT, load, quantize, verify_frequencies,
                            check_gains)


def spectral_filter(raw):
    """Enclose a smoothed derivative, using ordinates rounded to seven places."""
    m = 14
    h = arb(1)/2050
    t_max = arb(N+1).log()
    assert h < (arb(N+1)/(arb(N)+arb(1)/2)).log()
    assert h*HEIGHT/m > arb("2.61")
    assert arb("2.61").sinc() < arb(1)/4
    assert arb.pi() > 3
    mass = 2 + arb.const_euler() - (4*arb.pi()).log()
    eps = arb("5.4e-8")
    pairs = []
    total, inverse, discard = arb(0), arb(0), arb(0)
    for y in quantize(raw, 7):
        assert y-eps > 14
        mass -= 2/(arb(1)/4+(y+eps)**2)
        k = 2*(y*h/m).sinc()**m/y
        total += k
        inverse += 2/(y-eps)
        if k < arb("1e-14"):
            discard += k
        else:
            pairs.append((y, k))
    assert 0 < mass < arb("0.00004413")
    # Use 13 sinc factors bounded by 1/4 and one by m/(y*h).
    tail = mass*(1+arb(1)/(4*HEIGHT**2))*(m/h)/4**(m-1)
    smooth = 40*h*h/(6*m)
    pert = eps*(inverse*h+total*(t_max+arb(1)/14))
    err = (tail + pert + discard + smooth).upper()
    assert err < arb("0.0000038")
    print("Terms, tail, smoothing, ordinate error, discarded",
          len(pairs), tail, smooth, pert, discard)
    print("Maximum error before rounding the reading:", err)
    return pairs


def background(n):
    """B' at log(n+1/2). The final radius covers its series tail."""
    x = arb(n)+arb(1)/2
    v = 2*x.sqrt()+((arb(1)/4).digamma()-arb.pi().log())/2
    for j in range(1, 32):
        v += 2/(x.sqrt()*x**(2*j)*(4*j+1))
    return x.log(), v+arb(0, "1e-24")


def read(n, pairs, digits):
    t, v = background(n)
    v -= sum((k*(y*t).sin() for y, k in pairs), arb(0))
    assert v.rad() < arb("1e-15")
    unit = 10**digits
    q = (unit*v+arb(1)/2).floor().unique_fmpz()
    assert q is not None and q > 0
    return f"{int(q)//unit}.{int(q)%unit:0{digits}d}"


def initial_blocks(first, last, weights, eps):
    """Greedily extend blocks as long as all counts stay separated.

    Bound sums of r elements by the r smallest and r largest weights.
    Excluding some positions or shortening the block preserves the gaps.
    """
    start = first
    while start <= last:
        full = []
        for stop in range(start, last+1):
            candidate = sorted(full + [weights[stop]])
            low, high = arb(0), arb(0)
            for v, u in zip(candidate, reversed(candidate)):
                low += v
                if not low-high > 4*eps:
                    break
                high += u
            else:
                full = candidate
                continue
            break
        assert full
        yield start, start+len(full)-1
        start += len(full)


def classify(positions, weights, mass, eps):
    """Find the count and, if possible, the single position or a safe cut."""
    ordered = sorted(weights[n] for n in positions)
    candidates = []
    low, high = arb(0), arb(0)
    for r in range(len(ordered)+1):
        if not (mass+2*eps < low or mass-2*eps > high):
            candidates.append(r)
        if r < len(ordered):
            low += ordered[r]
            high += ordered[-r-1]
    assert len(candidates) == 1
    r = candidates[0]
    if not r:
        return r, None
    if r == 1:
        options = [n for n in positions if not abs(weights[n]-mass) > 2*eps]
        assert len(options) == 1
        return r, options[0]
    # Arithmetic comparisons below use the actual rounded reading. If a
    # weight straddles its estimated mean, assign it to the second side.
    mean = mass/r
    increasing = weights[positions[0]] < weights[positions[-1]]
    side = [n for n in positions if (weights[n] < mean if increasing
                                     else weights[n] > mean)]
    assert 0 < len(side) < len(positions) and side == positions[:len(side)]
    return r, side[-1]


def stage_echoes(primes, lo, hi):
    echo = {}
    for p in primes:
        q = p*p
        while q <= hi:
            if lo <= q:
                assert q not in echo
                echo[q] = p
            q *= p
    return echo


def recover(measure):
    # The guaranteed gap between possible positions exceeds four error
    # radii. We allow more error than the five-place instrument incurs.
    eps = arb("0.000017")
    found, echoes, blocks, log = [], {}, [], []
    weights = {n: arb(n).log()/arb(n).sqrt() for n in range(2, N+1)}
    stored = {1: arb(0)}
    for lo, hi in ((2, 3), (4, 7), (8, 63), (64, N)):
        assert hi < lo**2
        for n in range(lo+1, hi+1):
            gap = weights[n]-weights[n-1]
            assert (gap if hi <= 7 else -gap) > 4*eps
        powers = stage_echoes(found, lo, hi)
        echoes.update(powers)
        sums = {lo-1: arb(0)}
        for n in range(lo, hi+1):
            sums[n] = sums[n-1]
            if n in powers:
                sums[n] += arb(powers[n]).log()/arb(n).sqrt()

        def ask(index, left, right, role):
            assert index not in stored
            result = measure(index)
            stored[index] = arb(result)
            log.append((index, result, left, right, role))

        def visit(left, right):
            total = stored[right]-stored[left-1]-sums[right]+sums[left-1]
            slots = [n for n in range(left, right+1) if n not in powers]
            r, location = classify(slots, weights, total, eps)
            if r == 1:
                found.append(location)
            elif r > 1:
                ask(location, left, right, "split")
                a = visit(left, location)
                b = visit(location+1, right)
                assert a and b and a+b == r
            return r

        for left, right in initial_blocks(lo, hi, weights, eps):
            ask(right, left, right, "block")
            blocks.append((left, right, visit(left, right)))
    empty = sum(r == 0 for _, _, r in blocks)
    assert len(log) == len(found)+empty
    assert found == sorted(set(found))
    assert not set(echoes).intersection(found)
    return log, found, echoes, blocks


def check(log, found, echoes):
    # The first direct check of ordinary integer arithmetic is here.
    hits = dict(echoes)
    hits.update({n: n for n in found})
    gains = [hits.get(i, 1) for i in range(2, N+1)]
    check_gains(gains)
    running = {1: arb(0)}
    for i, g in enumerate(gains, 2):
        running[i] = running[i-1]+arb(g).log()/arb(i).sqrt()
    max_err = max(abs(running[i]-arb(s)).upper() for i, s, *_ in log)
    assert max_err < arb("0.0000088")
    print("Maximum observed error after rounding:", max_err)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zeros", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--verify-zeros", action="store_true")
    args = parser.parse_args()
    ctx.prec = 96
    raw = load(args.zeros)
    if args.verify_zeros:
        verify_frequencies(raw)
    pairs = spectral_filter(raw)
    result = recover(lambda n: read(n, pairs, 5))
    log, found, echoes, blocks = result
    print("Initial blocks", len(blocks), blocks)
    print("Readings, new directions, repeats:", len(log), len(found), len(echoes))
    check(log, found, echoes)
    with args.out.open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(("prefix", "reading", "left", "right", "role"))
        writer.writerows(log)
    with args.out.open() as f:
        rows = list(csv.DictReader(f))
    ledger = {int(r["prefix"]): r["reading"] for r in rows}
    assert recover(ledger.pop) == result and not ledger
    print("The rounded readings alone reproduce the search.")


if __name__ == "__main__":
    main()
