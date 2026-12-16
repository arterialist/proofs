"""One pilot reading per channel. Stress-test stable and changing gains.

Inputs and nominal factors are the same as in scale_probe_experiment.py.
A separate gain is attached to each column, including the reference. Nominal
square roots are evaluated by exact squaring in the generating instrument.
The optional quantization rounds the commanded ratio compensating the gain.
"""
from random import Random
from scale_probe_experiment import PROBES, X, BATCHES, DEN, ROUNDS, count_table, infer

BASE = 1 << 60


def read(count, gain, factor, xs, ratio, jitter=None):
    """Read the specified channel at sqrt(factor) * x * numerator/denominator."""
    u, v = ratio
    out = []
    divisor = (BASE*v)**2
    for x in xs:
        g = gain
        if jitter is not None:
            g += jitter.randint(-(1 << 20), 1 << 20)
        out.append(count(factor*(x*g*u)**2 // divisor))
    return out


def commands(reference, channel, mode):
    if mode == "off":
        return 1, 1
    if mode in ("exact", "jitter"):
        return reference, channel
    # Nearest multiple of 2^-mode, ties up. Nominal prime scales are exact.
    d = 1 << mode
    return (2*d*reference + channel)//(2*channel), d


def experiment():
    systems, locations = Random(415015), Random(155257)
    draw_g, drift = Random(70521), Random(25174)
    factors = (1, *(f for p in PROBES for f in (p*p, p)))
    stats = {m: [0, 0] for m in ("off", "exact", 56, 48, 40, "jitter")}
    n = max(BATCHES)
    for _ in range(ROUNDS):
        draw = systems.sample(PROBES, 7)
        count = count_table(draw[:3], draw[3:])
        truth = [1 if p in draw[:3] else 2 if p in draw[3:] else 0 for p in PROBES]
        xs = [locations.randrange(X*DEN, 2*X*DEN) for _ in range(n)]
        gains = [draw_g.randint(3*BASE//4, 5*BASE//4) for _ in factors]
        # A single command of X at each channel, including the reference.
        pilots = [read(count, g, 1, [X*DEN], (1, 1))[0] for g in gains]
        for mode, pair in stats.items():
            data = [read(count, g, f, xs, commands(pilots[0], pilot, mode),
                         drift if mode == "jitter" else None)
                    for g, f, pilot in zip(gains, factors, pilots)]
            guess, _ = infer(xs, data, [None]*len(data), 0)
            pair[0] += sum(a == b for a, b in zip(guess, truth))
            pair[1] += int(guess == truth)
    print("correction or bits, correct labels, complete lists")
    for mode, pair in stats.items():
        print(f"{str(mode):8s}", *pair)


if __name__ == "__main__":
    experiment()
