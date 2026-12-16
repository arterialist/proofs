"""Demonstrate inversion of ideal, calibrated thermal energy readings.

These are simulations, not detector measurements. Requires numpy and scipy.
Run with --water PATH to include the explicitly misspecified comparison
drawn from the W2024 energies loaded by spectral_recovery_check.py.
"""
from argparse import ArgumentParser
from math import ceil, log, log1p
from pathlib import Path

import numpy as np
from scipy.stats import beta, nbinom


def bins_of_harmonic_gas(labels, scale, shots, cutoff, rng):
    """Simulate independent modes with occupation law (1-z) z**k."""
    y = np.zeros(shots, dtype=np.int64)
    for k in labels:
        z = np.exp(-k/scale)
        y += k*(rng.geometric(1-z, shots)-1)
    return np.bincount(np.minimum(y, cutoff+1), minlength=cutoff+2)


def limits(hist, scale, cutoff, failure):
    """Simultaneous two-sided Clopper-Pearson intervals for state counts.

    Conditional on H_j + H_0, H_j is binomial with odds a_j exp(-j/scale).
    The overflow bin is optional. Emptiness indicates model rejection.
    """
    if not (0 < failure < 1 and cutoff >= 1 and scale > 0):
        raise ValueError("check confidence, cutoff, and scale")
    if not hist[0]:
        raise ArithmeticError("no observed ground states")
    if len(hist) < cutoff+1 or min(hist) < 0:
        raise ValueError("incomplete histogram or negative bin")
    tail = failure/(2*cutoff)
    h, g = hist[1:cutoff+1], hist[0]
    lower = np.zeros(cutoff)
    mask = h > 0
    lower[mask] = beta.ppf(tail, h[mask], g+1)
    upper = beta.isf(tail, h+1, g)
    factor = np.exp(np.arange(1, cutoff+1)/scale)
    # The mathematical guarantee is for exact quantiles. The small
    # outward allowance just avoids rounding ambiguity in these examples.
    if np.any(upper >= 1) or not np.isfinite(factor).all():
        raise ArithmeticError("confidence bound exceeds numeric range")
    low = lower/(1-lower)*factor
    high = upper/(1-upper)*factor
    return np.ceil(np.maximum(0, low-1e-9)), np.floor(high+1e-9)


def decode(hist, scale, cutoff, failure=0.05):
    """Return a certified prefix or an observed obstruction, under the model."""
    lower, upper = limits(hist, scale, cutoff, failure)
    certain = {0: 1}
    reachable = [1]+[0]*cutoff
    modes = []
    for j, (a, b) in enumerate(zip(lower, upper), start=1):
        a = max(int(a), reachable[j])
        if b < a:
            return "incompatible", j, modes
        if b > a:
            return "ambiguous", j, modes
        certain[j] = a
        # Each added mode contributes one geometric factor with leading
        # excitation at j. Update coefficients only through cutoff.
        multiplicity = a-reachable[j]
        if multiplicity:
            modes.append((j, multiplicity))
            for _ in range(multiplicity):
                for k in range(j, cutoff+1):
                    reachable[k] += reachable[k-j]
        assert reachable[j] == certain[j]
    return "unique", cutoff, modes


def illustration():
    z, g, delta = 0.001, 1000, 0.05
    rare = ceil(log(delta)/log1p(-z))
    bound = ceil((g/z)*log(1/(4*delta)))
    shots = 12_000_000
    # Only this simple test uses the sum of the counts. The information
    # lower bound in the text holds even with all separate observations.
    split = int(shots*(g+0.5)*z/(1-z))
    left = nbinom.sf(split, shots*g, 1-z)
    right = nbinom.cdf(split, shots*(g+1), 1-z)
    assert (1-z)**rare <= delta < (1-z)**(rare-1)
    assert max(left, right) < delta
    print("extra mode of weight", z, "vs vacuum", rare,
          "crowded lower", bound, "simple test", shots,
          "errors", round(left, 6), round(right, 6))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--water", type=Path)
    args = parser.parse_args()
    illustration()
    cutoff = 4200
    labels = [1595, 3657, 3756]
    scale = 800
    rng = np.random.default_rng(20261217)
    for size in (1000, 10000, 100000):
        hist = bins_of_harmonic_gas(labels, scale, size, cutoff, rng)
        verdict = decode(hist, scale, cutoff)
        print("simulated harmonic", size, "vacuum", hist[0], verdict)
    assert verdict == ("unique", cutoff, [(i, 1) for i in labels])

    if args.water:
        from spectral_recovery_check import load_water, UNIT
        rows = load_water(args.water, False)
        # Deliberately use a finite set of J=0 origins, each once. Assign
        # probabilities AFTER rounding to isolate energy non-additivity.
        ticks = np.array([0]+[int(round(v/UNIT)) for v, _ in rows])
        weights = np.exp(-ticks/scale)
        values = rng.choice(ticks, size=100000, p=weights/sum(weights))
        hist = np.bincount(np.minimum(values, cutoff+1), minlength=cutoff+2)
        different = decode(hist, scale, cutoff)
        print("simulated on rounded W2024 levels", "vacuum", hist[0], different)
        assert different[:2] == ("incompatible", 3190)


if __name__ == "__main__":
    main()
