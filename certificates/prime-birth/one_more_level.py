"""Use one or two later count comparisons to resolve a low energy assignment.

Only the first four positive energies and a callable answering a yes/no
question enter decide(). Units are integer ten-billionths of inverse cm.
See one-more-level-design.md for the fixed comparison and data selection.
"""
import argparse
import bz2
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

import spectral_recovery_check as source

UNIT = source.UNIT
RANKS = (2, 3, 4)
SPECIES = {
    # zero-based Ka column in each .states file, followed by Kc
    "HDO": 11, "SiH2": 10, "H2S": 7, "H2-17O": 5, "H2-18O": 5
}
FIRST = {(0, 2, 0), (1, 0, 0), (0, 0, 1)}
NEXT = {(0, 3, 0), (1, 1, 0), (0, 1, 1)}
ORIGIN = (0, 0, 0)
BEND = (0, 1, 0)
TWICE = (0, 2, 0)


def models(x, kind="quadratic"):
    """Return predictions for levels five to seven under three hypotheses."""
    b = x[0]
    result = {}
    for i in RANKS:
        first = {"quadratic": 3*(x[i-1]-b), "harmonic": 3*b,
                 "linear": b+x[i-1]}[kind]
        result[i] = tuple(sorted([first]+[b+x[j-1] for j in RANKS if j != i]))
    return result


@dataclass(frozen=True)
class Answer:
    second_is_repeat: bool | None
    rank: int | None
    # Entries are (twice cutoff, required count after x4, gap, bit).
    queries: tuple


def decide(x, ask, kind="quadratic"):
    """ask(c,k) gives a bit. Are at least k later energies <= c/2?"""
    y = models(x, kind)
    a, lo, hi = (y[i][0] for i in RANKS)
    assert lo <= hi
    if lo <= a <= hi:
        return Answer(None, None, ())
    other = lo if a < lo else hi
    if a+other <= 2*x[-1]:
        return Answer(None, None, ())
    test = ask(a+other, 1)
    q1 = (a+other, 1, abs(other-a), test)
    if test == (a < other):
        return Answer(True, 2, (q1,))
    k = max(range(3), key=lambda t: abs(y[3][t]-y[4][t]))
    left, right = y[3][k], y[4][k]
    if left == right or left+right <= 2*x[-1]:
        return Answer(False, None, (q1,))
    test = ask(left+right, k+1)
    q2 = (left+right, k+1, abs(left-right), test)
    return Answer(False, 3 if test == (left < right) else 4, (q1, q2))


def reader(later):
    def ask(twice_cutoff, k):
        return len(later) >= k and 2*later[k-1] <= twice_cutoff
    return ask


def locations(J):
    for ka in range(J+1):
        for kc in (J-ka, J+1-ka):
            if kc <= J:
                yield (J, ka, kc)


def tables(root, fetch):
    """Load the original pinned releases using the earlier verifier."""
    source.load_water(root, fetch)
    groups = defaultdict(list)
    for line in (root / "W2024_energy_levels.txt").read_text().splitlines():
        s = line.split()
        if s and s[0].isdigit():
            v = tuple(map(int, s[:3]))
            key = tuple(map(int, s[3:6]))
            groups[key].append((source.energy(s[6]), v))
    yield "W2024", groups
    for name, rot in SPECIES.items():
        stem, sha, vib, length = source.EXO[name]
        _, iso, tag = stem.split("/")
        base = f"{iso}__{tag}.states.bz2"
        file = root / "exo" / base
        source.fetch_if_needed(file, f"https://www.exomol.com/db/{stem}/{base}", sha, fetch)
        groups, empirical = defaultdict(list), defaultdict(list)
        with bz2.open(file, "rt") as f:
            for index, line in enumerate(f, 1):
                s = line.split()
                assert int(s[0]) == index
                spin = int(s[3])
                if not 0 <= spin <= 20:
                    continue
                if set(s[rot:rot+2]) & {"*", "NaN"}:
                    continue  # This energy has no integer rotational group.
                key = (spin, int(s[rot]), int(s[rot+1]))
                # Keep unlabeled vibrations in the queried energy list.
                label = tuple(-1 if t in ("*", "NaN") else int(t) for t in s[vib:vib+3])
                item = (source.energy(s[1]), label)
                groups[key].append(item)
                if "Ma" in s:
                    empirical[key].append(item)
        assert index == length
        yield name, groups
        if name == "H2S":
            yield name+"-Ma", empirical


