"""A nearest-set decoder for finite hard frequency decisions through degree 3.

See integer-code-design.md and one-noisy-record.md. Uses the original signals
and scoring rules. No additional data or dependencies beyond NumPy.
"""
from collections import Counter, defaultdict
from itertools import combinations
from math import pi, prod

import numpy as np

from integer_readings import CUT, LENGTHS, PRIMES, PROBES, add_wave, amplitudes, conditions, read

SUBSETS = [s for j in range(1, 4) for s in combinations(PRIMES, j)]
LABELS = [prod(s) for s in SUBSETS]
ALL = sorted(set(PROBES+LABELS))
PAIR_MASK = (1 << sum(len(s) <= 2 for s in SUBSETS))-1
FULL_MASK = (1 << len(SUBSETS))-1


def codebook():
    """Integer bit i represents whether the entire ith subset is included."""
    full = (1 << len(PRIMES))-1
    words = [0]*(full+1)
    words[full] = FULL_MASK
    allowed = [sum(1 << j for j, s in enumerate(SUBSETS) if p not in s) for p in PRIMES]
    for mask in range(full-1, -1, -1):
        removed = (full ^ mask) & -(full ^ mask)
        words[mask] = words[mask | removed] & allowed[removed.bit_length()-1]
    assert words[0] == 0
    return words


def nearest(words, observed, mask, scores):
    best, who = len(SUBSETS)+1, None
    for option, word in enumerate(words):
        distance = ((word ^ observed) & mask).bit_count()
        if distance < best:
            best, who = distance, option
        elif distance == best:
            who = None
    if who is None:
        return None
    roots = [p for j, p in enumerate(PRIMES) if (who >> j) & 1]
    decisions = {}
    for p in PRIMES:
        votes = sum(scores[p*p*q].imag > CUT for q in roots)
        deleted = 2*votes > len(roots)
        decisions[p] = ("?" if deleted else "R") if p in roots else ("D" if deleted else "K")
    return decisions


def cases(order, rng):
    for name, s in conditions(order, rng):
        if name in {"clean", "row"}:
            yield name, s
        if name == "row":
            full = s.copy()
            line = (1-1/order[7])/(2j*pi)
            n = np.arange(1, max(LENGTHS)+1, dtype=float)
            for p in order[2:7]:
                add_wave(full, n, order[0]*order[1]*p, -line)
            yield "row+triples", full


def run(label, permutation, noise, words):
    ordering = np.random.default_rng(permutation)
    errors = np.random.default_rng(noise)
    totals = Counter()
    mistakes = defaultdict(list)
    methods = ("vote", "nearest2", "nearest3")
    worst = 0.
    for i in range(16):
        order = ordering.permutation(PRIMES).tolist()
        truth = dict(zip(order, "R"*7+"D"+"K"*7))
        answer = sum(1 << j for j, p in enumerate(PRIMES) if truth[p] == "R")
        ideal = sum(1 << j for j, s in enumerate(SUBSETS) if all(p in order[:7] for p in s))
        assert words[answer] == ideal
        assert min((ideal ^ w).bit_count() for j, w in enumerate(words) if j != answer) == 22
        for case, signal in cases(order, errors):
            scores, check = amplitudes(signal, i == 0, ALL)
            worst = max(worst, check)
            observed = sum(1 << j for j, w in enumerate(LABELS) if -scores[w].imag > CUT)
            misses = (observed ^ ideal).bit_count()
            mistakes[case].append(misses)
            voted = read(scores)[1]
            pair = nearest(words, observed, PAIR_MASK, scores)
            triple = nearest(words, observed, FULL_MASK, scores)
            if misses <= 10:
                assert triple is not None
                assert all((truth[p] == "R") == (triple[p] in {"?", "R"}) for p in PRIMES)
            for name, predictions in zip(methods, (voted, pair, triple)):
                if predictions is None:
                    totals[case, name, "tie"] += 1
                    continue
                totals[case, name, "ok"] += sum(predictions[p] == truth[p] for p in PRIMES)
                totals[case, name, "all"] += int(predictions == truth)
    print(label, "max direct inspection error", worst)
    for case, samples in mistakes.items():
        print(case, "line errors", min(samples), max(samples), "individual", samples)
        for name in methods:
            print(name, "correct/240, full/16, ties", *(totals[case, name, metric]
                                                      for metric in ("ok", "all", "tie")))
    print(flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("use Python without -O")
    book = codebook()
    print(len(ALL), "frequencies,", len(SUBSETS), "hard decisions,", len(book), "codes", flush=True)
    run("original", 271828, 1618033, book)
    run("fresh", 314159, 1414213, book)
