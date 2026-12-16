"""Follow-up to scale_probe_experiment.py testing systematic scale errors.

Keep systems, cutoff locations, predictions and classifier fixed. Apply the
same multiplicative offset to all probes, leaving the base readings alone.
No added noise. These tests were chosen after seeing the original scores.
"""
from random import Random
from scale_probe_experiment import (
    PROBES, X, BATCHES, DEN, ROUNDS, count_table, infer,
)


def shifted_counts(xs, count, bits):
    multiplier = (2**bits + 1)**2
    return [[count(x*x) for x in xs]] + [
        [count((factor * multiplier * x*x) >> (2*bits)) for x in xs]
        for p in PROBES for factor in (p*p, p)
    ]


def experiment():
    systems = Random(81091)
    readings = Random(99173)
    shifts = (60, 56, 52, 48, 44, 40, 32, 24, 16)
    stats = {k: [0, 0, 0, 0, 0.0, 0.0] for k in shifts}
    n = max(BATCHES)
    for _ in range(ROUNDS):
        draw = systems.sample(PROBES, 7)
        deleted, roots = draw[:3], draw[3:]
        truth = [1 if p in deleted else 2 if p in roots else 0 for p in PROBES]
        xs = [readings.randrange(X*DEN, 2*X*DEN) for _ in range(n)]
        count = count_table(deleted, roots)
        for bits, record in stats.items():
            c = shifted_counts(xs, count, bits)
            guesses, pairs = infer(xs, c, [None]*len(c), 0)
            for i, (y, guess) in enumerate(zip(truth, guesses)):
                record[y] += int(y == guess)
                if y == 1:
                    record[4] += pairs[i][0]
                if y == 2:
                    record[5] += pairs[i][1]
            record[3] += int(guesses == truth)
    print("relative error, correct ordinary/removed/root, total, lists, mean removed and root correlations")
    for bits, (o, d, r, full, a, b) in stats.items():
        print(f"2^-{bits}  {o:3d} {d:3d} {r:3d}  {o+d+r:3d}  {full:2d}  "
              f"{a/(3*ROUNDS):+.4f}  {b/(4*ROUNDS):+.4f}")


if __name__ == "__main__":
    experiment()
