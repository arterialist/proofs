"""Exact frequency designs for pi(N)-k. No third-party dependencies.

The lower bound for movable periods is declared sharp only after a
complete assignment. All indexing uses integers. Run with assertions on.
"""

from collections import defaultdict
from itertools import combinations
from math import gcd, isqrt, lcm
from phase_periods import prime_clocks


def ingredients(n, k):
    primary = prime_clocks(n)
    large = [p for p in primary if p > isqrt(n)]
    if not 0 < k < len(primary) or len(large) < k or large[k-1]**3 > n*n:
        raise ValueError("Need k-th prime above sqrt(N) at most N^(2/3) and k<h.")
    q = large[k-1]
    t = n//q
    small = prime_clocks(t)
    strip = []
    for p in primary:
        if p >= q:
            break
        r = p
        while r < q:
            if r > t:
                strip.append((p, r))
            r *= p
    # Both factors in a product are > t, hence there is no third.
    # Test maximality by trying one step up in each exponent.
    gaps = set()
    auto = defaultdict(set)
    for (p, r), (b, s) in combinations(strip, 2):
        g = r*s
        if p == b or g > n or g*min(p, b) <= n:
            continue
        gaps.add(g)
        for a, other in ((p, b), (b, p)):
            if other in small and a > isqrt(n):
                auto[other].add(a)
    represented = {q for q in large[:k-1] if any(g % q == 0 for g in gaps)}
    return primary, large, small, gaps, auto, represented


def paired_periods(demands, limit):
    """Cover single demands with as many disjoint feasible pairs as possible."""
    demands = sorted(demands)
    i, j = 0, len(demands)-1
    while i <= j:
        a = demands[j]
        if i < j and a*demands[i] <= limit:
            a *= demands[i]
            i += 1
        yield a
        j -= 1


