"""Which single remainder to check, with exact finite upper and lower bounds.

Usage: python3 certificates/prime-birth/which_remainder.py
Python 3.10+. Assertions must be enabled. Only standard-library imports.
"""

from bisect import bisect_right
from itertools import accumulate
from math import prod

from power_prices import best, primes


def maximal_powers(n):
    qs = []
    for p in primes(n):
        q = p
        while p * q <= n:
            q *= p
        qs.append(q)
    return sorted(qs)


def ticket_table(n, bits=16):
    """Sorted moduli and cumulative interval ends for a uniform integer index.

    The log factors are approximated on a 1/4096 grid by integer bit lengths.
    The probability guarantee is then checked directly on the integer tickets.
    """
    if n < 2 or bits < 0:
        raise ValueError("Require n >= 2 and nonnegative bits.")
    qs = maximal_powers(n)
    slots = 1 << bits
    w = [(q ** 4096).bit_length() - 1 for q in qs]
    total = sum(w)
    tickets = [slots * u // total for u in w]
    order = sorted(range(len(qs)), key=lambda i: -(slots * w[i] % total))
    for i in order[:slots - sum(tickets)]:
        tickets[i] += 1
    assert sum(tickets) == slots
    return qs, list(accumulate(tickets))


def draw(table, index):
    """Use one shared index that is uniform and independent of the discrepancy."""
    qs, ends = table
    if not 0 <= index < ends[-1]:
        raise ValueError("Index outside ticket table.")
    return qs[bisect_right(ends, index)]


def uniform_coprime_count(periods, limit):
    """Maximum # divides, for increasing pairwise coprime periods."""
    m = 1
    for i, q in enumerate(periods):
        if m * q >= limit:
            return i
        m *= q
    return len(periods)


def largest_miss(table, limit):
    """Return maximum missed tickets and a nonzero witnessing discrepancy < limit."""
    qs, ends = table
    tickets = [b - a for a, b in zip([0] + ends, ends)]
    max_count = uniform_coprime_count(qs, limit)
    # No feasible set can contain more than max_count distinct periods.
    cap = sum(sorted(tickets, reverse=True)[:max_count])
    # cheapest[j] is the smallest product buying exactly j tickets, or limit.
    cheapest = [1] + [limit] * cap
    for q, w in zip(qs, tickets):
        for j in range(cap, w - 1, -1):
            v = q * cheapest[j - w]
            if v < cheapest[j]:
                cheapest[j] = v
    hit = max(j for j, v in enumerate(cheapest) if v < limit)
    witness = cheapest[hit]
    assert sum(w for q, w in zip(qs, tickets) if witness % q == 0) == hit
    return hit, witness


def prime_suffix(ps, limit):
    """Exact optimum among uniform distributions on *any subset* of the primes.

    At fixed cardinality the largest primes maximize each ordered factor.
    """
    best_a, best_b, start = 1, 1, ps[-1]
    for i, p in enumerate(ps):
        a = uniform_coprime_count(ps[i:], limit)
        b = len(ps) - i
        if a * best_b < b * best_a:
            best_a, best_b, start = a, b, p
    return best_a, best_b, start


# A cover by differences smaller than 2**64. Constructed by packing lcms.
# Only divisibility, positivity and the size limit are needed for verification.
COVER = (
    9419588158802421600, 7830464051808478080, 10466944135919991720,
    14370202352923767000, 18402418524068197500, 18408407583602287140,
    18257168262124484940, 18395445537505720020, 18397014251937721980,
    18404557576177694244, 18278857969105791858, 18299558939748575394,
    18337025721022730718, 18366815635519871958, 18317216153702805574,
    18256348924688762606, 18404559903753457106, 365595422791681486,
    317283162889230602, 246324323135431382, 191202865513075694,
    18345838284039550464, 127509274467343178, 88057393395924506,
    35991353761619617, 25719998600569453,
)


def audit():
    assert len(COVER) == 26 and all(1 <= m < 1 << 64 for m in COVER)
    assert all(any(m % d == 0 for m in COVER) for d in range(1, 1001))
    print("26 differences cover all 1000 periods. Lower bound 1/26.")
    for n in range(2, 36):
        table = ticket_table(n, 8)
        periods = [draw(table, i) for i in range(256)]
        # Independent exhaustive check using all discrepancies and all tickets.
        for bits in (5, 7, 9):
            lim = 1 << bits
            exact = max(sum(d % p == 0 for p in periods) for d in range(1, lim))
            assert exact == largest_miss(table, lim)[0]
    print("102 exhaustive small ticket tests agree.")
    print("N bits | uniform | uniform primes (best subset) | tickets | witness")
    for n, bits in ((64, 16), (256, 32), (1000, 64), (1024, 64), (2000, 128)):
        limit = 1 << bits
        minima = [row[-1] for row in best(n, 1)]
        uniform = bisect_right(minima, limit - 1)
        assert sum(minima[uniform-1] % j == 0 for j in range(1, n+1)) == uniform
        a, b, start = prime_suffix(primes(n), limit)
        table = ticket_table(n)
        score, d = largest_miss(table, limit)
        size = table[1][-1]
        assert sum(d % draw(table, i) == 0 for i in range(size)) == score
        print(n, bits, "|", f"{uniform}/{n}", "|", f"{a}/{b} (p >= {start})",
              "|", f"{score}/{size}", "|", d)
        if (n, bits) == (1000, 64):
            assert uniform == 447 and minima[uniform-1] == 18401055938125660800
            assert (a, b, start) == (8, 139, 113)
            assert score == 2921 and d == 18405028076209187317
            assert score * 26 * 1000 < size * 1159


if __name__ == "__main__":
    audit()
