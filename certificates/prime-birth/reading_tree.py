"""Build the complete finite decision trees and optionally replay one case.

Exact Python-integer counts are reduced to offsets before vectorization.
The ordered pool in few-readings-design.md is also used by the optional
exclude_three_cutoffs.cpp checker.
"""
from argparse import ArgumentParser
from functools import cache
from itertools import combinations
from math import isqrt, prod
from pathlib import Path
from random import Random

import numpy as np

from few_readings import P, counts, dictionary

SCHEDULES = Path(__file__).with_name("integer-cutoffs.txt")


def single_count(triple, t):
    result = 0
    for k in range(4):
        for sub in combinations(triple, k):
            x = isqrt((t*t)//prod(sub))
            result += x-x//P
    return result-t


def verify_fixed(books):
    pairs = list(combinations(range(len(books)), 2))
    assert len(pairs) == 3655
    for gap in [1, 3]:
        lines = SCHEDULES.read_text().splitlines()
        cutoffs = [int(t) for d, t in map(str.split, lines) if int(d) == gap]
        table = [[single_count(case, x) for x in cutoffs] for case in books]
        assert np.array_equal(counts(books, cutoffs), table)
        distances = [max(abs(a-b) for a, b in zip(table[i], table[j])) for i, j in pairs]
        assert min(distances) >= gap
        print("fixed", len(cutoffs), "minimum maximum difference", min(distances))


def schedule(books):
    gen = Random(73123)
    locations = [gen.randint(1, 10**19) for _ in range(4096)]
    table = counts(books, locations)
    assert np.min(table) == -4 and np.max(table) == 5
    hist = np.array([(table == n).sum(axis=0) for n in range(-4, 6)])
    bucket = int(hist.max(axis=0).min())
    alphabet = int((hist > 0).sum(axis=0).max())
    print("minimum largest bucket", bucket, "largest column alphabet", alphabet)
    assert bucket > alphabet
    return locations, table


def solve(locations, table, error, depth, breadth):
    """Test promising columns, then verify every possible reply recursively."""
    alphabet = range(int(table.min())-error, int(table.max())+error+1)
    possible = np.array([[np.abs(x-v) <= error for v in alphabet] for x in table],
                        dtype=np.uint8)
    policy = {}

    def next_cases(state, col, v):
        return tuple(i for i in state if abs(int(table[i, col])-v) <= error)

    @cache
    def can(state, h):
        if len(state) <= 1:
            return True
        if h == 0 or len(state) > (4 if error else 10)**h:
            # For radius one the adversary can always use one of -3, 0, 3, 6.
            return False
        sizes = possible[np.array(state)].sum(axis=0, dtype=np.uint8)
        worst = sizes.max(axis=0)
        if worst.min() == len(state):
            return False
        columns = ([int(worst.argmin())] if h == 1 or h > 5 or breadth == 1
                   else np.argsort(worst, kind="stable")[:breadth])
        for col in columns:
            if worst[col] >= len(state):
                break
            children = {next_cases(state, col, v) for v in alphabet}
            if all(can(s, h-1) for s in sorted(children, key=lambda a: (-len(a), a)) if s):
                policy[state, h] = int(col)
                return True
        return False

    @cache
    def certify(state, h):
        if len(state) == 1:
            return 0, 1
        col = policy[state, h]
        children = []
        seen = set()
        # Rebuild each child from the exact possible integer replies, independently
        # of the vectorized construction of the scores used to choose the column.
        for v in alphabet:
            sub = tuple(i for i in state if v in range(int(table[i, col])-error,
                                                        int(table[i, col])+error+1))
            if sub:
                assert len(sub) < len(state)
                seen.update(sub)
                children.append(certify(sub, h-1))
        assert seen == set(state)
        return 1+max(x for x, _ in children), sum(y for _, y in children)

    start = tuple(range(len(table)))
    assert can(start, depth)
    maximum, leaves = certify(start, depth)
    assert maximum <= depth
    print("adaptive", "error", error, "breadth", breadth, "depth", maximum,
          "states", certify.cache_info().currsize, "reply sequences", leaves)

    def replay(case, signs):
        state = start
        for step, h in enumerate(range(depth, 0, -1)):
            if len(state) == 1:
                break
            col = policy[state, h]
            value = int(table[case, col])+signs[step % len(signs)]
            state = next_cases(state, col, value)
            print("cutoff", locations[col], "reported offset", value, "left", len(state))
        assert state == (case,)
        print("identified recipe", state[0]+1)
    return replay


def main():
    if not __debug__:
        raise RuntimeError("use Python without -O")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--full-crosscheck", action="store_true",
                        help="recompute every pool entry by direct subset enumeration")
    parser.add_argument("--pool-file", type=Path, help="write offset bytes for C++ checker")
    parser.add_argument("--case", type=int, choices=range(1, 87), metavar="1..86")
    parser.add_argument("--errors", nargs="+", type=int, choices=(-1, 0, 1), default=[-1, 1])
    args = parser.parse_args()
    books = dictionary()
    verify_fixed(books)
    locations, table = schedule(books)
    if args.full_crosscheck:
        for row, triple in enumerate(books):
            for j, x in enumerate(locations):
                assert single_count(triple, x) == table[row, j]
        print(table.size, "pool entries independently recomputed")
    if args.pool_file:
        table.astype(np.int8).tofile(args.pool_file)
    exact = solve(locations, table, 0, 3, 1)
    solve(locations, table, 1, 9, 1)
    robust = solve(locations, table, 1, 8, 3)
    if args.case:
        exact(args.case-1, [0])
        robust(args.case-1, args.errors)


if __name__ == "__main__":
    main()
