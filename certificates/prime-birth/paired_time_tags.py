#!/usr/bin/env python3
"""Two remainders for time tags. Simulated readout of six archived files.

Python 3.10+, standard library only. Do not use -O. See
building-blocks/successor-and-division/a-second-test-of-the-event-counter.md
for the prediction and definitions fixed before inspecting GRB 090510 times.
"""

import argparse
from bisect import bisect_right
from collections import Counter
import csv
from itertools import combinations_with_replacement
from math import isqrt
from pathlib import Path
import sys

import time_tag_readout as linear

SECOND_BASE = ("https://heasarc.gsfc.nasa.gov/FTP/fermi/data/gbm/bursts/"
               "2009/bn090510016/current/")
SECOND = {name: digest for digest, name in (line.split() for line in """
dcc6e36de53af8bb73d29f34f698b9dc5e522935d2b2928c23cbd3a857677a4f  glg_tte_n1_bn090510016_v00.fit
872394c1477b6c5ec356521e71ba8d8b0592aff9f3730f7f0cbef7718cd187e7  glg_tte_n2_bn090510016_v00.fit
651d360d0f1f5fdd5e66a3d64a68bf7814566141774fb7735294de94031d7351  glg_tte_n5_bn090510016_v00.fit
""".strip().splitlines())}
N, CAP, Q = 16384, 128, 1367
FULL = (1 << 28) - 1


