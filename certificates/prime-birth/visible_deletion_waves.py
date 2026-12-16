"""Exact finite checks for when-deletions-must-be-visible.md (Python 3.10+)."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19)


def divisors(primes):
    signed = {1: 1}
    for p in primes:
        signed.update({d*p: -s for d, s in signed.items()})
    return signed


def density(primes):
    return Fraction(prod(p-1 for p in primes), prod(primes))


def period(primes):
    """Use integer cell endpoints to integrate the square exactly."""
    d = prod(primes)
    phi = prod(p-1 for p in primes)
    a = integrated = high = low = 0
    # On [j, j+1) the discrepancy times d runs from a to a-phi.
    for j in range(1, d+1):
        integrated += 3*a*(a-phi)+phi*phi
        low = min(low, a-phi)
        a += d*(gcd(j, d) == 1)-phi
        high = max(high, a)
    assert a == 0 and high == -low
    assert Fraction(integrated, 3*d**3) == 2**len(primes)*density(primes)/12
    return Fraction(high, d)


def projection():
    """Average over periods of all extra prime factors, including at jumps."""
    primes = PRIMES[:5]
    all_d = prod(primes)
    phi = prod(p-1 for p in primes)
    n = 0
    for mask in range(1, 2**len(primes)-1):
        base = [p for k, p in enumerate(primes) if mask >> k & 1]
        d = prod(base)
        rest = all_d//d
        # Check every half-integer phase in the basic period. Record
        # discrepancies scaled by 2*all_d and sum by phase modulo 2*d.
        sums = [0]*(2*d)
        count = 0
        for k in range(2*all_d):
            if k % 2 == 0 and gcd(k//2, all_d) == 1:
                count += 1
            sums[k % (2*d)] += 2*all_d*count-phi*k
        base_phi = prod(p-1 for p in base)
        count = 0
        for k, a in enumerate(sums):
            if k % 2 == 0 and gcd(k//2, d) == 1:
                count += 1
            seen = Fraction(a-sums[0], 2*all_d*rest)
            exact = Fraction(2*d*count-base_phi*k, 2*d)
            assert seen == exact*density(primes)/density(base)
            n += 1
    return n


def polynomial(primes):
    """Compute pi times the entire polynomial using signed Fourier indices."""
    signed = divisors(primes)
    d = prod(primes)
    selected = []
    for e in sorted(signed):
        if not selected or e >= 8*selected[-1]:
            selected.append(e)
    seen = set()
    coeff = [Fraction(0)]*(len(selected)+1)
    abs_mass = Fraction(0)
    for signs in product((-1, 0, 1), repeat=len(selected)):
        freq = sum(s*e for s, e in zip(signs, selected))
        assert freq not in seen and abs(freq) < 2*d
        seen.add(freq)
        if freq == 0:
            continue
        degree = sum(abs(s) for s in signs)
        if degree % 2 == 0:
            continue  # the two imaginary contributions cancel
        # pi times Fourier coefficient at -freq is i/(2*freq)
        # times the signed sum of common divisors.
        numerator = prod(1-p for p in primes if freq % p == 0)
        sign = prod(s*signed[e] for s, e in zip(signs, selected) if s)
        term = Fraction((-1)**(degree//2)*numerator*sign, 2**(degree+1)*freq)
        coeff[degree] += term
        abs_mass += abs(term)
    assert coeff[1] == sum(density([p for p in primes if e % p == 0])/2 for e in selected)
    assert coeff[1] >= len(selected)*density(primes)/2
    assert abs_mass <= len(signed)*(2+d.bit_length())
    return selected, coeff


def union(intervals):
    ans = []
    for left, right in sorted(intervals):
        if ans and left <= ans[-1][1]:
            ans[-1] = (ans[-1][0], max(ans[-1][1], right))
        else:
            ans.append((left, right))
    return ans


def lengths(intervals, y):
    return sum(max(0, min(b, y)-a) for a, b in intervals)


def coverage():
    """Integer log-size models at beta=2/3, C0=2, Delta=1.

    At a block boundary require V^3 >= X^2 and 4 V(y)^3 >= y^2.
    For unions of full unit cells the endpoint ratio is weakest at
    an interval start or at 1. Check those endpoints exactly.
    """
    count = 0

    def check(segments, depth, last):
        nonlocal count
        count += 1
        size = segments[-1][1]
        assert lengths(segments, size)**3 >= size**2
        accumulated = 0
        for x, y in segments:
            assert 4*accumulated**3 >= x*x
            accumulated += y-x
        if depth == 0:
            return
        for shift in range(last, 2*size+1):
            step = union(segments + [(a+shift, b+shift) for a, b in segments])
            if (size+shift)**2 <= 8*size**2:
                check(step, depth-1, shift)
            else:
                for nxt in range(shift, 6*size-shift+1):
                    both = union(step + [(a+nxt, b+nxt) for a, b in step])
                    check(both, depth-1, nxt)

    check([(0, 1)], 3, 1)
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    n = 0
    for count in range(1, len(PRIMES)+1):
        for subset in combinations(PRIMES, count):
            if prod(subset) <= 250_000:
                period(subset)
                n += 1
    print(f"Integrated {n} exact finite periods.")
    print(f"Projected {projection():,} half-integer phases.")
    print(f"Checked {coverage():,} interval configurations.")
    for primes in [PRIMES[:5], PRIMES[1:6], PRIMES]:
        selected, coeff = polynomial(primes)
        assert any(coeff[3:])
        print(f"d={prod(primes)}, selected={selected}")
        print(f"  pi*P'(0)={coeff[1]}, pi*(P(1)-P'(0))={float(sum(coeff[3:])):+.9f}")
