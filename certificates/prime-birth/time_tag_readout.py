#!/usr/bin/env python3
"""Replay weighted and ordinary prefix queries on three Fermi GBM TTE files.

No detector is controlled. This is a simulation from archived event times.
The parser is specific to hash-checked FITS files in the two replays.
Python 3.10+, standard library only. Run without -O.
"""

import argparse
from bisect import bisect_right
from collections import Counter
import csv
from hashlib import sha256
from itertools import accumulate, combinations_with_replacement
from pathlib import Path
from struct import iter_unpack
import sys
from urllib.request import urlopen

BASE = ("https://heasarc.gsfc.nasa.gov/FTP/fermi/data/gbm/bursts/"
        "2017/bn170817529/current/")
DIGESTS = {name: digest for digest, name in (line.split() for line in """
a07085f5ed8d35ce6ee884456f77c134231d3544153633f389ca1eacc0631351  glg_tte_n1_bn170817529_v00.fit
583503c5d2ea432029b64a39f988bc3dccea26ae5b33ee54825669fa11336a85  glg_tte_n2_bn170817529_v00.fit
f099e0ad9752df71f5e86390114591227c510ddf048452d94cfff592e0f67ce2  glg_tte_n5_bn170817529_v00.fit
""".strip().splitlines())}


def get_data(directory, name, fetch, *, base=BASE, digests=DIGESTS):
    path = directory/name
    if not path.is_file() and fetch:
        directory.mkdir(parents=True, exist_ok=True)
        with urlopen(base+name, timeout=90) as response:
            data = response.read()
        if sha256(data).hexdigest() != digests[name]:
            raise ValueError(f"Download digest mismatch for {name}")
        with path.open("xb") as f:
            f.write(data)
    data = path.read_bytes()
    if sha256(data).hexdigest() != digests[name]:
        raise ValueError(f"File digest mismatch for {name}")
    return data


def timestamps(raw, burst="170817529"):
    # All six have a 5760-byte EVENTS header and the same layouts.
    start = 14400
    spec = {}
    for i in range(start, 20160, 80):
        card = raw[i:i+80].decode("ascii")
        if card.startswith("END "):
            break
        if card[8:10] == "= ":
            spec[card[:8].strip()] = card[10:].split("/")[0].strip().strip("'").strip()
    assert spec["EXTNAME"] == "EVENTS" and spec["OBJECT"] == "GRB"+burst
    assert spec["TTYPE1"] == "TIME" and spec["TUNIT1"] == "s"
    assert spec["TZERO1"] == spec["TRIGTIME"] and "TSCAL1" not in spec
    assert spec["TFORM1"] == "1D" and spec["TFORM2"] == "1I"
    assert spec["TTYPE2"] == "PHA" and int(spec["NAXIS1"]) == 10
    n = int(spec["NAXIS2"])
    tick = []
    for t, channel in iter_unpack(">dh", raw[20160:20160+10*n]):
        assert 0 <= channel < 128
        j = round(t*500000)
        assert abs(t*500000-j) < .042
        tick.append(j)
    assert len(tick) == n and tick == sorted(tick)
    return tick


def offset(n, cap):
    """Weights are C+j at zero-based slot j, for up to cap events."""
    return (cap-1)*(n-1)+1


def query_device(times, n, cap, sign):
    """Return a black box for replay. Represent observations in hundredths.

    The function below, not either decoder, has access to the original list.
    The pattern of errors is specified without inspecting the answers.
    """
    assert len(times) <= cap
    assert not times or 0 <= times[0] <= times[-1] < n
    c = offset(n, cap)
    totals = list(accumulate((c+j for j in times), initial=0))

    def measure(i):
        z = totals[bisect_right(times, i)]
        return 100*z + sign*(24 if i % 2 == 0 else -24)

    return measure


def legal_splits(first, last, middle, r, moment):
    """Possible (left count, first possible left moment, last one)."""
    for a in range(1, r+1):
        b = r-a
        low = max(first*a, moment-b*last)
        high = min(middle*a, moment-b*(middle+1))
        if low <= high:
            yield a, low, high


def reply_rank(first, last, middle, r, moment, left_count, left_sum):
    """Encode the pair and independently decode the resulting rank."""
    ranges = list(legal_splits(first, last, middle, r, moment))
    rank, size = None, 0
    for a, low, high in ranges:
        if a == left_count:
            assert low <= left_sum <= high
            rank = size+left_sum-low
        size += high-low+1
    assert rank is not None and 0 <= rank < size
    decoded = rank
    for a, low, high in ranges:
        length = high-low+1
        if decoded < length:
            assert a == left_count and low+decoded == left_sum
            return (size-1).bit_length()
        decoded -= length
    raise AssertionError("Rank outside reply range")


def root_rank(n, cap, count, moment):
    def before(r):
        return r + (n-1)*r*(r-1)//2

    rank = before(count) + moment
    size = before(cap+1)
    assert 0 <= rank < size
    lo, hi = 0, cap+1
    while hi-lo > 1:
        mid = (lo+hi)//2
        if before(mid) <= rank:
            lo = mid
        else:
            hi = mid
    assert lo == count and rank-before(lo) == moment
    return (size-1).bit_length()