def retained(n, k):
    primary, large, small, gaps, auto, represented = ingredients(n, k)
    periods = set(primary.values()) | gaps
    for q in large[:k]:
        for a in paired_periods([a for p, a in small.items() if q not in auto[p]], n//q):
            assert a*q not in periods
            periods.add(a*q)
    return sorted(periods)


def movable(n, k, trace=False):
    """Return a bank and the lower bound. Equality certifies the minimum.

    We use only prime partners above sqrt(N) and fill the unused places
    in order, starting with the most restrictive demands.
    """
    primary, large, small, gaps, auto, represented = ingredients(n, k)
    fresh = [q for q in large if q not in represented]
    periods = (set(primary.values()) - represented) | gaps
    used, large_shortage = 0, 0
    budget = len(periods)
    for u, p in sorted(((u, p) for p, u in small.items()), reverse=True):
        links = set(auto[p])
        while len(links) < k and used < len(fresh) and fresh[used]*u <= n:
            q = fresh[used]
            assert q not in links
            links.add(q)
            periods.remove(q)
            periods.add(u*q)
            used += 1
        if u**3 >= n:
            large_shortage += k-len(links)
        for q in large[:k]:
            if len(links) == k:
                break
            if q not in links:
                assert u*q not in periods
                links.add(q)
                periods.add(u*q)
        assert len(links) == k
    assert max(periods) <= n and len(periods) >= budget+large_shortage
    if trace:
        print(n, k, "h, small, gap, represented, auto, shortage, excess",
              len(primary), len(small), len(gaps), len(represented),
              sum(len(v) for v in auto.values()), large_shortage, len(periods)-len(primary))
    return sorted(periods), budget+large_shortage


def accessible(periods, k):
    """Independent set of maximal lcm values from at most k periods."""
    layers = [{1}] + [set() for _ in range(k)]
    for m in periods:
        for j in range(k, 0, -1):
            layers[j].update(lcm(d, m) for d in layers[j-1])
    maxima = []
    for d in sorted(set.union(*layers), reverse=True):
        if not any(v % d == 0 for v in maxima):
            maxima.append(d)
    return maxima


def subset_lcms(menu, cap):
    """LCMs of subsets with at most cap elements. A zero skips a larger set."""
    values = [0]*(1 << len(menu))
    values[0] = 1
    for s in range(1, len(values)):
        if s.bit_count() <= cap:
            bit = s & -s
            values[s] = lcm(values[s-bit], menu[bit.bit_length()-1])
    return values


def independent(n, k):
    """Minimize by exact unions over subsets, independent of the matching.

    Unforced periods may be replaced by multiples > n/2. Primes > n/2
    occupy their own slots. Requiring all those primes is the hardest
    case, by monotonicity of retention for larger interaction orders.
    """
    q = prime_clocks(n)
    exclusive = {p for p in q if p > n//2}
    palette = set(range(n//2+1, n+1)) - exclusive
    fixed = set(q.values()) - exclusive
    r = len(fixed)-k
    if r <= 0:
        return (len(fixed | palette)+len(exclusive), len(palette)+len(exclusive))
    full = sorted(palette)
    m = subset_lcms(full, r)
    targets = []
    for d in sorted(set(m)-{0}, reverse=True):
        if not any(v % d == 0 for v in targets):
            targets.append(d)
    tag = {d: 1 << i for i, d in enumerate(targets)}
    all_hits = (1 << len(targets))-1

    def minimum(hits, menu):
        # Take the union over every allowed subcollection of a bank.
        for j in range(len(menu)):
            block = 1 << j
            for a in range(0, len(hits), block*2):
                for i in range(a, a+block):
                    hits[i+block] |= hits[i]
        return min(s.bit_count() for s, v in enumerate(hits) if v == all_hits)

    # A maximal target can be covered by a <=r-fold lcm only at equality.
    free = minimum([tag.get(d, 0) for d in m], full)
    del m
    optional = sorted(palette-fixed)
    cache = {1: 0}

    def width(d):
        if d not in cache:
            cache[d] = sum(d % p == 0 for p in q if p not in exclusive)
        return cache[d]

    optional_hits = subset_lcms(optional, r)
    for s, d in enumerate(optional_hits):
        if d:
            left = r-s.bit_count()
            # Each remaining fixed primary period supplies one coordinate.
            optional_hits[s] = sum(tag[v] for v in targets if width(v//gcd(v, d)) <= left)
    keep = minimum(optional_hits, optional)+len(fixed)
    return keep+len(exclusive), free+len(exclusive)


def check(n, k, exhaustive=False):
    keep = retained(n, k)
    free, bound = movable(n, k)
    h = len(prime_clocks(n))
    all_periods = list(range(2, n+1))
    if n <= 40:
        target = accessible(all_periods, h-k)
        assert accessible(keep, h-k) == target
        assert accessible(free, h-k) == target
    a, b = independent(n, k)
    assert len(keep) == a and bound <= b <= len(free)
    if exhaustive:
        required = set(prime_clocks(n).values())
        # Replacing a period by a multiple cannot lose frequencies.
        # Therefore every period not required literally may be taken > n/2.
        menu = set(range(n//2+1, n+1))
        def optimum(fixed):
            for j in range(max(h, len(fixed)), n):
                for more in combinations(sorted(menu-fixed), j-len(fixed)):
                    terms = list(fixed)+list(more)
                    if not all(any(m % q == 0 for m in terms) for q in required):
                        continue
                    if accessible(terms, h-k) == target:
                        return j
        assert (a, b) == (optimum(required), optimum(set()))
        if k == 2 and n in (19, 21):
            winner = [11, 13, 15, 16, 17, 18, 19]+([12, 14] if n == 19 else [20, 21])
            assert len(winner) == b and accessible(winner, h-k) == target
    return n, k, a, bound, b, len(free)


def audit():
    small, total = [], 0
    for n in range(3, 51):
        for k in range(1, len(prime_clocks(n))):
            try:
                ingredients(n, k)
            except ValueError:
                break
            total += 1
            row = check(n, k, n <= 24)
            if row:
                small.append(row)
    print("Subsets tested for minima, n, k, retained minimum, free lower, optimum, construction")
    for row in small:
        print(*row)
    print("Independent minima through 50:", total)
    print("N k, total directions, small directions, gap products, free reps, auto, shortage, excess")
    for n in (100, 1000, 10000, 100000, 1000000):
        for k in (1, 2, 3, 4, 9):
            try:
                result, low = movable(n, k, True)
            except ValueError:
                continue
            keep = retained(n, k)
            print("Retained, lower, movable", len(keep), low, len(result))
            if n == 1000 and k in (2, 3):
                q = set(prime_clocks(n).values())
                print("remove", sorted(q-set(result)))
                print("add", sorted(set(result)-q))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required for tests")
    audit()
