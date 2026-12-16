#!/usr/bin/env python3
"""Exact minimax checks for noisy readings of a nondecreasing sequence.

Use integers or fractions.Fraction for the quantities in the analytic formulas.
No packages beyond the Python 3.10+ standard library are needed.
"""

from fractions import Fraction
from functools import lru_cache
from heapq import heappop, heappush
from itertools import combinations_with_replacement
from math import ceil


def cost(n, k):
    """Number of positions whose odd part is strictly less than 2*k."""
    return min(t*k + (n >> t) for t in range(n.bit_length()+1))


def threshold(span, width, error):
    if width >= span:
        return 0
    if width <= 2*error:
        raise ValueError("Below or at the noise floor, use the boundary rules.")
    return ceil(Fraction(span-width, width-2*error))


def minimax_width(n, budget, span, error):
    """Exact maximum ambiguity achievable at this budget."""
    if not 0 <= budget <= n or n < 1 or min(span, error) < 0:
        raise ValueError("Bad inputs")
    if span <= 2*error:
        return span
    if budget == n:
        return 2*error
    k = max((budget - (n >> t))//t for t in range(1, n.bit_length()+1))
    return 2*error + Fraction(span - 2*error, k+1)


def schedule(n, span, error, read):
    """Yield (zero-based index, reading, guaranteed width) for every budget.

    read(i) must respect the assumed error bound on one monotone signal.
    The third field is a certificate for this transcript. It can be loose.
    """
    if n < 1 or span < 0 or error < 0:
        raise ValueError("Bad inputs")
    queue = []
    measured = 0

    def push(start, end, low, high):
        if start < end:
            if low > high:
                raise ValueError("Inconsistent range")
            heappush(queue, (low-high, start, end, low, high))

    push(0, n, 0, span)
    while queue:
        _, start, end, low, high = heappop(queue)
        p = start + (1 << ((end-start).bit_length()-1)) - 1
        y = read(p)
        a, b = max(low, y-error), min(high, y+error)
        if a > b:
            raise ValueError("Inconsistent reading")
        measured = max(measured, b-a)
        push(start, p, low, b)
        push(p+1, end, a, high)
        yield p, y, max(measured, -queue[0][0] if queue else 0)


def posterior(n, span, error, log):
    """Exact marginal bands, including all readings outside a query's subtree."""
    low, high = [0]*n, [span]*n
    for i, y in log:
        low[i] = max(low[i], y-error)
        high[i] = min(high[i], y+error)
    for i in range(1, n):
        low[i] = max(low[i], low[i-1])
    for i in reversed(range(n-1)):
        high[i] = min(high[i], high[i+1])
    if any(a > b for a, b in zip(low, high)):
        raise ValueError("Inconsistent record")
    return low, high


def verify_recurrence(max_n=120, max_k=24):
    # Exhaust every first index and every split of the remaining difficulty.
    dp = [[0]*(max_k+1) for _ in range(max_n+1)]
    for n in range(1, max_n+1):
        pivot = 1 << (n.bit_length()-1)
        for k in range(1, max_k+1):
            values = [1+max(dp[p-1][r]+dp[n-p][k-r] for r in range(k+1))
                      for p in range(1, n+1)]
            dp[n][k] = min(values)
            odd = sum(j//(j & -j) < 2*k for j in range(1, n+1))
            assert dp[n][k] == odd == cost(n, k) == values[pivot-1], (n, k)
    print("Recurrence and pivot checks:", max_n*max_k)


def finite_game(n, span, error, width):
    """Independent finite-grid game. No recurrence on k or sorted replies.

    Each world is a whole integer sequence. Represent subsets of worlds
    by bitsets. Branch on *every* possible integer sensor output. A repeat
    can never help in this worst-case game, as the last reply can recur.
    """
    world = list(combinations_with_replacement(range(span+1), n))
    answers, low_masks, high_masks = [], [], []
    for i in range(n):
        masks = [0]*(span+1)
        for j, h in enumerate(world):
            masks[h[i]] |= 1 << j
        answers.append([sum(masks[max(0, y-error):y+error+1])
                        for y in range(-error, span+error+1)])
        low_masks.append([sum(masks[:x+1]) for x in range(span-width)])
        high_masks.append([sum(masks[x+width+1:]) for x in range(span-width)])

    @lru_cache(maxsize=None)
    def play(remaining, positions):
        if not any(remaining & a and remaining & b for i in positions
                   for a, b in zip(low_masks[i], high_masks[i])):
            return 0
        best = len(positions)
        for i in positions:
            rest = tuple(j for j in positions if j != i)
            worst = 0
            for mask in answers[i]:
                if mask & remaining:
                    worst = max(worst, 1+play(remaining & mask, rest))
                    if worst >= best:
                        break
            best = min(best, worst)
        return best

    assert width >= 2*error
    result = play((1 << len(world))-1, tuple(range(n)))
    states = play.cache_info().currsize
    play.cache_clear()
    return result, len(world), states


def check_finite():
    # A coarse finite grid can make the problem easier than the continuous
    # one. Include cases where both have the same answer and where they differ.
    cases = [(5, 4, 0, 1), (6, 3, 1, 2), (6, 5, 1, 4), (5, 6, 1, 3),
             (4, 8, 1, 4), (5, 14, 1, 6), (5, 7, 2, 5), (4, 4, 2, 4)]
    print("n span noise width / grid continuous / worlds game_states")
    for n, span, e, w in cases:
        grid, worlds, states = finite_game(n, span, e, w)
        bound = next(b for b in range(n+1) if minimax_width(n, b, span, e) <= w)
        assert grid <= bound
        if w > 2*e:
            assert bound == cost(n, threshold(span, w, e))
        print(n, span, e, w, "/", grid, bound, "/", worlds, states)


def check_schedule():
    n, span, error = 5, 6, 1
    bounds = [minimax_width(n, b, span, error) for b in range(n+1)]
    seen = 0
    for h in combinations_with_replacement(range(span+1), n):
        for signs in range(1 << n):
            def read(i):
                return h[i] + (error if signs & (1 << i) else -error)

            log = []
            for index, y, width in schedule(n, span, error, read):
                log.append((index, y))
                low, high = posterior(n, span, error, log)
                assert all(a <= v <= b for a, v, b in zip(low, h, high))
                assert max(b-a for a, b in zip(low, high)) <= width <= bounds[len(log)]
                seen += 1
            assert len(set(i for i, _ in log)) == n
    print("Individual stopping points:", seen)


if __name__ == "__main__":
    verify_recurrence()
    check_finite()
    check_schedule()
    for b in (0, 9, 10, 19, 35, 1023):
        print("Budget", b, "width", minimax_width(1023, b, 2, Fraction(1, 10)))
