"""Exhaust the assignments for small spectra, independent of the sparse matcher."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from random import Random

from one_use_per_combination import recover
from spectral_building_blocks import score_split


def brute(rows):
    best = None
    sure, maybe = frozenset(), frozenset()

    def search(i, unmatched, used, residual):
        nonlocal best, sure, maybe
        if best and len(unmatched) > best[0]:
            return
        if i == len(rows):
            obj = len(unmatched), residual
            if best is None or obj < best:
                best, sure, maybe = obj, unmatched, unmatched
            elif obj == best:
                sure = sure & unmatched
                maybe = maybe | unmatched
            return
        search(i+1, unmatched | {i}, used, residual)
        for pair, r in rows[i]:
            if pair not in used:
                search(i+1, unmatched, used | {pair}, residual + r)

    search(0, frozenset(), frozenset(), Fraction(0))
    return sorted(sure), sorted(maybe)


def check(x):
    original, values, cut = score_split(x)
    proposed, sure, maybe, ranked, where = recover(x)
    assert (original, values, cut) == (proposed, ranked, where)
    limit = (values[cut][0]+values[cut-1][0])/2
    rows = []
    for i, e in enumerate(x):
        admissible = []
        for j, k in combinations_with_replacement(range(i), 2):
            residual = Fraction(abs(e - x[j] - x[k]), e)
            if residual <= limit:
                admissible.append(((j, k), residual))
        rows.append(admissible)
    assert (sure, maybe) == brute(rows), x


if __name__ == "__main__":
    rng = Random(20261217)
    examples = list(combinations(range(1, 12), 5))
    for n in (3, 4, 5, 6, 7):
        examples.extend(tuple(sorted(rng.sample(range(1, 50), n))) for _ in range(120))
    tied = checked = 0
    for x in examples:
        try:
            check(x)
            checked += 1
        except ValueError as exc:
            if str(exc) != "no distinct finite scores":
                raise
            try:
                recover(x)
            except ValueError as other:
                if str(other) != str(exc):
                    raise
                tied += 1
            else:
                raise AssertionError(x)
    print("full enumeration matched", checked, "flat spectra declined", tied)
