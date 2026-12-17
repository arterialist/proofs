#!/usr/bin/env python3
"""Check a compiled lattice_measure program and the recorded profiles separately."""
from functools import lru_cache
from itertools import product
from math import gcd, prod
from pathlib import Path
import csv
import subprocess
import sys


@lru_cache(maxsize=None)
def diagonals(n, d):
    if d == 1:
        return [(n,)]
    return [(a, *lower) for a in range(1, n+1) if n % a == 0
            for lower in diagonals(n//a, d-1)]


def enumerate_hnf(n, d):
    total = 0
    for row in diagonals(n, d):
        ranges = [range(row[i]) for i in range(d) for _ in range(d-i-1)]
        total += sum(gcd(*row, *above) == 1 for above in product(*ranges))
    return total


@lru_cache(maxsize=None)
def count(n, d):
    # Count by diagonal tuples and subtract scaled primitive copies.
    all_subgroups = sum(prod(a**(d-i-1) for i, a in enumerate(seq))
                        for seq in diagonals(n, d))
    k = 2
    while k**d <= n:
        if n % k**d == 0:
            all_subgroups -= count(n//k**d, d)
        k += 1
    return all_subgroups


def direct(x, d):
    def smooth(z):
        return sum(count(n, d)*(x-z*n)**(d*d) for n in range(1, x//z+1))

    # Expand by subsets of the d+1 factors, never using power moments.
    return sum((-1)**sum(mask)*2**sum(i*m for i, m in enumerate(mask))*smooth(2**sum(mask))
               for mask in product((0, 1), repeat=d+1))


def run():
    records = subprocess.check_output([sys.argv[1], "small"], text=True).splitlines()
    assert len(records) == 400
    for fields in records:
        n, *a = map(int, fields.split(","))
        for d in (2, 3, 4):
            assert a[d-2] == count(n, d)
            if n <= 24:
                assert a[d-2] == enumerate_hnf(n, d)
    print("1200 diagonal counts, including 72 direct HNF counts, agree")
    table = Path(__file__).with_name("lattice_profiles.csv")
    hits = 0
    with table.open() as f:
        for row in csv.DictReader(f):
            d, n = int(row["dimension"]), int(row["index"])
            if n <= 400:
                assert int(row["integer"]) == direct(n, d)
                hits += 1
    print("direct integer readings checked", hits)


if __name__ == "__main__":
    run()