def weighted(n, cap, measure):
    """Recover all timestamps including ties from scalar prefixes.

    measure(i) returns 100 times a noisy measurement through slot i,
    with less than a quarter of one integer weight unit of error.
    """
    c = offset(n, cap)
    queries, bits = 0, 0
    out = []
    deepest = 0

    def visit(first, last, before, through, depth):
        nonlocal deepest, queries, bits
        deepest = max(deepest, depth)
        if through is None:
            queries += 1
            through = measure(last)
        value = (through-before+50)//100
        count = min(cap, value//c)
        moment = value-count*c
        assert 0 <= count <= cap and first*count <= moment <= last*count
        if depth == 1:
            bits += root_rank(n, cap, count, moment)
        if not count:
            return 0
        middle, rem = divmod(moment, count)
        if count == 1 or middle == last or (middle == first and rem == 0):
            assert rem == 0
            out.extend([middle]*count)
            return count
        queries += 1
        cut = measure(middle)
        left = (cut-before+50)//100
        left_count = min(cap, left//c)
        bits += reply_rank(first, last, middle, count, moment,
                           left_count, left-c*left_count)
        # If every event is on the left, all must equal the mean.
        if left == value:
            assert rem == 0
            out.extend([middle]*count)
            return count
        a = visit(first, middle, before, cut, depth+1)
        b = visit(middle+1, last, cut, through, depth+1)
        assert a > 0 and b > 0 and a+b == count
        return count

    total = visit(0, n-1, 0, None, 1)
    assert total == len(out) and queries <= max(total, 1)
    return out, queries, deepest, bits


def ordinary(n, cap, measure):
    """Exact prefix counts, evenly bisected. Count reply bits in two ways."""
    count_bits = cap.bit_length()
    queries, variable_bits = 1, count_bits
    found = []
    stack = [(0, n-1, 0, measure(n-1))]
    while stack:
        first, last, prior, through = stack.pop()
        r = through-prior
        if r == 0:
            continue
        if first == last:
            found.extend([first]*r)
            continue
        cut = (first+last)//2
        mid = measure(cut)
        queries += 1
        # In the active interval the count on the left can be 0 through r.
        variable_bits += r.bit_length()
        stack.append((cut+1, last, mid, through))
        stack.append((first, cut, prior, mid))
    return found, queries, variable_bits


def self_check():
    # Also check arbitrary multiplicities, full and empty frames, and
    # both directions of alternating near-limit reading errors.
    trials = 0
    for n in range(2, 10):
        for cap in (1, 2, 3, 6):
            for r in range(cap+1):
                for t in combinations_with_replacement(range(n), r):
                    for sign in (-1, 1):
                        got, q, _, _ = weighted(n, cap, query_device(t, n, cap, sign))
                        assert tuple(got) == t and q <= max(1, r)
                        trials += 1
    print("Exhaustive small cases:", trials, file=sys.stderr)


def score(ticks, n, cap, sign=1):
    start = ticks[0]//n
    frames = [[] for _ in range(ticks[-1]//n-start+1)]
    for tick in ticks:
        group, slot = divmod(tick, n)
        frames[group-start].append(slot)
    largest = max(map(len, frames))
    if largest > cap:
        raise ValueError(f"Capacity {cap} exceeded by {largest}. No clipping allowed.")
    stats = Counter()
    max_depth = 0
    for times in frames:
        actual, q, depth, ranked = weighted(n, cap, query_device(times, n, cap, sign))
        assert actual == times
        plain, p, variable = ordinary(n, cap, lambda i: bisect_right(times, i))
        assert plain == times
        max_depth = max(max_depth, depth)
        stats.update({"weighted": q, "plain": p, "conditional": variable, "ranked": ranked,
                      "empty": int(not times)})
    unit = (cap*(offset(n, cap)+n-1)).bit_length()
    size = cap.bit_length()
    direct = (n-1).bit_length()*len(ticks)+size*len(frames)
    return (len(ticks), len(ticks)-len(set(ticks)), n, cap, len(frames),
            largest, stats["empty"], stats["weighted"], stats["plain"], max_depth,
            unit, stats["weighted"]*unit, stats["plain"]*size, stats["conditional"], stats["ranked"],
            direct)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("--fetch", action="store_true")
    p.add_argument("--self-check", action="store_true")
    args = p.parse_args()
    if args.self_check:
        self_check()
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("detector", "events", "extra_ties", "slots", "capacity", "frames",
                    "peak", "empty", "weighted_queries", "count_queries", "max_depth",
                    "weighted_word_bits", "weighted_bits", "count_bits",
                    "adaptive_count_bits", "adaptive_weighted_bits", "list_bits"))
    for name in DIGESTS:
        raw = get_data(args.folder, name, args.fetch)
        ticks = timestamps(raw)
        for n, cap in ((16384, 128), (4096, 64), (65536, 256)):
            row = score(ticks, n, cap)
            table.writerow((name.split("_")[2],) + row)


if __name__ == "__main__":
    main()
