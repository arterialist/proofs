"""Small exact decoder for periodic measurements with errors and outliers.

Measurements and their uncertainty are in tick units. Periods are positive
integers. The decoder uses fractions. Give rational data as integers,
Fraction instances or decimal strings. The subset search is designed for
small arrays and few faulty readings.
"""
from fractions import Fraction
from itertools import combinations, product
from math import ceil, floor, gcd, isqrt, lcm, prod


def primes_through(n):
    marks = bytearray(b"\1") * (n + 1)
    for p in range(2, isqrt(n) + 1):
        if marks[p]:
            marks[p*p::p] = bytes((n - p*p)//p + 1)
    return [p for p in range(2, n + 1) if marks[p]]


def prime_clocks(n):
    """One clock at the highest power of each prime through n."""
    result = {}
    for p in primes_through(n):
        m = p
        while m*p <= n:
            m *= p
        result[p] = m
    return result


def compressed_design(n, faults):
    """Sufficient design and ideal repeat for the sparse-fault theorem."""
    if n < 4 or faults < 0:
        raise ValueError("need n >= 4 and nonnegative fault count")
    q = prime_clocks(n)
    top = [p for p in q if p > n//2]
    r = 2 * faults
    if r > len(top):
        raise ValueError("outside the sparse-fault theorem")
    if not r:
        return tuple(sorted(q.values())), prod(q.values())
    threshold = top[-r]
    backup = [p for p, m in q.items() if p < m and m > threshold]
    return tuple(sorted(list(q.values()) + backup)), prod(q.values()) // prod(top[-r:])


def validate(periods, faults):
    if not isinstance(faults, int) or faults < 0 or 2*faults >= len(periods):
        raise ValueError("need a strict majority of good readings")
    if any(not isinstance(p, int) or p <= 0 for p in periods):
        raise ValueError("periods must be positive integers")


def repeat(periods, faults):
    """Smallest repeat of a possible common set of healthy readings."""
    validate(periods, faults)
    return min(lcm(*s) for s in combinations(periods, len(periods) - 2*faults))


def combine(a, m, b, n):
    """Intersect two integer progressions, allowing noncoprime periods."""
    common = gcd(m, n)
    if (a-b) % common:
        return None
    step = n // common
    j = ((b-a)//common * pow(m//common, -1, step)) % step if step > 1 else 0
    return a + j*m, m*step


def from_subset(periods, y, good, radius, lower, upper):
    """Extremes of the continuous delays fitting a fixed subset."""
    anchor = y[good[0]]
    a, m = 0, periods[good[0]]
    lo, hi = -radius, radius
    for i in good[1:]:
        diff = y[i] - anchor
        k = round(diff)
        lo = max(lo, diff-k-radius)
        hi = min(hi, diff-k+radius)
        if lo > hi:
            return None
        result = combine(a, m, k, periods[i])
        if result is None:
            return None
        a, m = result
    center = anchor + a
    first = ceil((lower - center - hi)/m)
    last = floor((upper - center - lo)/m)
    if first > last:
        return None
    return max(lower, center + first*m + lo), min(upper, center + last*m + hi)


def feasible_extremes(periods, readings, radius, faults, lower, upper):
    """Return (min, max) feasible delay, or None if the model is rejected.

    The feasible set need not be an interval. When its diameter is at most
    2 * radius the midpoint is within radius of every feasible value.
    """
    validate(periods, faults)
    if len(periods) != len(readings):
        raise ValueError("one reading per period is required")
    radius, lower, upper = map(Fraction, (radius, lower, upper))
    if radius < 0 or 4*radius >= 1 or lower > upper:
        raise ValueError("need 0 <= radius < 1/4 and ordered endpoints")
    y = list(map(Fraction, readings))
    lo, hi = None, None
    for good in combinations(range(len(periods)), len(periods) - faults):
        result = from_subset(periods, y, good, radius, lower, upper)
        if result is not None:
            a, b = result
            lo = a if lo is None else min(lo, a)
            hi = b if hi is None else max(hi, b)
    return None if lo is None else (lo, hi)


def alias_witness(periods, faults, radius):
    """Two far apart truths and common readings at the first ambiguity."""
    validate(periods, faults)
    radius = Fraction(radius)
    if radius < 0 or 4*radius >= 1:
        raise ValueError("need 0 <= radius < 1/4")
    n = len(periods)
    d, good = min((lcm(*(periods[i] for i in s)), s)
                  for s in combinations(range(n), n - 2*faults))
    end = d - 2*radius
    rest = sorted(set(range(n)) - set(good))
    y = [(-radius if i in good else end if i in rest[:faults] else 0) % m
         for i, m in enumerate(periods)]
    return 0, end, y


def brute_grid(periods, y, r, t, lower, upper):
    """Independent check on an integer subgrid containing all endpoints."""
    units = lcm(*(Fraction(v).denominator for v in [*y, r, lower, upper]))
    hits = []
    limits = [m*units for m in periods]
    z = [int(units*b) for b in y]
    allowed = int(units*r)
    for k in range(int(lower*units), int(upper*units)+1):
        if sum(min((k-b) % m, (b-k) % m) > allowed
               for b, m in zip(z, limits)) <= t:
            hits.append(k)
    return None if not hits else (Fraction(hits[0], units), Fraction(hits[-1], units))


def verify():
    count = 0
    for p in ((2, 3, 4, 6), (2, 2, 5, 9)):
        for readings in product(range(6), repeat=4):
            y = [Fraction(i, 5) + (-1)**i*(v-2) for i, v in enumerate(readings)]
            for t in (0, 1):
                for r in (Fraction(0), Fraction(1, 5)):
                    a = feasible_extremes(p, y, r, t, -3, 6)
                    assert a == brute_grid(p, y, r, t, -3, 6)
                    if a is not None and 9 < repeat(p, t) - 2*r:
                        assert a[1] - a[0] <= 2*r
                    count += 1
    print("Continuous extrema versus complete endpoint grids:", count)
    trials = 0
    for n in range(4, 41):
        for t in range(3):
            if 2*t > sum(p > n//2 for p in primes_through(n)):
                continue
            small, d = compressed_design(n, t)
            assert repeat(small, t) == d == repeat(tuple(range(1, n+1)), t)
            left, right, y = alias_witness(small, t, "0.2")
            assert feasible_extremes(small, y, "0.2", t, left, right) == (left, right)
            trials += 1
    print("Full versus compressed designs and endpoint witnesses:", trials)
    for n, t in [(12, 1), (14, 1), (20, 1), (24, 1), (24, 2), (49, 1)]:
        small, d = compressed_design(n, t)
        print(f"N={n}  t={t}  {small}  repeat={d:,}")
    bank, limit = compressed_design(14, 1)
    # Independently compare all subsets of the original 14 integer periods.
    best = [0]*15
    winners = [0]*15
    for size in range(3, 15):
        for clocks in combinations(range(1, 15), size):
            d = repeat(clocks, 1)
            best[size] = max(best[size], d)
            winners[size] += d == limit
    assert best[5] < limit == best[6] == best[14]
    print("N=14, best repeats with 3 to 14 distinct readings:", best[3:])
    print("Designs attaining the full repeat:", winners[3:])
    print("Six largest periods:", repeat((9, 10, 11, 12, 13, 14), 1))
    print("First possible ambiguity:", alias_witness(bank, 1, "0.2"))
    # Every possible bad location and endpoint sign combination.
    trials = 0
    for true in (Fraction(0), Fraction(1, 99), Fraction(17061, 10), Fraction(2519)):
        for signs in product((-1, 1), repeat=5):
            for bad in range(6):
                errors = [Fraction(s, 5) for s in signs]
                errors.insert(bad, Fraction(bank[bad], 2))
                y = [(true + err) % m for err, m in zip(errors, bank)]
                a, b = feasible_extremes(bank, y, "0.2", 1, 0, 2519)
                assert a <= true <= b and b-a <= Fraction(2, 5)
                trials += 1
    print("Half-period fault and endpoint perturbations:", trials)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required for tests")
    verify()
