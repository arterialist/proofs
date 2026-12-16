"""Follow-up inference using just ratios within the comparison channel.

A separate 24-system sample is scored after fixing the rule. In each condition
all thirty non-base columns use the same nominal gain, except where the stress
test introduces a small channel-specific or per-reading multiplicative error.
"""
from math import fsum
from random import Random

from scale_probe_experiment import (
    BATCHES, DEN, PROBES, ROUNDS, X, count_table, dot, normalize, residual,
)
from scale_probe_calibration import shifted_counts


def internal(xs, columns):
    """Input includes the original base column, which is deliberately ignored."""
    by_prime = [normalize(residual(xs, col)) for col in columns[1::2]]
    by_root = [normalize(residual(xs, col)) for col in columns[2::2]]
    gain = [(1+1/p)/2 for p in PROBES]
    chosen = [i for i in range(len(PROBES)) if dot(by_prime[i], by_root[i]) > gain[i]/2]
    if not chosen:
        return [-1]*len(PROBES)  # record abstentions as errors
    denom = fsum(gain[i]**2 for i in chosen)
    guess = []
    for i, p in enumerate(PROBES):
        if i in chosen:
            guess.append(2)
            continue
        first = fsum(gain[j]*dot(by_prime[i], by_root[j]) for j in chosen)/denom
        guess.append(int(first < (3-p)/(4*p)))
    return guess


def differential(xs, count, rng, per_reading):
    scale = 1 << 60
    spread = 1 << 20
    center = scale + (scale >> 16)
    out = [[count(x*x) for x in xs]]
    for p in PROBES:
        for f in (p*p, p):
            fixed = center + rng.randint(-spread, spread)
            y = []
            for x in xs:
                a = center + rng.randint(-spread, spread) if per_reading else fixed
                y.append(count((f*(x*a)**2) >> 120))
            out.append(y)
    return out


def experiment():
    for new in (False, True):
        systems = Random(364294 if new else 81091)
        readings = Random(250192 if new else 99173)
        drift = Random(735220)
        names = ["common 2^-40", "common 2^-16"]
        if new:
            names += ["differential", "per reading"]
        stats = {s: [0, 0, 0] for s in names}
        for _ in range(ROUNDS):
            draw = systems.sample(PROBES, 7)
            deleted, roots = draw[:3], draw[3:]
            truth = [1 if p in deleted else 2 if p in roots else 0 for p in PROBES]
            xs = [readings.randrange(X*DEN, 2*X*DEN) for _ in range(max(BATCHES))]
            count = count_table(deleted, roots)
            for name in names:
                if name.startswith("common"):
                    data = shifted_counts(xs, count, int(name.split("-")[1]))
                else:
                    data = differential(xs, count, drift, name == "per reading")
                predicted = internal(xs, data)
                stats[name][0] += sum(a == b for a, b in zip(predicted, truth))
                stats[name][1] += int(predicted == truth)
                stats[name][2] += int(-1 in predicted)
        print("new trials" if new else "original trials")
        print("correct labels, complete lists, abstained lists")
        for name, counts in stats.items():
            print(f"{name:16s}", *counts)


if __name__ == "__main__":
    experiment()
