"""Compare unlabeled rotational shifts with naive overtone assignments.

See rotation-response-design.md. The only columns used for prediction after
grouping are relative energy positions. Published labels score the result.
"""
import argparse
import csv
import zipfile
from collections import defaultdict
from pathlib import Path

from one_more_level import RANKS, UNIT, ORIGIN, classify, locations, source, tables

SM3 = "bb8a591837454806c15c78700b5de994c0832ed1ae6a1a348a76ce0417fa4101"
SM3_URL = ("https://mdpi-res.com/d_attachment/molecules/molecules-29-05508/"
           "article_deploy/molecules-29-05508-s001.zip")
J0 = (0, 0, 0)
J1 = tuple(locations(1))
BANDS = {"low": range(2, 11), "high": range(11, 21)}
COLUMNS = ("response", "single", "zero", "one", "nearest", "two", "prior", "guided")


def from_sm3(cache, fetch):
    path = cache / "hdops.zip"
    source.fetch_if_needed(path, SM3_URL, SM3, fetch)
    grouped = defaultdict(list)
    with zipfile.ZipFile(path) as z:
        key, = (k for k in z.namelist() if "/SM3 " in k and k.endswith(".txt"))
        buf = z.read(key)
    for raw in buf.splitlines():
        words = raw.split()
        if words and len(words[0]) == 3 and words[0].isdigit():
            lab = tuple(map(int, words[0].decode("ascii")))
            g = tuple(map(int, words[1:4]))
            grouped[g].append((source.energy(words[4].decode("ascii")), lab))
    assert sum(map(len, grouped.values())) == 1121
    assert all(len(group) == len({lab for _, lab in group}) for group in grouped.values())
    assert not any(label == ORIGIN for _, label in grouped[J0])
    grouped[J0].append((0, ORIGIN))
    return grouped


def only_positions(rows):
    energies = sorted(e for e, _ in rows)
    if len(energies) < 5 or any(a == b for a, b in zip(energies[:5], energies[1:6])):
        return None
    return tuple(e-energies[0] for e in energies[1:5])


def match(target, x):
    return min((abs(x[i-1]-target), i) for i in RANKS)


def calibrate(x0, training, coefficient, single=False):
    if not x0 or any(not x for x in training):
        return None, None
    if single:
        training = [max(training, key=lambda x: abs(x[0]-x0[0]))]
    score = []
    for i in RANKS:
        score.append(sum(match(x0[i-1]+coefficient*(x[0]-x0[0]), x)[0]
                         for x in training))
    return 2 + score.index(min(score)), tuple(score)


def transfer(x0, x, reference, coefficient):
    if reference is None or x is None:
        return None
    return match(x0[reference-1]+coefficient*(x[0]-x0[0]), x)[1]


def summary(tag, seq):
    scores = [sum(row["valid"] and row[c] == row["truth"] for row in seq)
              for c in COLUMNS]
    repaired = sum(row["valid"] and row["response"] == row["truth"] != row["prior"]
                   for row in seq)
    lost = sum(row["valid"] and row["prior"] == row["truth"] != row["response"]
               for row in seq)
    assert scores[0] - scores[-2] == repaired-lost
    print(f"{tag:17} {len(seq):3} |", *scores, "|", repaired, lost)


def evaluate(name, groups):
    x0 = only_positions(groups.get(J0, []))
    training = [only_positions(groups.get(g, [])) for g in J1]
    picked = {}
    for key, factor in zip(COLUMNS[:4], (2, 2, 0, 1)):
        rank, costs = calibrate(x0, training, factor, key == "single")
        picked[key] = (rank, factor)
        if key == "response":
            values = None if not costs else " ".join(f"{q/UNIT:.6f}" for q in costs)
    prior = classify(groups.get(J0, [])).get("truth")
    print(f"{name:10} ranks", *(i for i, a in picked.values()),
          "| reference", prior, "| costs", values)
    for band, js in BANDS.items():
        all_rows = []
        for j in js:
            for g in locations(j):
                seq = groups.get(g, [])
                x = only_positions(seq)
                if x is None:
                    continue
                guide = classify(seq)
                assert guide["state"] == "ready"
                row = {k: guide[k] for k in ("valid", "hard", "truth", "nearest", "two")}
                row.update(name=name, band=band, J=g[0], Ka=g[1], Kc=g[2], prior=prior)
                row.update({k: transfer(x0, x, r, m) for k, (r, m) in picked.items()})
                row["guided"] = transfer(x0, x, prior, 2)
                all_rows.append(row)
                yield row
        eligible = [r for r in all_rows if r["valid"]]
        print(f"{band:4} possible {sum(2*j+1 for j in js)}, usable {len(all_rows)}")
        summary(name+" "+band, eligible)
        summary("hard", [r for r in eligible if r["hard"]])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("cache", type=Path)
    p.add_argument("--fetch", action="store_true")
    p.add_argument("--csv", type=Path)
    args = p.parse_args()
    print("columns:", *COLUMNS, "| improved worsened vs J0 rank")
    records = []
    for name, groups in tables(args.cache, args.fetch):
        records.extend(evaluate(name, groups))
    records.extend(evaluate("HDO-SM3", from_sm3(args.cache, args.fetch)))
    if args.csv:
        with args.csv.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(records[0]))
            w.writeheader()
            w.writerows(records)


if __name__ == "__main__":
    main()
