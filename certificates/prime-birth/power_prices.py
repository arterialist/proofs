"""Exact finite checks for the prime-power prices in a damaged remainder clock.

Run with Python 3.10+ and assertions enabled. No third-party imports.
All optimizations below use integers. Logs only format the final diagnostic.
"""

from math import isqrt, lcm, log, prod


def primes(n):
    table = bytearray(b"\x01") * (n + 1)
    for p in range(2, isqrt(n) + 1):
        if table[p]:
            table[p * p::p] = bytes((n - p * p) // p + 1)
    return [p for p in range(2, n + 1) if table[p]]


def prices(m, ps, cap):
    """Cost product capped at each of 1 through cap, then the full product."""
    layers = [1] * cap
    for p in ps:
        q = p
        for j in range(cap):
            if m % q:
                break
            layers[j] *= p
            q *= p
    cost = 1
    for j, layer in enumerate(layers):
        cost *= layer
        layers[j] = cost
    return (*layers, m)


def brute(n, cap):
    """Independent subset-lcm search, without any ordering of exponents."""
    objects = {1}
    for a in range(2, n + 1):
        objects |= {lcm(a, m) for m in objects}
    ps = primes(n)
    rows = [(sum(m % a == 0 for a in range(1, n + 1)), prices(m, ps, cap))
            for m in objects]
    return [tuple(map(min, zip(*(cs for count, cs in rows if count >= k))))
            for k in range(1, n + 1)]


def best(n, cap=4):
    """Price products e^L_j for all k, at j=1,...,cap,infinity.

    Enumerate nonincreasing prime exponents. Support may stop at any prime.
    A bit represents a potential divisor d = 1..n.
    """
    assert n >= 1 and cap >= 1
    ps = primes(n)
    all_bits = (1 << n) - 1
    options = []
    tail = [all_bits]
    avoid_large = all_bits
    for p in ps[::-1]:
        missing = []
        q = p
        while q <= n:
            multiples = sum(1 << (d - 1) for d in range(q, n + 1, q))
            missing.append(all_bits ^ multiples)
            q *= p
        avoid_large &= missing[0]
        tail.append(avoid_large)
        options.append(missing[1:] + [all_bits])
    options.reverse()
    tail.reverse()
    limit = prod(p ** len(opts) for p, opts in zip(ps, options))
    records = [[limit] * (cap + 1) for _ in range(n + 1)]

    def visit(i, last, mask, full, partial):
        count = (mask & tail[i]).bit_count()
        target = records[count]
        if full < target[-1]:
            target[-1] = full
        for j, x in enumerate(partial):
            if x < target[j]:
                target[j] = x
        if i == len(ps):
            return
        p = ps[i]
        costs = partial.copy()
        for a, permit in enumerate(options[i][:last], 1):
            full *= p
            for j in range(a - 1, cap):
                costs[j] *= p
            visit(i + 1, a, mask & permit, full, costs)

    visit(0, n.bit_length(), all_bits, 1, [1] * cap)
    for k in range(n - 1, 0, -1):
        records[k] = list(map(min, records[k], records[k + 1]))
    return list(map(tuple, records[1:]))


def test():
    for n in range(1, 22):
        assert brute(n, 4) == best(n)
    print("All 231 (N,k) through N=21 agree with unordered subset lcms.")
    print("N k y | L_inf (natural log) | ratios to the leading terms for caps 1..4")
    for n in (24, 50, 100, 200, 500, 1000, 2000):
        result = best(n)
        ps = primes(n)
        first = {1: 1}
        running = 1
        for p in ps:
            running *= p
            first[running] = p
        tail = 0
        for cs in result:
            assert cs[0] in first and list(cs) == sorted(cs)
            assert tail <= cs[-1]
            tail = cs[-1]
        assert tail == lcm(*range(1, n + 1))
        k = n // 2
        *cs, d = result[k - 1]
        y = first[cs[0]]
        ratios = [(log(d) - log(c)) / ((1 + 1/j) * ((j+1)*y) ** (1/(j+1)))
                  for j, c in enumerate(cs, 1)]
        print(n, k, y, "|", f"{log(d):.6f}", "|", *(f"{r:.4f}" for r in ratios))


if __name__ == "__main__":
    test()
