"""Exact leave-one-out predictions of a monotone one-dimensional threshold.

Fixed false positive and false negative costs. Each record has a score and
a binary label. No fitting of scores, polarity or penalties within the fold.
Ties must remain together. The rule can select either extreme of the set of
all empirical minimizers, or randomize equally between those extremes.
"""

from collections import Counter
from dataclasses import dataclass
from itertools import groupby, product
from math import gcd
from typing import NamedTuple


class Errors(NamedTuple):
    fp_left: int
    fn_left: int
    fp_right: int
    fn_right: int

    def doubled_loss(self, fp=1, fn=1):
        return fp*(self.fp_left+self.fp_right)+fn*(self.fn_left+self.fn_right)


def groups(records):
    for _, same in groupby(sorted(records), key=lambda row: row[0]):
        counts = Counter(v for _, v in same)
        if counts.keys()-{0, 1}:
            raise ValueError("Labels must be zero or one")
        yield counts[0], counts[1]


def costs(fp, fn):
    if not all(isinstance(c, int) and c > 0 for c in (fp, fn)):
        raise ValueError("Weights must be positive integers, scale rationals first")
    d = gcd(fp, fn)
    return fp//d, fn//d


def leave_one_out(records, fp=1, fn=1):
    """Two passes after sorting, any fixed positive rational cost ratio."""
    fp, fn = costs(fp, fn)
    table = list(groups(records))
    if not table:
        raise ValueError("Need a nonempty sample")
    neg = sum(n for n, _ in table)
    value = best = 0
    for n, p in table:
        value += fn*p-fp*n
        best = min(best, value)
    # Start with the all-positive rule. For each tolerance, record the
    # largest number of errors of the given kind in the permitted set.
    def visits():
        v = passed_pos = 0
        remaining_neg = neg
        yield v-best, remaining_neg, passed_pos
        for n, p in table:
            v += fn*p-fp*n
            remaining_neg -= n
            passed_pos += p
            yield v-best, remaining_neg, passed_pos
    left_fp = left_fn = right_fp = right_fn = 0
    for excess, false_pos, false_neg in visits():
        if excess <= fp:
            left_fp = max(left_fp, false_pos)
        if excess < fp:
            right_fp = max(right_fp, false_pos)
        if excess < fn:
            left_fn = max(left_fn, false_neg)
        if excess <= fn:
            right_fn = max(right_fn, false_neg)
    return Errors(left_fp, left_fn, right_fp, right_fn)


@dataclass(frozen=True)
class Block:
    """Mergeable record of consecutive score groups for unit errors.

    Index 0 gives both extremes among best cuts, index 1 gives both
    extremes within one error of best. Sizes include repeated scores.
    No tie may cross a join. Empty blocks serve as identities.
    """
    size: int = 0
    end: int = 0
    low: int = 0
    left: tuple = (0, 0)
    right: tuple = (0, 0)

    @classmethod
    def group(cls, n, p):
        if min(n, p) < 0:
            raise ValueError("Negative count")
        size, end = n+p, p-n
        left = tuple(size if end < -j else 0 for j in (0, 1))
        right = tuple(size if end <= j else 0 for j in (0, 1))
        return cls(size, end, min(0, end), left, right)

    def then(self, other):
        low = min(self.low, self.end+other.low)
        left, right = [], []
        for j in (0, 1):
            a, b = j+low-self.low, j+low-self.end-other.low
            left.append(self.left[a] if a >= 0 else self.size+other.left[b])
            right.append(self.size+other.right[b] if b >= 0 else self.right[a])
        return Block(self.size+other.size, self.end+other.end, low, tuple(left), tuple(right))

    def train(self):
        return (self.size-self.end)//2+self.low

    def loo_twice(self):
        w0, w1 = [b-a for a, b in zip(self.left, self.right)]
        sides = (self.left[0] != self.left[1])+(self.right[0] != self.right[1])
        assert (w0+w1+sides) % 2 == 0
        return 2*self.train()+(w0+w1+sides)//2


def slow(records, fp=1, fn=1):
    """Explicitly remove each labeled record and try every surviving cut.

    At a missing score the left extreme accepts everything strictly above
    its last rejected value. The right extreme accepts from its first
    accepted value onward. An empty fit allows both constant predictions.
    """
    out = [0]*4
    for i, (held, y) in enumerate(records):
        train = records[:i]+records[i+1:]
        scores = sorted({x for x, _ in train})
        best = float("inf")
        for j in range(len(scores)+1):
            a = scores[j-1] if j else float("-inf")
            b = scores[j] if j < len(scores) else float("inf")
            loss = sum(fp if label == 0 and v > a else fn if label and v <= a else 0
                       for v, label in train)
            if loss < best:
                left = held > a
            if loss <= best:
                right = held >= b
                best = loss
        out[y] += left != y
        out[2+y] += right != y
    return Errors(*out)


def walk_tests():
    cases = 0
    for length in range(1, 8):
        for delta in product((0, 1), repeat=length-1):
            scores = [0]
            for inc in delta:
                scores.append(scores[-1]+inc)
            for labels in product((0, 1), repeat=length):
                sample = list(zip(scores, labels))
                pieces = [Block.group(n, p) for n, p in groups(sample)]
                unit = Block()
                for item in pieces:
                    unit = unit.then(item)
                for i in range(len(pieces)+1):
                    prefix = suffix = Block()
                    for part in pieces[:i]:
                        prefix = prefix.then(part)
                    for part in pieces[i:][::-1]:
                        suffix = part.then(suffix)
                    assert prefix.then(suffix) == unit
                for fp, fn in ((1, 1), (1, 10), (3, 2), (2, 7)):
                    got = leave_one_out(sample, fp, fn)
                    assert got == slow(sample, fp, fn)
                    if fp == fn:
                        assert got.doubled_loss() == unit.loo_twice()
                    cases += 1
    print("Thresholds, both endpoint policies, all tie patterns through seven:", cases)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Need assertions")
    walk_tests()
