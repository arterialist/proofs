"""Exact one-use check for the pair rule in spectral_building_blocks.

A level may help explain many different sums. A specific unordered pair of
predecessor indices (j,k), including j=k, can explain at most one output.
This is a separate, exploratory method developed after the HDO example.
No spectral labels are passed to either calculation. Uses numpy for sorting.
"""
from bisect import bisect_left
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache

import numpy as np


def candidate_stream(levels, target, sorted_sums, larger):
    """Enumerate pairs of predecessors in increasing absolute residual."""
    x = levels[target]
    high = bisect_left(sorted_sums, x)
    low = high - 1
    while low >= 0 or high < len(sorted_sums):
        if high == len(sorted_sums) or (
                low >= 0 and x - int(sorted_sums[low]) <= int(sorted_sums[high]) - x):
            k = low
            low -= 1
        else:
            k = high
            high += 1
        if larger[k] < target:
            yield k, Fraction(abs(int(sorted_sums[k]) - x), x)


def make_graph(levels):
    """Compute the initial rank split, then retain sufficient pairs per target."""
    n = len(levels)
    if n < 3 or levels[0] <= 0 or any(a >= b for a, b in zip(levels, levels[1:])):
        raise ValueError("expected a sorted list of distinct positive levels")
    if not all(isinstance(y, int) for y in levels) or levels[-1] >= 2**62:
        raise ValueError("need integer labels in [1, 2**62)")
    v = np.array(levels, dtype=np.int64)
    left, right = np.triu_indices(n-1)
    m = v[left] + v[right]
    order = np.argsort(m, kind="stable")
    s = m[order]
    big = right[order]
    source = [None] + [candidate_stream(levels, i, s, big) for i in range(1, n)]
    graph = [{} for _ in range(n)]
    ranked = []
    for i in range(1, n):
        k, d = next(source[i])
        graph[i][k] = d
        ranked.append((d, i))
    ranked.sort()
    gap = lambda j: ranked[j][0] - ranked[j-1][0]
    cut = max(range(1, len(ranked)), key=gap)
    if not gap(cut):
        raise ValueError("no distinct finite scores")
    ceiling = (ranked[cut][0]+ranked[cut-1][0])/2
    initial = sorted([0]+[i for _, i in ranked[cut:]])
    for i in initial:
        graph[i].clear()

    # Build a maximum matching by alternating paths. Only ask for another
    # edge when testing all previously revealed edges did not suffice.
    owner = {}
    partner = {}

    def next_allowed(i):
        if source[i] is None:
            return None
        for k, score in source[i]:
            if score > ceiling:
                break
            graph[i][k] = score
            return k
        source[i] = None
        return None

    def walk(roots, augment):
        todo = list(roots)
        found = set(todo)
        parent = {}
        for i in todo:
            known = iter(list(graph[i]))
            while True:
                k = next(known, None)
                if k is None:
                    k = next_allowed(i)
                    if k is None:
                        break
                if k in parent:
                    continue
                parent[k] = i
                if k not in owner:
                    assert augment
                    while k is not None:
                        j = parent[k]
                        owner[k] = j
                        before = partner.get(j)
                        partner[j] = k
                        k = before
                    return None
                j = owner[k]
                if j not in found:
                    found.add(j)
                    todo.append(j)
        return found

    for i in initial:
        source[i] = None
    for i in range(1, n):
        if graph[i]:
            walk([i], True)
    # Take the full alternating closure of the unmatched targets. Every
    # adjacent pair is occupied by this region, and the remaining targets
    # all have matches outside it. A maximum matching must use every one
    # of these adjacent pairs here. Optimization of which targets remain
    # unmatched is therefore local to this exhausted region.
    region = walk([i for i in range(n) if i not in partner], False)
    assert len(region) - len({k for i in region for k in graph[i]}) == n - len(partner)
    return initial, ranked, cut, {i: graph[i] for i in sorted(region)}


def components(graph):
    neighbor = defaultdict(list)
    for i, row in graph.items():
        for k in row:
            neighbor[k].append(i)
    visited = set()
    for i in graph:
        if i not in visited:
            group = [i]
            visited.add(i)
            for vertex in group:
                for k in graph[vertex]:
                    for j in neighbor[k]:
                        if j not in visited:
                            visited.add(j)
                            group.append(j)
            yield sorted(group)


def component_optimum(graph, group):
    """Minimize (number of unmatched targets, sum of relative residuals).

    Return also the union and intersection of unmatched index sets over
    all minimizers. Decompose first so the exact recursion is small.
    """
    @lru_cache(None)
    def solve(j, used):
        if j == len(group):
            return (0, Fraction(0)), frozenset(), frozenset()
        i = group[j]
        (m, e), intersection, union = solve(j+1, used)
        best = m+1, e
        intersection = intersection | {i}
        union = union | {i}
        for k, score in graph[i].items():
            if k in used:
                continue
            (m, e), ask, may = solve(j+1, used | {k})
            cost = m, e+score
            if cost < best:
                best, intersection, union = cost, ask, may
            elif cost == best:
                intersection = intersection & ask
                union = union | may
        return best, intersection, union
    return solve(0, frozenset())


def recover(levels):
    initial, ranked, cut, graph = make_graph(levels)
    sure, possible = [], []
    for group in components(graph):
        _, yes, maybe = component_optimum(graph, group)
        sure.extend(yes)
        possible.extend(maybe)
    return initial, sorted(sure), sorted(possible), ranked, cut
