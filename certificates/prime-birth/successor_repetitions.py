"""Finite checks for repeated prime factors along the successor path.

Only Python's standard library is needed. The finite-period check uses rational
coefficients of products of logs. The large-sample comparisons use floats.
Neither estimates the error in an infinite limiting statement.
"""
from argparse import ArgumentParser
from fractions import Fraction
from math import fsum, isqrt, lcm, log


def period_check():
    """Compare differences of correlations on one full CRT period with the lag formula."""
    caps = {2: 5, 3: 3, 5: 2}
    period = lcm(*(p**a for p, a in caps.items()))
    counts = {
        p: [sum(n % p**a == 0 for a in range(2, top + 1))
            for n in range(period)]
        for p, top in caps.items()
    }
    for h in range(1, 102):
        for p, xs in counts.items():
            for q, ys in counts.items():
                # The means cancel when subtracting the value at lag one.
                observed = Fraction(sum(x * (ys[(n + h) % period] -
                                             ys[(n + 1) % period])
                                        for n, x in enumerate(xs)), period)
                predicted = 0
                if p == q:
                    for j in range(2, caps[p] + 1):
                        if h % p**j == 0:
                            predicted += Fraction(1, p**j) + 2 * sum(
                                Fraction(1, p**b) for b in range(j + 1, caps[p] + 1))
                assert observed == predicted, (p, q, h, observed, predicted)
    print(f"Exact check passed for 101 lags and 9 ordered pairs (period {period}).")


def sieve(limit):
    """Return radicals, largest prime divisors and the primes."""
    radical = [1] * (limit + 1)
    largest = [1] * (limit + 1)
    primes = []
    for p in range(2, limit + 1):
        if largest[p] == 1:
            primes.append(p)
            for n in range(p, limit + 1, p):
                radical[n] *= p
                largest[n] = p
    return radical, largest, primes


def sample(limit):
    lags = (1, 2, 3, 4, 8, 9, 12, 16, 25, 36)
    radical, largest, primes = sieve(limit + max(lags))
    r = [0.0] + [log(n // radical[n]) for n in range(1, len(radical))]
    mean = fsum(r[1:limit + 1]) / limit
    mu = fsum(log(p) / (p * (p - 1)) for p in primes)
    baseline = -fsum((log(p) / (p * (p - 1))) ** 2 for p in primes)
    print(f"N = {limit:,}   mean = {mean:.8f}   prime sum to {primes[-1]} = {mu:.8f}")
    print("lag    empirical covariance    formula (truncated baseline)")
    for h in lags:
        cov = fsum((r[n] - mean) * (r[n + h] - mean)
                   for n in range(1, limit + 1)) / limit
        pred = baseline
        for p in primes:
            if p * p > h:
                break
            j = 2
            while h % p**j == 0:
                pred += log(p)**2 * (1 + 2 / (p - 1)) / p**j
                j += 1
        print(f"{h:3}    {cov: .8f}              {pred: .8f}")

    # Thresholds use n for both n and n+1, as in the joint Dickman statement.
    left = right = both = 0
    for n in range(2, limit + 1):
        a, b = largest[n]**2 <= n, largest[n + 1]**2 <= n
        left += a
        right += b
        both += a and b
    print("Largest factors at most sqrt(n), left, right, both:",
          *(round(t / (limit - 1), 7) for t in (left, right, both)))
    print("Joint Dickman prediction for both:", round((1 - log(2))**2, 7))

    # Recover primitive divisor contributions from log(n/rad n) exactly.
    residual = [0] + [n // radical[n] for n in range(1, limit + 1)]
    for d in range(2, limit + 1):
        factor = residual[d]
        if factor == 1:
            continue
        assert largest[d] == factor == radical[d] and d != factor
        for n in range(d + d, limit + 1, d):
            assert residual[n] % factor == 0
            residual[n] //= factor
    assert all(residual[d] == (radical[d] if radical[d] == largest[d] < d else 1)
               for d in range(2, limit + 1))
    recovered = fsum(log(residual[n*n]) for n in range(2, isqrt(limit) + 1))
    psi = fsum(log(p) for p in primes if p <= isqrt(limit)
               for j in range(1, limit.bit_length()) if p**j <= isqrt(limit))
    assert abs(recovered - psi) < 1e-9
    print(f"Divisor inversion checked to {limit:,}. Square indices give psi({isqrt(limit)}) = {psi:.8f}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=1_000_000)
    args = parser.parse_args()
    if args.limit < 4:
        parser.error("--limit must be at least 4")
    period_check()
    sample(args.limit)
