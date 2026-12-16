"""Rank unlabeled positive energies by how poorly earlier energies explain them.

Fixed rule drafted using the W2024 H2(16)O table. Use score_split(x) with
positive distinct integers in any common unit. Return the proposed indices
in increasing-energy order (zero-based), the ranked finite scores and the
split index. No vibrational labels or number of modes are arguments.

Rule 'pair' uses two previous energies, allowing a repeat. Rule 'closure'
allows any sum of two or more earlier energies with repetition. The latter
uses a list of reachable sums, so it is intended for small, sparse spectra.
"""
from bisect import bisect_left
from fractions import Fraction


def score_split(x, rule="pair"):
    if rule not in ("pair", "closure"):
        raise ValueError("expected pair or closure")
    if len(x) < 3 or x[0] <= 0 or any(a >= b for a, b in zip(x, x[1:])):
        raise ValueError("need at least three distinct, increasing positive levels")
    if not all(isinstance(y, int) for y in x):
        raise TypeError("give integer multiples of a common unit")
    # In closure mode a first-energy multiple is within x[0] of every
    # later target. For pairs alone, 2*x[-2] can be necessary.
    stop = x[-1] + x[0] if rule == 'closure' else 2*x[-2]
    scores = []
    sums = set()
    previous = {0}
    for i, y in enumerate(x):
        if i:
            options = sorted(sums)
            j = bisect_left(options, y)
            residual = min(abs(w-y) for w in options[max(j-1, 0):j+1])
            scores.append((Fraction(residual, y), i))
        if rule == "pair":
            sums.update(y+v for v in x[:i+1] if y+v <= stop)
        else:
            new = set()
            for v in previous:
                for a in range(v+y, stop+1, y):
                    new.add(a)
                    if a != y:
                        sums.add(a)
            previous.update(new)
    scores.sort()
    gap = lambda j: scores[j][0] - scores[j-1][0]
    cut = max(range(1, len(scores)), key=gap)
    if not gap(cut):
        raise ValueError("no distinct finite scores")
    proposal = sorted([0] + [i for _, i in scores[cut:]])
    return proposal, scores, cut
