#!/usr/bin/env python3
"""Read 810 signs from the Maryland sweep experiment, in six bands of 135 each.

Only the reader is calibrated, on the first ten configurations of two particular
campaigns. Its threshold is specific to those settings. No external packages.
"""
import sys


def count_adjacent(bits):
    count = 0
    seen = 0
    previous = None
    for i, bit in enumerate(bits):
        if bit not in (0, 1) or i >= 810:
            raise ValueError("expected six bands of 135 bits")
        if i % 135 and previous == bit:
            count += 1
        previous = bit
        seen = i+1
    if seen != 810:
        raise ValueError("expected exactly 810 bits")
    return count


def encode(real_samples):
    """Read 143 real samples per band, spaced by 7 MHz. Emit bend signs."""
    ring = [0.]*8
    it = iter(real_samples)
    for band in range(6):
        for j in range(143):
            try:
                new = next(it)
            except StopIteration:
                raise ValueError(f"missing input in band {band+1}") from None
            if j >= 8:
                yield int(ring[j % 8]-2*ring[(j-4) % 8]+new >= 0)
            ring[j % 8] = new
    if any(True for _ in it):
        raise ValueError("too many input samples")


if __name__ == "__main__":
    text = "".join(sys.stdin.read().split())
    a = count_adjacent(int(bit) for bit in text)
    print(a, "of 804 adjacent pairs agree")
    print("high loss" if a >= 638 else "low loss")
