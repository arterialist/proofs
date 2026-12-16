"""Few readings on a finite dictionary, as specified in few-readings-design.md."""
from argparse import ArgumentParser
from collections import Counter
import csv
from functools import lru_cache
from math import isqrt, prod
from pathlib import Path
from random import Random

import numpy as np

from many_prime_paths import P, Y4, levels, prime, target


FILE = Path(__file__).with_name("integer-dictionary.csv")
SIZES = [1, 4, 16, 64, 256, 1024]
HORIZONS = [10**6, 10**9, 10**12, 10**16]
is_prime = lru_cache(maxsize=None)(prime)


def dictionary():
    _, pairs = levels()
    rows = []
    with FILE.open() as f:
        for a, b, c, w, certificate in list(csv.reader(f))[1:]:
            triple = tuple(map(int, (a, b, c)))
            n, base = triple[-1], int(w)
            factors = [tuple(map(int, t.split("^"))) for t in certificate.split()]
            assert prod(q**e for q, e in factors) == n-1
            assert pow(base, n-1, n) == 1
            for q, e in factors:
                assert e > 0 and is_prime(q) and pow(base, (n-1)//q, n) != 1
            assert Y4 <= target(triple) < 2*Y4 and Y4 > 10**38
            assert P < triple[0] < triple[1] < triple[2]
            rows.append(triple)
    assert len(rows) == 86 and sorted(pairs) == [r[:2] for r in rows]
    print(len(rows), "recipes verified", flush=True)
    return rows


def counts(rows, index):
    """Exact offsets in [-8,8]. Large timestamps stay Python integers."""
    assert min(index) >= 1 and max(index) <= 10**19
    squares = [x*x for x in index]
    base = np.array([-(x//P) for x in index], dtype=np.int64)
    pieces = {}

    def component(v):
        if v not in pieces:
            if v > max_square:
                pieces[v] = 0
            else:
                values = np.fromiter((isqrt(s//v) for s in squares), dtype=np.int64)
                pieces[v] = values-values//P
        return pieces[v]

    max_square = max(squares)
    result = np.empty((len(rows), len(index)), dtype=np.int64)
    for i, (a, b, c) in enumerate(rows):
        result[i] = sum((component(v) for v in (a, b, a*b, c, a*c, b*c, a*b*c)), base)
    assert abs(result).max() <= 8
    return result.astype(np.int8)


def decode(model, noise):
    readings = model+noise
    dist = (np.sum(readings**2, axis=1)[:, None]+np.sum(model**2, axis=1)[None, :]
            - 2*(readings @ model.T))
    closest = dist <= dist.min(axis=1, keepdims=True)+1.e-8
    return int(np.count_nonzero(closest.diagonal() & (closest.sum(axis=1) == 1)))


def uniform_and_consecutive(rows):
    random = Random(73121)
    normal = np.random.default_rng(73122)
    size = max(SIZES)
    for horizon in HORIZONS:
        results = Counter()
        for _ in range(8):
            locations = [random.randint(1, horizon) for _ in range(size)]
            first = random.randint(1, horizon-size+1)
            noise = normal.standard_normal((len(rows), size))
            for kind, at in (("scattered", locations), ("block", range(first, first+size))):
                y = counts(rows, at).astype(float)
                for m in SIZES:
                    results[kind, "clean", m] += decode(y[:, :m], 0.)
                    results[kind, "sd1", m] += decode(y[:, :m], noise[:, :m])
        print(horizon, "correct of", 8*len(rows), "sizes", SIZES)
        for kind in ("scattered", "block"):
            for condition in ("clean", "sd1"):
                print(kind, condition, [results[kind, condition, m] for m in SIZES], flush=True)


def greedy(rows, save):
    rng = Random(73123)
    indices = [rng.randint(1, 10**19) for _ in range(4096)]
    y = counts(rows, indices)
    lo, hi = np.triu_indices(len(rows), k=1)
    distances = np.abs(y[lo]-y[hi])
    for threshold in (3, 1):
        available = distances >= threshold
        chosen = []
        while len(available):
            scores = available.sum(axis=0)
            i = int(scores.argmax())
            if not scores[i]:
                break
            chosen.append(indices[i])
            available = available[~available[:, i]]
        print("target", threshold, "used", len(chosen), "uncovered", len(available))
        assert len(set(chosen)) == len(chosen)
        selected = counts(rows, chosen)
        worst = np.max(abs(selected[lo]-selected[hi]), axis=1)
        assert np.count_nonzero(worst < threshold) == len(available)
        print("minimum maximum difference", worst.min())
        if save:
            with (save/f"cutoffs-{threshold}.txt").open("w") as fp:
                fp.write("".join(f"{t}\n" for t in chosen))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("use Python without -O")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--save", type=Path, help="existing directory to receive both schedules")
    parser.add_argument("--design-only", action="store_true")
    args = parser.parse_args()
    records = dictionary()
    greedy(records, args.save)
    if not args.design_only:
        uniform_and_consecutive(records)
