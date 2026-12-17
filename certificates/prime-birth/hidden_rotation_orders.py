#!/usr/bin/env python3
"""Construct the paired actions and verify return moments by exact arithmetic."""
import csv
from fractions import Fraction
from itertools import product
from math import prod
import sys

from check_joint_fixed_bound import abelian, subgroups


def prepare(r):
    """List (stabilizer bit mask, number of states with that exact stabilizer)."""
    d = 1 << r
    ranks, dim = subgroups(abelian(*([2]*r)))
    assert dim == r
    diff = {}
    n = 2*prod(1+(1 << j) for j in range(1, r))
    for h in ranks:
        codim = r-ranks[h]
        states = 2*(-1)**codim*2**(codim*(codim-1)//2)
        assert abs(states) % (d//h.bit_count()) == 0
        diff[h] = states
    assert sum(diff.values()) == 0 and sum(map(abs, diff.values())) == 2*n
    for k in ranks:
        mark = sum(num for h, num in diff.items() if k & h == k)
        assert mark == (2 if k.bit_count() == d else 0)
    return n, diff


def actions(r, diff, side):
    """Build the actual translation permutations on each disjoint coset set."""
    d = 1 << r
    result = [[] for _ in range(d)]
    for h, num in diff.items():
        if side*num < 0:
            continue
        coset = [min(g ^ x for x in range(d) if h & (1 << x)) for g in range(d)]
        reps = sorted(set(coset))
        lookup = {rep: j for j, rep in enumerate(reps)}
        for _ in range(abs(num)//len(reps)):
            offset = len(result[0])
            for g in range(d):
                result[g].extend(offset+lookup[coset[a ^ g]] for a in reps)
    n = len(result[0])
    assert all(sorted(row) == list(range(n)) for row in result)
    return result


def verify_actual(r, diff):
    # Heat evolution at time log(2), one unit coupling for each basis
    # involution, plus a unit coupling to the floating center.
    d = 1 << r
    power_sums = []
    mu = [(5**(r-x.bit_count())*3**x.bit_count()) for x in range(d)]
    for side in (1, -1):
        pr = actions(r, diff, side)
        n = len(pr[0])
        returns = [sum(mu[x] for x in range(d) if pr[x][j] == j)
                   for j in range(n)]
        # Each entry is (1/(2n)) + raw/(2*8^r).
        power_sums.append([sum((8**r+n*q)**k for q in returns) for k in range(r+1)])
    assert power_sums[0][:-1] == power_sums[1][:-1]
    delta = power_sums[0][-1]-power_sums[1][-1]
    if r <= 4:
        # Independently expand over all ordered tuples and test the basis condition.
        rhs = 0
        for xs in product(range(1, d), repeat=r):
            span = {0}
            for x in xs:
                span.update([v ^ x for v in span])
            if len(span) == d:
                rhs += prod(mu[x] for x in xs)
        assert delta == 2*rhs*n**r
    return Fraction(delta, n*(2*n*8**r)**r)


def basis_signatures(r, diff):
    # Return bits for the r independent generators, from stabilizer membership.
    cells = [0]*(1 << r)
    for h, weight in diff.items():
        key = sum(1 << j for j in range(r) if h & (1 << (1 << j)))
        cells[key] += weight
    assert cells == [2*(-1)**(r-k.bit_count()) for k in range(1 << r)]
    return sum(map(abs, cells))//2


def run():
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("order", "states", "subspaces", "first_heat_gap_log2",
                  "permutation_tv", "passive_sup_tv"))
    for r in range(2, 7):
        n, diff = prepare(r)
        assert basis_signatures(r, diff) == 2**r
        beta = prod(1-Fraction(1, 2**k) for k in range(1, r+1))
        gap = verify_actual(r, diff)
        assert 0 < gap < 2*beta/n
        out.writerow((r, n, len(diff), f"{float(gap):.13g}",
                      str(Fraction(2**r, n)), str(2**r*beta/n)))


if __name__ == "__main__":
    run()
