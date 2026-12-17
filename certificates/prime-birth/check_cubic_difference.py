#!/usr/bin/env python3
"""Check the difference law, the free-orbit prime criterion and runtime."""
from argparse import ArgumentParser
from math import isqrt
from statistics import median
from time import perf_counter

from cubic_supercells import TYPES, PARENTS, profile


def triple_counts(limit):
    # Count ordered triples by adding divisors of every possible product.
    two = [0]*(limit+1)
    three = [0]*(limit+1)
    primitive = [0]*(limit+1)
    for n in range(1, limit+1):
        for m in range(n, limit+1, n):
            two[m] += 1
            three[m] += two[n]
    # Strip common scales in increasing order. This is a separate check of
    # the local factor recurrence used to exclude enlarged cells.
    primitive[:] = three
    q = 2
    while q**3 <= limit:
        q += 1
    for n in range(1, limit+1):
        for d in range(2, q):
            m = n*d**3
            if m > limit:
                break
            primitive[m] -= primitive[n]
    return three, primitive


def delta(l, m, t, cubes):
    if l == 0:
        return {k: 0 for k in TYPES}
    is_cube = int(l == 1 and m in cubes)
    d = (t[m]-is_cube)//3 if l == 1 else (2-l)*t[m]
    result = {k: 0 for k in TYPES}
    result.update(C1=-d, C2_edge=3*d, D2_face=d, D2_mixed=-3*d-is_cube,
                  D3=is_cube, D4=is_cube, O=-is_cube)
    return result


def check(limit):
    t, prim = triple_counts(limit)
    cubes = set()
    d = 1
    while d**3 <= limit:
        cubes.add(d**3)
        d += 1
    for n in range(1, limit+1):
        m, l = n, 0
        while m % 2 == 0:
            l += 1
            m //= 2
        f, b = [profile(p, n)[1] for p in ("fcc", "bcc")]
        difference = {k: f[k]-b[k] for k in TYPES}
        assert difference == delta(l, m, t, cubes)
        assert sum(difference.values()) == 0
        if l == 1:
            prime = m > 1 and all(m % j for j in range(2, isqrt(m)+1))
            assert (b["C1"]-f["C1"] == 1) == prime
            f0, b0 = [profile(p, n, True)[1] for p in ("fcc", "bcc")]
            assert 3*(b0["C1"]-f0["C1"]) == prim[m]-int(m == 1)
            assert (b0["C1"]-f0["C1"] == 1) == prime
    print("checked full difference through", limit, "and both prime tests at", (limit+2)//4,
          "doubled odd indices")


def benchmark():
    for n in (64, 1000, 10**6, 10**9, 10**12, 2**42*3**8*5**4):
        # Includes factoring by elementary trial division. These test inputs
        # have small factors. Timings make no claim about general inputs.
        import cubic_supercells as c
        times = []
        for _ in range(31):
            c.local_pair.cache_clear()
            c.powers.cache_clear()
            start = perf_counter()
            all_profiles = [profile(p, n) for p in PARENTS]
            times.append(1e6*(perf_counter()-start))
        print(n, "raw", all_profiles[0][0], "sc, fcc, bcc classes",
              *[sum(x.values()) for _, x in all_profiles], "median us", round(median(times), 1))


def run():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=10000)
    args = parser.parse_args()
    if args.through < 1:
        parser.error("choose a positive upper limit")
    check(args.through)
    benchmark()


if __name__ == "__main__":
    run()
