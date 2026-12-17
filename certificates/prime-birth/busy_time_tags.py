#!/usr/bin/env python3
"""Follow-up stress comparison on all three bursts. See when-the-counter-fills-up.md.

Every device reply fits in 28 bits. The wraparound variant can supply two
different types of reply. It needs extra storage. No real device was tested.
"""

import argparse
from bisect import bisect_left
from collections import Counter
import csv
from itertools import combinations_with_replacement
from pathlib import Path
import sys

import paired_time_tags as p
import time_direction as arrow
import time_tag_readout as first

RADIX = p.CAP+1
LIMIT = 65535


def wrap_device(reader, times, radix=RADIX, limit=LIMIT):
    """Store the low word plus positions of the wraps of the count field.

    Sparse backing is used only to simulate reads at arbitrary cutoffs.
    """
    n, q = reader.n, reader.q
    assert radix*q*q+limit < p.FULL
    assert list(times) == sorted(times) and all(0 <= t < n for t in times)
    words, wraps = [0], []
    a = b = 0
    for r, t in enumerate(times, 1):
        if r > limit:
            break
        block, x = divmod(t, q)
        a = (a+x) % q
        b = (b+x*x+block) % q
        residue = r % radix
        words.append((residue*q+a)*q+b)
        if not residue:
            wraps.append(t)

    def answer(i, kind):
        assert 0 < i <= n and kind in ("root", "low", "high")
        if kind == "root":
            assert i == n
            if len(times) > limit:
                return p.FULL
            if wraps:
                return radix*q*q+len(times)
        if kind == "high":
            return bisect_left(wraps, i)
        return words[bisect_left(times, i)]

    return answer


def wrap_recover(reader, device, radix=RADIX, limit=LIMIT):
    """Supply a virtual full-precision prefix to the original decoder.

    Keep the known positions and exact counts in sorted order. At each
    split, the two nearest queried positions bound the new count.
    """
    q2 = reader.q**2
    known = [0]
    count = {0: 0}
    calls = 0

    def ask(i, kind):
        nonlocal calls
        calls += 1
        w = device(i, kind)
        assert 0 <= w <= p.FULL
        return w

    def exact(i):
        k = bisect_left(known, i)
        assert i not in count
        if i == reader.n:
            assert len(known) == 1
            w = ask(i, "root")
            if w == p.FULL:
                return -1
            if w >= radix*q2:
                r = w-radix*q2
                w = ask(i, "low")
                assert r % radix == w//q2
            else:
                r = w//q2
        else:
            w = ask(i, "low")
            lo, hi = count[known[k-1]], count[known[k]]
            r = lo+(w//q2-lo) % radix
            if r+radix <= hi:
                r = radix*ask(i, "high")+w//q2
            assert lo <= r <= hi
        assert 0 <= r <= limit
        known.insert(k, i)
        count[i] = r
        return r*q2+w % q2

    result, positions, rounds = reader.recover(exact, sentinel=-1, capacity=limit)
    assert positions <= calls <= 2*positions
    return result, positions, calls-positions, rounds


def check():
    trials = 0
    for q, n in ((3, 8), (5, 11)):
        reader = p.PairReader(n, 2, q)
        for radix in (2, 3, 5):
            for r in range(8):
                for times in combinations_with_replacement(range(n), r):
                    d = wrap_device(reader, times, radix, 6)
                    got, a, b, _ = wrap_recover(reader, d, radix, 6)
                    assert got == (list(times) if r <= 6 else None)
                    assert b == 0 if r < radix or r > 6 else b >= 1
                    trials += 1
    reader = p.PairReader()
    for r in (128, 129, 130, 257, 258, 259, 2048, 2049, LIMIT, LIMIT+1):
        for t in ([0]*r, [p.N-1]*r, [i*p.N//r for i in range(r)]):
            result, _, _, _ = wrap_recover(reader, wrap_device(reader, t))
            assert result == (t if r <= LIMIT else None)
    print("Small tests:", trials, "Boundary tests: 30", file=sys.stderr)


FIELDS = ("frames", "events", "peak", "empty", "overflow", "affected", "old_reads",
          "old_hybrid_bits", "large_reads", "wrap_positions", "extra_words",
          "extra_frames", "total_reads", "wrap_bits", "total_wraps", "max_wraps",
          "all_rice_bits", "same_tick_extras", "neighbor_before", "neighbor_after")


def score(rows):
    ticks = [t for t, _ in rows]
    stats = Counter(events=len(ticks), same_tick_extras=len(ticks)-len(set(ticks)))
    for (a, x), (b, y) in zip(rows, rows[1:]):
        if b-a <= 4:
            stats["neighbor_before"] += int(y == 127)
            stats["neighbor_after"] += int(x == 127)
    small = p.PairReader()
    large = p.PairReader(cap=2048, q=359)
    for times in p.frames(ticks):
        r = len(times)
        stats.update(frames=1, empty=int(not r), total_wraps=r//RADIX)
        stats["max_wraps"] = max(stats["max_wraps"], r//RADIX)
        stats["peak"] = max(stats["peak"], r)
        old, x, _ = small.recover(small.device(times))
        if r >= RADIX:
            assert old is None and x == 1
            stats.update(overflow=1, affected=r, old_hybrid_bits=28+32+14*r)
        else:
            assert old == times
            stats.update(old_reads=x, old_hybrid_bits=28*x)
        new, y, _ = large.recover(large.device(times))
        got, a, b, _ = wrap_recover(small, wrap_device(small, times))
        assert new == got == times
        if r < RADIX:
            assert b == 0 and a == x
        packed = p.rice(times, count_bits=16)
        assert p.unrice(packed, count_bits=16) == times
        stats.update(large_reads=y, wrap_positions=a, extra_words=b,
                     extra_frames=int(b > 0), total_reads=a+b, wrap_bits=28*(a+b),
                     all_rice_bits=len(packed))
    return tuple(stats[k] for k in FIELDS)


def main():
    par = argparse.ArgumentParser(description=__doc__)
    par.add_argument("folder", type=Path)
    par.add_argument("--fetch", action="store_true")
    par.add_argument("--check", action="store_true")
    args = par.parse_args()
    if args.check:
        check()
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("burst", "detector")+FIELDS)
    for burst, base, bundle in arrow.FILES:
        for name in bundle:
            raw = first.get_data(args.folder, name, args.fetch, base=base, digests=bundle)
            rows, _ = arrow.records(raw, burst)
            out.writerow((burst, name.split("_")[2])+score(rows))
            sys.stdout.flush()


if __name__ == "__main__":
    main()
