#!/usr/bin/env python3
"""Sample the reconstructed and original Chebyshev errors for a selected list.

python3 certificates/prime-birth/sparse_prime_reconstruction.py --bits 28 --alpha .9
Uses the unguarded rule in prime_power_shadow.py. No zeta zero data.
Optional --csv writes evenly spaced log-time samples for plotting.
"""
import argparse
from math import log, sqrt
import csv
import numpy as np
from numba import njit
from prime_power_shadow import scan, powers, sieve


@njit
def compare(isprime, events, selected, kappa, cutoffs):
    n = len(isprime)-1
    rows = np.zeros((len(cutoffs), 4))
    last = j = full = count = 0
    exact = recovered = c_exact = c_recovered = 0.
    maxnorm = 0.
    maxn = 0
    for m in range(2, n + 1):
        p = 0
        if isprime[m]:
            p = m
            full += 1
            count += int(selected[p])
        elif j < len(events) and events[j, 0] == m:
            p = events[j, 1]
            j += 1
        if p:
            v = log(p)
            y = v - c_exact
            t = exact+y
            c_exact = (t-exact)-y
            exact = t
            if selected[p]:
                y = (m**kappa)*v - c_recovered
                t = recovered+y
                c_recovered = (t-recovered)-y
                recovered = t
        if 2*m > n and (p or m == n//2+1):
            # Between events the absolute numerator is constant.
            cur = abs(recovered-exact)/sqrt(m)
            if cur > maxnorm:
                maxnorm, maxn = cur, m
        if last < len(cutoffs) and m == cutoffs[last]:
            rows[last, 0] = m
            rows[last, 1] = (exact-m)/sqrt(m)
            rows[last, 2] = (recovered-m)/sqrt(m)
            rows[last, 3] = (recovered-exact)/sqrt(m)
            last += 1
    assert last == len(cutoffs)
    return rows, full, count, maxnorm, maxn


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bits', type=int, default=23, choices=range(13, 31))
    parser.add_argument('--alpha', type=float, default=.9)
    parser.add_argument('--csv')
    args = parser.parse_args()
    if not .5 < args.alpha < 1.:
        parser.error("alpha must lie strictly between one half and one")
    kappa = 1-args.alpha
    n = 1 << args.bits
    isprime = sieve(n)
    ev = np.array(powers(isprime))
    selected, stats = scan(isprime, ev, kappa, args.bits, 25/24, False)
    points = np.unique(np.rint(np.geomspace(1024, n, (args.bits-10)*1024+1)).astype(np.int64))
    rows, full, count, error, maxn = compare(isprime, ev, selected, kappa, points)
    assert count == int(stats[-1, 4])
    assert abs(rows[-1, 1]*sqrt(n)-stats[-1, 7]) < 0.01
    assert abs(rows[-1, 2]*sqrt(n)-stats[-1, 8]) < 0.01
    # Independent log of the LCM for the reference prefix.
    from math import lcm
    value, expected = 1, {}
    for m in range(1, 8193):
        value = lcm(value, m)
        expected[m] = (log(value)-m)/sqrt(m)
    for x, orig, repro, delta in rows:
        if x > 8192:
            break
        assert abs(orig-expected[int(x)]) < 1.e-11
    print(f"alpha {args.alpha}, n {n:,}, chosen {count:,} / {full:,} = {count/full:.6%}")
    print(f"largest normalized discrepancy on ({n//2:,}, {n:,}] = {error:.9f} at {maxn:,}")
    print(f"terminal normalized errors {rows[-1,1]:+.9f} {rows[-1,2]:+.9f}")
    print(f"nearest threshold in floating-point scan {stats[-1,9]:.3g}")
    if args.csv:
        with open(args.csv, "w", newline="") as out:
            writer = csv.writer(out)
            writer.writerow(['n', 'original', 'from_selected', 'difference'])
            writer.writerows((int(m), *values) for m,*values in rows)


if __name__ == '__main__':
    main()