class PairReader:
    """Prefix includes all slots strictly below a requested length 1..n."""

    def __init__(self, n=N, cap=CAP, q=Q):
        assert 2 < q and q % 2 and all(q % d for d in range(2, isqrt(q)+1))
        assert 0 < n <= q*q and 0 < cap and (cap+1)*q*q <= FULL
        self.n, self.cap, self.q = n, cap, q
        # Table of square roots for this small public grid. Either sign works.
        self.root = {j*j % q: j for j in range((q+1)//2)}

    def device(self, times):
        """Simulate a memory. Only this function is given the true events."""
        q = self.q
        assert all(0 <= t < self.n for t in times)
        assert list(times) == sorted(times)
        a, b = 0, 0
        words = [0]
        for k, t in enumerate(times, 1):
            if k > self.cap:
                break
            block, x = divmod(t, q)
            a = (a + x) % q
            b = (b + x*x + block) % q
            word = (k*q+a)*q+b
            assert 0 < word < FULL
            words.append(word)

        def read(stop):
            assert 0 < stop <= self.n
            i = bisect_right(times, stop-1)
            return words[i] if i <= self.cap else FULL

        return read

    def pair(self, block, first, second):
        q = self.q
        d = self.root[(2*(second-2*block)-first*first) % q]
        inv = (q+1)//2
        a, b = (first+d)*inv % q, (first-d)*inv % q
        return block*q + min(a, b), block*q + max(a, b)

    def recover(self, read, *, sentinel=FULL, capacity=None):
        """Return the sorted expansion, total requests and dependent rounds."""
        q = self.q
        if capacity is None:
            capacity = self.cap
        queries, rounds = 1, 1
        end = read(self.n)
        if end == sentinel:
            return None, queries, rounds
        recovered = []

        def visit(lo, hi, left, right, depth):
            nonlocal queries, rounds
            c, a = divmod(right//q, q)
            j, i = divmod(left//q, q)
            count = c-j
            a, b = (a-i) % q, (right % q - left % q) % q
            assert 0 <= count <= capacity
            if not count:
                assert a == b == 0
                return
            if hi-lo == 1:
                recovered.extend([lo]*count)
                return
            if count == 1:
                t = ((b-a*a) % q)*q + a
                assert lo <= t < hi
                recovered.append(t)
                return
            first, last = lo//q, (hi-1)//q
            if first == last:
                if count == 2:
                    x, y = self.pair(first, a, b)
                    assert lo <= x <= y < hi
                    recovered.extend((x, y))
                    return
                cut = (lo+hi)//2
            else:
                cut = q*((first+last+1)//2)
            assert lo < cut < hi
            mid = read(cut)
            assert mid != sentinel
            queries += 1
            rounds = max(rounds, depth+1)
            visit(lo, cut, left, mid, depth+1)
            visit(cut, hi, mid, right, depth+1)

        visit(0, self.n, 0, end, 1)
        assert len(recovered) == end//(q*q)
        return recovered, queries, rounds


def rice(times, count_bits=8):
    """Make a bit string and decode it, including the count and any ties.

    Prefix each gap's low k bits with a string of quotient ones and a zero.
    Use the cheapest k for the frame. Split ties in k in favor of smaller k.
    """
    assert len(times) < 1 << count_bits
    stream = f"{len(times):0{count_bits}b}"
    if times:
        gaps = [t-u for t, u in zip(times, [0]+list(times[:-1]))]
        k = min(range(15), key=lambda b: (len(gaps)*(b+1)+sum(v >> b for v in gaps), b))
        stream += f"{k:04b}"
        mask = (1 << k)-1
        for g in gaps:
            stream += "1"*(g >> k)+"0"
            if k:
                stream += f"{g & mask:0{k}b}"
    return stream


def unrice(stream, count_bits=8):
    count = int(stream[:count_bits], 2)
    p, prev = count_bits, 0
    times = []
    if count:
        k = int(stream[p:p+4], 2)
        p += 4
        for _ in range(count):
            z = stream.index("0", p)
            prev += (z-p) << k
            if k:
                prev += int(stream[z+1:z+1+k], 2)
            times.append(prev)
            p = z+1+k
    assert p == len(stream)
    return times


def frames(ticks):
    start = ticks[0]//N
    result = [[] for _ in range(ticks[-1]//N-start+1)]
    for t in ticks:
        i, j = divmod(t, N)
        result[i-start].append(j)
    return result


def linear_rounds(times, lo=0, hi=N-1):
    """Extra rounds after getting a total, counting final tie tests too."""
    if len(times) < 2:
        return 0
    cut, rem = divmod(sum(times), len(times))
    if cut == hi or (cut == lo and not rem):
        return 0
    i = bisect_right(times, cut)
    if i == len(times):
        return 1
    return 1+max(linear_rounds(times[:i], lo, cut), linear_rounds(times[i:], cut+1, hi))


FIELDS = ("frames", "events", "extra_ties", "peak", "overflow_frames",
          "overflow_events", "fallback_bits", "empty", "pair_q", "linear_q",
          "count_q", "pair_rounds", "linear_rounds", "pair_better", "pair_tied",
          "pair_worse", "pair_bits", "linear_bits", "count_bits", "pair_with_address",
          "linear_with_address", "count_with_address", "linear_rank_bits",
          "count_rank_bits", "direct_bits", "rice_bits", "rice_words", "pair_hybrid_bits",
          "linear_hybrid_bits")


def score(ticks):
    reader = PairReader()
    stats = Counter(events=len(ticks), extra_ties=len(ticks)-len(set(ticks)))
    for ts in frames(ticks):
        stats["frames"] += 1
        r = len(ts)
        stats["peak"] = max(stats["peak"], r)
        result, a, d = reader.recover(reader.device(ts))
        if r > CAP:
            assert result is None and a == d == 1
            stats.update(overflow_frames=1, overflow_events=r, fallback_bits=28+32+14*r)
            continue
        assert result == ts
        baseline, b, depth, s = linear.weighted(N, CAP, linear.query_device(ts, N, CAP, 0))
        counts, c, t = linear.ordinary(N, CAP, lambda i: bisect_right(ts, i))
        assert baseline == counts == ts
        e = 1+linear_rounds(ts)
        assert depth <= e <= depth+1
        stats["pair_rounds"] = max(stats["pair_rounds"], d)
        stats["linear_rounds"] = max(stats["linear_rounds"], e)
        packed = rice(ts)
        assert unrice(packed) == ts
        stats.update(empty=int(r == 0), pair_q=a, linear_q=b, count_q=c,
                     pair_better=int(a < b), pair_tied=int(a == b), pair_worse=int(a > b),
                     pair_bits=28*a, linear_bits=28*b, count_bits=8*c,
                     pair_with_address=42*a, linear_with_address=42*b,
                     count_with_address=22*c, linear_rank_bits=s, count_rank_bits=t,
                     direct_bits=8+14*r, rice_bits=len(packed), rice_words=(len(packed)+27)//28)
    for key in ("pair", "linear"):
        stats[key+"_hybrid_bits"] = stats[key+"_bits"] + stats["fallback_bits"]
    assert stats["pair_better"]+stats["pair_tied"]+stats["pair_worse"] == (
        stats["frames"]-stats["overflow_frames"])
    return tuple(stats[k] for k in FIELDS)


def check():
    sample = 0
    for q in (3, 5, 7):
        for n in sorted({1, q, q+1, 2*q+1, min(14, q*q)}):
            reader = PairReader(n, 5, q)
            for r in range(7):
                for t in combinations_with_replacement(range(n), r):
                    got, calls, rounds = reader.recover(reader.device(t))
                    assert got == (list(t) if r <= 5 else None)
                    assert 1 <= rounds <= calls <= n
                    assert unrice(rice(t)) == list(t)
                    sample += 1
    reader = PairReader()
    for a in range(Q):
        for b in range(a, Q):
            assert reader.pair(0, (a+b) % Q, (a*a+b*b) % Q) == (a, b)
    for t in range(N):
        assert reader.recover(reader.device([t])) == ([t], 1, 1)
    for ts in ([], [0]*CAP, [N-1]*(CAP+1), [N-1]*CAP,
               list(range(CAP)), [Q-1, Q], [Q+9, Q+9, 3*Q+2, 5*Q+7]):
        got, calls, rounds = reader.recover(reader.device(ts))
        assert got == (ts if len(ts) <= CAP else None)
        assert unrice(rice(ts)) == ts
    print(f"Checked {sample} small inputs, {Q*(Q+1)//2} pairs, "
          f"{N} singleton positions and seven edge cases.", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check:
        check()
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("trigger", "detector")+FIELDS)
    for burst, base, files in (("170817529", linear.BASE, linear.DIGESTS),
                               ("090510016", SECOND_BASE, SECOND)):
        for name in files:
            raw = linear.get_data(args.folder, name, args.fetch, base=base, digests=files)
            ticks = linear.timestamps(raw, burst)
            out.writerow((burst, name.split("_")[2])+score(ticks))
            sys.stdout.flush()


if __name__ == "__main__":
    main()
