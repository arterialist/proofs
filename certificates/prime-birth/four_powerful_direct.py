#!/usr/bin/env python3
"""Compare the four-term lattice search with literal powerful numbers, up to 2^42."""
import argparse
from math import isqrt
import subprocess
import numpy as np


def direct(bits):
    bound = 1 << bits
    # A positive powerful integer is a square times a cube, with no
    # squarefree condition needed if duplicate representations are allowed.
    powers = []
    for v in range(1, 1 << (bits // 3 + 1)):
        if v**3 > bound + 1:
            break
        u = np.arange(1, isqrt((bound + 1) // v**3) + 1, dtype=np.int64)
        powers.append((u*u)*v**3)
    all_powers = np.concatenate(powers)
    del powers
    # For a lower middle n, n+1 is powerful and coprime to 3. For
    # an upper middle n, (n+1)/3 is powerful and coprime to 3.
    pure = all_powers[(all_powers % 3 != 0) & (all_powers % 2 == 1)]
    possible_n = np.concatenate([pure-1, 3*pure-1])
    possible_n.sort()
    result = set()
    for b in range(1, 1 << (bits // 6 + 1), 2):
        if b**6 > bound:
            break
        if b % 3 == 0 or any(b % i**2 == 0 for i in range(2, isqrt(b) + 1)):
            continue
        for t in (1, 2):
            u = np.arange(2 if t==1 else 1, isqrt(bound // (b**6*t)) + 1,
                          2 if t==1 else 1, dtype=np.int64)
            values = t*b**3 * u**2
            values = values[(values % 9 == 4) | (values % 9 == 5)]
            indices = np.searchsorted(possible_n, values)
            indices = np.minimum(indices, len(possible_n)-1)
            result.update((int(v), b*t) for v in values[values == possible_n[indices]])
    return result


def main():
    p = argparse.ArgumentParser()
    p.add_argument('search')
    p.add_argument('bits', nargs='?', type=int, default=42, choices=range(8, 47))
    args = p.parse_args()
    direct_hits = direct(args.bits)
    bmax = 2 << ((args.bits+5) // 6)
    amax = isqrt((4*bmax)//3)
    output = subprocess.check_output([args.search, '1', str(bmax), '1', str(amax),
                                      str(args.bits)], text=True)
    found = {(int(line.split()[1]), int(line.split()[2]))
             for line in output.splitlines() if line.startswith('hit ')}
    if direct_hits != found:
        raise RuntimeError(f'missing {direct_hits-found}, extra {found-direct_hits}')
    print(f'nb^3 <= 2^{args.bits}  matches {len(found)}  {sorted(found)}')


if __name__ == '__main__':
    main()
