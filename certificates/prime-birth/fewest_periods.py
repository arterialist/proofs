"""Exact minimum designs under the large-prime condition of Theorem 2.

This is a small bin-packing search for illustrations, not an estimator or
a claim about the cost of a particular instrument.
"""
from itertools import combinations
from math import isqrt
from phase_periods import compressed_design, prime_clocks, repeat


def data(n, faults):
    if n < 4 or faults < 1:
        raise ValueError("need a positive number of faults and n >= 4")
    q = prime_clocks(n)
    if len(q) < 2*faults:
        raise ValueError("not enough primes")
    h = sorted(q)[-2*faults]
    if 2*h*h < n*n:
        raise ValueError("outside Theorem 2")
    return q, [p for p, a in q.items() if h < a and p < a]


def complete(n, moduli, backup):
    """Try assigning all the required extra prime factors to available slots."""
    if not backup:
        return tuple(sorted(v for v in moduli if v > 1))
    p = backup[-1]
    seen = set()
    for i, a in enumerate(moduli):
        room = n//a
        # For this search two slots with the same integer capacity are
        # interchangeable. They cannot already contain a needed factor
        # unless the corresponding maximal power exceeds n/2, leaving
        # no room for it.
        if room >= p and room not in seen:
            seen.add(room)
            out = complete(n, moduli[:i]+[a*p]+moduli[i+1:], backup[:-1])
            if out is not None:
                return out
    return None


def minimum(n, faults=1):
    q, b = data(n, faults)
    for extra in range(len(b)+1):
        values = complete(n, sorted(q.values())+[1]*extra, sorted(b))
        if values is not None:
            assert len(values) == len(set(values)) == len(q)+extra
            return values
    raise AssertionError("even separate backups failed")


def unmatched_squares(n, faults=1):
    q, b = data(n, faults)
    slots = [a for a in sorted(q.values()) if a > isqrt(n)]
    squares = sorted((p for p in b if p*p == q[p]), reverse=True)
    # Match the most constrained base with the smallest fitting period.
    j = 0
    for p in squares:
        if j < len(slots) and slots[j]*p <= n:
            j += 1
    return len(squares) - j


def check_small(n, faults):
    q, b = data(n, faults)
    _, target = compressed_design(n, faults)
    hits, count = 0, 0
    min_size = n
    for size in range(2*faults+1, n+1):
        for readings in combinations(range(1, n+1), size):
            # Evaluate BOTH criteria even when they are false.
            required = all(any(m % a == 0 for m in readings) for a in q.values())
            copies = all(sum(m % p == 0 for m in readings) >= 2 for p in b)
            hit = repeat(readings, faults) == target
            assert (required and copies) == hit
            count += 1
            hits += hit
            if hit:
                min_size = min(size, min_size)
    assert min_size == len(minimum(n, faults))
    print(f"n={n}, t={faults}: {hits}/{count} full-range designs, minimum {min_size}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    # 17 is the first n where this bound holds for one fault and a
    # composite strictly above the second-largest prime needs a backup.
    for bound in range(4, 18):
        try:
            data(bound, 1)
        except ValueError:
            continue
        check_small(bound, 1)
    for bound, errors in ((24, 1), (25, 1), (29, 1), (49, 1), (125, 1), (128, 1),
                          (142, 3), (143, 3),
                          (100, 2), (224, 3), (361, 2)):
        values = minimum(bound, errors)
        q, b = data(bound, errors)
        d = unmatched_squares(bound, errors)
        assert len(values) >= len(q)+(d+1)//2
        if len(values) <= 40 or errors == 1:
            assert repeat(values, errors) == compressed_design(bound, errors)[1]
        print("n", bound, "faults", errors, "primes", len(q), "backup bases", b,
              "unmatched squares", d, "extra", len(values)-len(q),
              "new periods", sorted(set(values) - set(q.values())))
