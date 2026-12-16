"""Finite stress tests for the proof in why-prime-roots-survive.md.

Use exact arithmetic, with assertions enabled. The finite examples test
the calculations, not the uniform estimates or the asymptotic conclusions.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def divisor_terms(primes):
    result = [(1, 1)]
    for p in primes:
        result += [(n*p, -sign) for n, sign in result]
    return result


def singletons():
    """Directly sum the integral-harmonic terms in §7, including the tail.

    A/B is the least rational power. Only exponent differences divisible
    by its index need be considered. Test every deletion pattern on six
    primes, including cases where formal recipes would coincide.
    """
    from math import gcd
    tried = zeros = 0
    for bits in product((0, 1), repeat=6):
        removed = [p for p, e in zip((2, 3, 5, 7, 11, 13), bits) if e]
        terms = divisor_terms(removed)
        for a in range(2, 41):
            for b in range(1, a):
                if gcd(a, b) > 1:
                    continue
                local = [p for p in removed if a*b % p == 0]
                d0 = prod(local)
                density = prod(F(p-1, p) for p in removed if p not in local)
                phi = prod(p-1 for p in local)
                want = density*((-1)**len(local)+(F(phi, a-1) if b == 1 else 0))
                found = F(0)
                for d, mu in terms:
                    # n=0. For n=1 the series continues geometrically
                    # when B=1. For negative n there must be no matches.
                    if d % d0 == 0:
                        found += F(mu*d0, d)
                    assert (d*b) % (d0*a)
                    if (d*a) % (d0*b) == 0:
                        assert b == 1
                        found += F(mu*d0, d*a)*F(a, a-1)
                assert found == want
                assert (found == 0) == (b == 1 and a in removed)
                zeros += found == 0
                tried += 1
    print("singleton cases", tried, "cancellations", zeros)


def mixed_golden(stride, length=8):
    """Enumerate exact integer resonances for phi = (1+sqrt(5))/2.

    Here d0 = 1 and no other primes are deleted. Use phi**2=1+phi
    to track signed sums of phi**(j-i) as integer pairs. Include all
    j >= 0. For j beyond the last index the coefficient of phi cannot
    vanish, by dominance of the first nonzero term (Fibonacci growth).
    """
    assert stride >= 5 and stride % 2 == 0
    m = (length-1)*stride
    powers = {0: (1, 0)}
    for j in range(m+1):
        x, y = powers[j]
        powers[j+1] = y, x+y
        x, y = powers[-j]
        powers[-j-1] = y-x, x
    total = F(0)
    singles = pairs = many = 0
    for signs in product((-1, 0, 1), repeat=length):
        live = [(e, k*stride) for k, e in enumerate(signs) if e]
        if not live or live[0][0] < 0:
            continue
        a = sum(e*powers[-i][0] for e, i in live)
        b = sum(e*powers[-i][1] for e, i in live)
        # Once both coordinates have the same strict sign, all future
        # powers keep that sign. Check termination independently.
        for j in range(m+3):
            if a > 0 and b > 0:
                break
            if b == 0:
                assert a > 0
                if len(live) == 1:
                    assert j == live[0][1] and a == 1
                    singles += 1
                else:
                    assert live[0][1] < j < live[-1][1]
                    if len(live) == 2:
                        pairs += 1
                    else:
                        many += 1
                    # Both signs of the frequency, multiplying the
                    # absolute contribution by 2*pi.
                    total += F(2, a*2**len(live))
            a, b = b, a+b
        else:
            raise AssertionError("unresolved tail")
    assert singles == length
    # For every pair phi^n + (-1)^n phi^(-n) is integral.
    assert pairs >= comb(length, 2)
    print("golden stride", stride, "single / double / longer", singles, pairs,
          many, "mixed bound per selected index", f"{float(total/length):.8f}")
    return total


def graph():
    """Check every simple graph on seven vertices with at most seven edges."""
    n = 7
    vertices = range(n)
    edges = [2**i+2**j for i, j in combinations(vertices, 2)]
    triples = [2**i+2**j+2**k for i, j, k in combinations(vertices, 3)]
    masks = {e: sum(1 << k for k, t in enumerate(triples) if e & t == e)
             for e in edges}
    checked = 0
    for k in range(n+1):
        for names in combinations(edges, k):
            blocked = 0
            for e in names:
                blocked |= masks[e]
            assert blocked.bit_count() < len(triples)
            checked += 1
    print("graphs on seven indices", checked)


if __name__ == "__main__":
    singletons()
    values = [mixed_golden(l) for l in (6, 12, 24, 48)]
    assert all(a > b > 0 for a, b in zip(values, values[1:]))
    graph()