def classify(group):
    """A row of the evaluation. Labels enter only in scoring."""
    rows = sorted(group)
    if len(rows) < 5:
        return {"state": "short"}
    if any(a[0] == b[0] for a, b in zip(rows[:5], rows[1:6])):
        return {"state": "ties"}
    x = tuple(r[0]-rows[0][0] for r in rows[1:5])
    later = tuple(r[0]-rows[0][0] for r in rows[5:])
    assert all(a < b for a, b in zip((0,)+x, x))
    observe = reader(later)
    y = models(x)
    chosen = decide(x, observe)
    harmonic = decide(x, observe, "harmonic")
    assert decide(x, observe, "linear") == Answer(None, None, ())
    missing = decide(x, reader(later[1:]))
    gap = {i: abs(x[i-1]-2*x[0]) for i in RANKS}
    nearest = min(gap, key=gap.get)
    hard = sum(10*d <= x[0] for d in gap.values()) >= 2
    errors = {}
    if len(later) >= 3:
        for i in RANKS:
            errors[i] = max(abs(u-v) for u, v in zip(y[i], later[:3]))
    fit = min(errors, key=errors.get) if errors else None
    labels = tuple(r[1] for r in rows[:8])
    valid = labels[:2] == (ORIGIN, BEND) and set(labels[2:5]) == FIRST
    truth = labels.index(TWICE) if valid else None
    complete = valid and set(labels[5:8]) == NEXT
    row = {"state": "ready", "valid": valid, "complete": complete, "hard": hard,
           "truth": truth, "two": 2, "nearest": nearest, "fitted": fit,
           "first": chosen.second_is_repeat, "choice": chosen.rank,
           "missing": missing.second_is_repeat, "after_loss": missing.rank,
           "h_first": harmonic.second_is_repeat, "harmonic": harmonic.rank,
           "reads": len(chosen.queries), "has3": bool(errors)}
    # A sufficient geometric check. No probability model is assumed.
    if complete and chosen.queries:
        worst = errors[truth]
        row["cert_first"] = 2*worst < chosen.queries[0][2]
        row["cert_both"] = (row["cert_first"] and
                            (truth == 2 or (len(chosen.queries) == 2 and
                                            2*worst < chosen.queries[1][2])))
        if row["cert_first"]:
            assert chosen.second_is_repeat == (truth == 2)
        if row["cert_both"]:
            assert chosen.rank == truth
    if valid and chosen.queries:
        row["q1_times2"] = chosen.queries[0][0]
        row["margin_times2"] = chosen.queries[0][2]
        row["q1_answer"] = chosen.queries[0][3]
    if chosen.queries and len(chosen.queries) == 2:
        row["q2_times2"] = chosen.queries[1][0]
        row["k2"] = chosen.queries[1][1]
        row["q2_answer"] = chosen.queries[1][3]
    return row

def score(rows, column, bit=False):
    def good(r):
        if not r["valid"] or r[column] is None:
            return False
        if not bit:
            return r[column] == r["truth"]
        value = r[column]
        return (value if isinstance(value, bool) else value == 2) == (r["truth"] == 2)
    return sum(map(good, rows))


def report(name, groups):
    original = classify(groups.get((0, 0, 0), []))
    prior = original.get("truth")
    for tag, js in (("dev", (0,)), ("low", range(1, 11)), ("high", range(11, 21))):
        r = []
        for j in js:
            for key in locations(j):
                entry = classify(groups.get(key, []))
                entry.update(name=name, band=tag, J=j, Ka=key[1], Kc=key[2], prior=prior)
                r.append(entry)
                yield entry
        all_inputs = [z for z in r if z["state"] == "ready"]
        main = [z for z in all_inputs if z["valid"]]
        good = [z for z in main if z["complete"]]
        hard = [z for z in main if z["hard"]]
        bad = [z for z in main if not z["complete"]]
        print(f"{name:10} {tag:4} groups {len(r)} status {dict(Counter(z['state'] for z in r))}")
        for label, g in (("main", main), ("hard", hard), ("complete", good), ("incomplete", bad)):
            if not g:
                continue
            print(f"{label:12} {len(g):3}", "bit",
                  *(score(g, k, True) for k in
                    ("first", "two", "nearest", "fitted", "h_first", "prior", "missing")),
                  "rank", *(score(g, k) for k in
                            ("choice", "two", "nearest", "fitted", "harmonic", "prior", "after_loss")),
                  "changes", sum(z["first"] != z["missing"] for z in g),
                  "abstain", sum(z["first"] is None for z in g),
                  sum(z["choice"] is None for z in g), sum(not z["has3"] for z in g),
                  "cert", sum(z.get("cert_first", False) for z in g),
                  sum(z.get("cert_both", False) for z in g))


def selftest():
    """Exhaust small nondegenerate cases with a strict one-unit margin."""
    checked = 0
    from itertools import combinations, product
    for x in combinations(range(1, 20), 4):
        assert decide(x, reader([]), "linear").queries == ()
        for i, expected in models(x).items():
            if expected[0] <= x[-1]+1:
                continue
            for delta in product((-1, 1), repeat=3):
                perturbed = sorted(a+b for a, b in zip(expected, delta))
                z = decide(x, reader(perturbed))
                if z.queries and z.queries[0][2] > 2:
                    assert z.second_is_repeat == (i == 2)
                    if i == 2 or (len(z.queries) == 2 and z.queries[1][2] > 2):
                        assert z.rank == i
                        checked += 1
    assert checked > 0
    print("small checks", checked)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("cache", type=Path, nargs="?")
    p.add_argument("--fetch", action="store_true")
    p.add_argument("--csv", type=Path)
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    if args.self_test:
        selftest()
    if args.cache is None:
        if not args.self_test:
            p.error("give a cache directory or use --self-test")
        return
    print("bit and rank order: proposed, two, nearest, fitted, harmonic, J0, missing")
    print("abstain: proposed first, proposed rank, fit | cert: first, full path")
    entries = []
    for name, series in tables(args.cache, args.fetch):
        entries.extend(report(name, series))
    if args.csv:
        keys = list(dict.fromkeys(k for row in entries for k in row))
        with args.csv.open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(entries)


if __name__ == "__main__":
    main()
