#!/usr/bin/env python3
"""Cross-check the finite probe against literal sublattices and all Hall settings.

Uses NumPy, spglib and the direct HNF generator from the cubic experiment.
The optional directory for comparing published totals contains b300783.txt
(hexagonal) and b300784.txt (primitive tetragonal) from OEIS.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
import csv
from functools import lru_cache
from pathlib import Path
import sys

import numpy as np
import spglib

from check_cubic_supercells import hnf
from space_group_cells import first_settings, hall_operations
from supercell_probes import Probe, RULES, adj, fixed, index_six, mul


def scans(probe, n):
    """Counts invariant under changes of primitive basis and operation labels."""
    marks, exact = probe.counts(n)
    return sorted((probe.rules[h], len(h), len(probe.above[h]), marks[h], exact[h])
                  for h in probe.groups)


def abstract(rule):
    return rule.split("_")[0]


def test_basis(probe):
    b = ((1, -5, 7), (0, 1, -2), (0, 0, 1))
    altered = tuple(mul(adj(b), mul(r, b)) for r in reversed(probe.elements))
    other = Probe.from_matrices(altered)
    for n in (2, 3, 4, 12, 18, 24, 27, 64, 10935):
        assert scans(probe, n) == scans(other, n)
    scramble = [(73*i+7) % 91 for i in range(91)]
    images = []
    for a in probe.elements:
        row = [0]*91
        for j, k in enumerate(index_six(a)):
            row[scramble[j]] = scramble[k]
        images.append(row)
    measured = Probe.from_permutations(probe.table, images)
    assert measured.rules == probe.rules and measured.elements is None


def catalogue():
    grouped, distinct = defaultdict(list), {}
    for h in range(1, 531):
        kind = spglib.get_spacegroup_type(h)
        elements = hall_operations(h)
        if elements not in distinct:
            distinct[elements] = Probe.from_matrices(elements)
        probe = distinct[elements]
        grouped[kind.arithmetic_crystal_class_number].append((h, kind, probe))
    assert set(grouped) == set(range(1, 74)) and len(first_settings()) == 230
    for key, entries in sorted(grouped.items()):
        hall, kind, probe = entries[0]
        for h, data, other in entries[1:]:
            if other is not probe:
                for n in (2, 3, 4, 6, 8, 12, 18, 24, 27, 64, 10935):
                    assert scans(probe, n) == scans(other, n), (key, hall, h, n)
        test_basis(probe)
        yield key, hall, kind, len(entries), probe


def direct(n, probes):
    h = np.array(list(hnf(n)), dtype=np.int64)
    u, v, w = h.transpose(2, 0, 1)
    inverse = np.stack((np.cross(v, w), np.cross(w, u), np.cross(u, v)), axis=1)
    assert np.all((u*inverse[:, 0]).sum(axis=1) == n)
    unscaled = np.gcd.reduce(h.reshape(-1, 9), axis=1) == 1
    masks = (np.ones(len(h), dtype=bool), unscaled)

    @lru_cache(maxsize=None)
    def fixed_by(g):
        # Where are the coordinates of all three rotated vectors integral?
        return np.all((inverse @ np.array(g, dtype=np.int64) @ h) % n == 0, axis=(1, 2))

    tests = 0
    for key, _, _, _, probe in probes:
        flags = np.zeros(len(h), dtype=np.int64)
        for i, g in enumerate(probe.elements):
            flags |= fixed_by(g).astype(np.int64) << i
        for remove, mask in enumerate(masks):
            values, freq = np.unique(flags[mask], return_counts=True)
            observed = dict(zip(map(int, values), map(int, freq)))
            marks, exact = probe.counts(n, bool(remove))
            for group in probe.groups:
                bits = sum(1 << x for x in group)
                count = observed.get(bits, 0)
                total = sum(k for b, k in observed.items() if b & bits == bits)
                assert (count, total) == (exact[group], marks[group]), (
                    n, key, probe.rules[group], remove, count, total, exact[group], marks[group])
                tests += 1
            full, _ = probe.profile(n, bool(remove))
            assert full == int(mask.sum()) == sum(exact.values())
    return len(h), int(unscaled.sum()), tests


def collisions(probes, limit, unscaled=False):
    reps = {q.rules[q.groups[-1]]: q for *_, q in probes}
    assert set(reps) == set(RULES)
    shape = {k: Counter((abstract(g), g) for g in q.rules.values()) for k, q in reps.items()}

    def same(marks, a, b):
        return marks[a] == marks[b]

    def valuation(n, p):
        ans = 0
        while n % p == 0:
            ans += 1
            n //= p
        return ans

    count = 0
    for n in range(1, limit+1):
        by_rule = {k: fixed(k, n, unscaled) for k in RULES}
        marks = {k: (abstract(k), sorted((h, by_rule[r]) for (h, r), amount in parts.items()
                                        for _ in range(amount))) for k, parts in shape.items()}
        a, b = valuation(n, 2), valuation(n, 3)
        assert same(marks, "C2_s", "C2_n") == (a == 0)
        assert same(marks, "D2_F", "D2_I") == (a in (0, 2))
        assert same(marks, "D3_plus", "D3_minus") == (b in (0, 2) if unscaled else b % 2 == 0)
        assert same(marks, "C3_s", "C3_n") == (b == 0 or unscaled and b >= 4)
        ok = a not in (0, 2) and (b in (1, 3) if unscaled else b % 2 == 1)
        assert (len({(x, tuple(y)) for x, y in marks.values()}) == 24) == ok, n
        count += ok
    return count


def published(directory):
    for seq, group in ((300783, 191), (300784, 123)):
        probe = Probe.from_matrices(hall_operations(first_settings()[group]))
        entries = (directory/("b"+str(seq)+".txt")).read_text().splitlines()
        table = [tuple(map(int, s.split())) for s in entries if s.strip() and not s.startswith("#")]
        assert [n for n, _ in table] == list(range(1, len(table)+1))
        assert len(table) >= {300783: 1000, 300784: 56}[seq]
        for n, count in table:
            assert sum(probe.profile(n)[1].values()) == count, (seq, n)
        print(seq, "matched", len(table), "totals", file=sys.stderr)


def run():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=32)
    parser.add_argument("--collisions", type=int, default=4096)
    parser.add_argument("--tables", type=Path)
    args = parser.parse_args()
    if not 1 <= args.through <= 128 or args.collisions < 24:
        parser.error("choose --through in 1..128 and --collisions >= 24")
    rows = list(catalogue())
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("arithmetic_class", "symbol", "settings", "example_hall", "group",
                    "effective", "subgroups", "types", "cells6", "free6", "cells8", "free8",
                    "cells12", "free12", "cells18", "free18", "cells24", "free24"))
    for key, h, kind, number, q in rows:
        results = []
        for n in (6, 8, 12, 18, 24):
            _, a = q.profile(n)
            results.extend((sum(a.values()), a["C1"]))
        table.writerow((key, kind.arithmetic_crystal_class_symbol, number, h, kind.number,
                        q.rules[q.groups[-1]], len(q.groups), len(q.classes), *results))
    print(spglib.__version__, "settings", sum(row[3] for row in rows),
          "classes", len(rows), file=sys.stderr)
    print("Sufficient probes through", args.collisions, collisions(rows, args.collisions),
          file=sys.stderr)
    print("Unscaled sufficient probes through", args.collisions,
          collisions(rows, args.collisions, True), file=sys.stderr)
    if args.tables:
        published(args.tables)
    totals = np.zeros(3, dtype=np.int64)
    for n in range(1, args.through+1):
        totals += direct(n, rows)
        if n == args.through or n in (8, 16, 32, 64):
            print("Through", n, "HNFs per class, unscaled, subgroup checks", *totals,
                  file=sys.stderr, flush=True)


if __name__ == "__main__":
    run()
