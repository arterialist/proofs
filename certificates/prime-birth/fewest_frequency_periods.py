"""Minimum periods for the same frequency space at degree pi(N)-1.

This checks integer designs, all alternative subsets through N=16, and
the optional requirement of the optimal repeat with one bad channel.
"""

from itertools import combinations
from math import isqrt, lcm
from phase_periods import compressed_design, prime_clocks, repeat


def requirements(n):
    if n < 3:
        raise ValueError("Need n>=3 so the target degree is positive.")
    primary = prime_clocks(n)
    q = min(primary.values())
    assert primary[q] == q and q > isqrt(n)
    t = n//q
    assert (t+1)**3 > n or n == 9
    small = sorted(prime_clocks(t).values(), reverse=True)
    gap = []
    for p in primary:
        if p >= q:
            break
        u = p
        while u < q:
            if u > t:
                gap.append((p, u))
            u *= p
    products = sorted({u*v for (p, u), (s, v) in combinations(gap, 2)
                       if p != s and u*v <= n}, reverse=True)
    # A period that covers a larger product also covers its divisors.
    maximal = []
    for a in products:
        if all(b % a for b in maximal):
            maximal.append(a)
    if n == 9:
        assert maximal == [6]
    return primary, small, maximal


def design(n, keep_primary=False, faults=0):
    primary, small, gaps = requirements(n)
    carriers = sorted(primary.values())
    q = carriers[0]
    periods = set(carriers) | set(gaps)
    used = 0
    for u in small:
        if not keep_primary and used < len(carriers) and u*carriers[used] <= n:
            c = carriers[used]
            periods.remove(c)
            used += 1
        else:
            c = q
        periods.add(u*c)
    assert len(periods) == len(primary)+len(small)+len(gaps)-used
    if faults:
        big = [p for p in primary if p > n//2]
        if 2*faults >= len(primary) or 2*faults > len(big):
            raise ValueError("Need enough large primes.")
        h = big[-2*faults]
        if 2*h*h < n*n:
            raise ValueError("Outside the sparse-fault criterion.")
        backup = [p for p, m in primary.items() if p < m and m > h and
                  not any(d != m and d % p == 0 for d in periods)]
        assert len(backup) <= 1 and all(p > n//q for p in backup)
        periods.update(backup)
    assert all(1 < d <= n for d in periods)
    return tuple(sorted(periods))


def direct(n):
    """Check every period subset by its accessible Fourier orders.

    Only lcm and divisibility are used, with no test of gaps or matching.
    Period 1 can always be removed at positive degree.
    """
    periods = list(range(2, n+1))
    count = 1 << len(periods)
    lcms = [1]*count
    sizes = [mask.bit_count() for mask in range(count)]
    for mask in range(1, count):
        bit = mask & -mask
        lcms[mask] = lcm(lcms[mask-bit], periods[bit.bit_length()-1])
    orders = sorted(set(lcms))
    covers = {m: sum(1 << j for j, d in enumerate(orders) if m % d == 0)
              for m in orders}
    q = prime_clocks(n)
    must = sum(1 << (d-2) for d in q.values())
    h = len(q)
    exclusive = sum(p > n//2 for p in q)
    curve = []
    for r in range(1, h+1):
        hits = [covers[m] if size <= r else 0 for m, size in zip(lcms, sizes)]
        # Subset sums, with union as the operation.
        for i in range(len(periods)):
            b = 1 << i
            for mask in range(count):
                if mask & b:
                    hits[mask] |= hits[mask-b]
        ok = [s for s, v in enumerate(hits) if v == hits[-1]]
        curve.append(min(sizes[s] for s in ok))
        if r == h-1:
            for keep in (False, True):
                val = min(sizes[s] for s in ok if not keep or s & must == must)
                candidate = design(n, keep_primary=keep)
                assert len(candidate) == val
                assert sum(1 << (d-2) for d in candidate) in ok
            if exclusive >= 2 and 2*list(q)[-2]**2 >= n*n:
                target = compressed_design(n, 1)[1]
                joint = design(n, faults=1)
                assert repeat(joint, 1) == target
                # Only smaller candidates could disprove minimality.
                for s in ok:
                    if 2 < sizes[s] < len(joint):
                        bank = [d for i, d in enumerate(periods) if s >> i & 1]
                        assert repeat(bank, 1) < target
        if r <= exclusive+1:
            assert curve[-1] == (n+1)//2
    assert curve == sorted(curve, reverse=True) and curve[-1] == h
    return curve


def audit():
    # Check the two elementary size facts in the finite range preceding
    # the proof by Bertrand's postulate.
    for n in range(3, 64):
        requirements(n)
    for n in range(3, 17):
        print(n, "minimum channels by degree", *direct(n))
    print("N primary small gap | retained movable | joint")
    for n in (14, 24, 25, 30, 49, 100, 121, 256, 1000, 10000, 100000):
        primary, small, gaps = requirements(n)
        fixed, free = design(n, True), design(n)
        joint = design(n, faults=1)
        if n <= 1000:
            assert repeat(joint, 1) == compressed_design(n, 1)[1]
        print(n, len(primary), len(small), len(gaps),
              "|", len(fixed), len(free), "|", len(joint))
        if n in (14, 1000):
            assert free == joint
            print("replace", sorted(set(primary.values())-set(free)))
            print("with", sorted(set(free)-set(primary.values())))
        if n == 1000:
            assert (len(fixed), len(free), len(joint)) == (180, 172, 172)


if __name__ == "__main__":
    audit()
