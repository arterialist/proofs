"""Score compressed delay decisions against the three reference choices."""
import argparse
import csv
from math import isfinite
from pathlib import Path

from room_delay import METHODS

REFERENCES = ("geometry", "onset", "full")


def score(group, key, label=None):
    values = []
    for ref in REFERENCES:
        e = [abs(row[ref]-row[key]) for row in group]
        values.extend([sum(v <= 2 for v in e), sum(v > 8 for v in e)])
    print(f"{label or key:>12}", len(group), *values)


def compare(path, expected):
    with path.open() as f:
        records = list(csv.DictReader(f))
    rows = [{k: v if k == "config" else float(v) for k, v in r.items()} for r in records]
    assert len(rows) == 240*len(expected) and all(r["config"][0] in expected for r in rows)
    assert all(isfinite(r[k]) for r in rows for k in REFERENCES)
    print("Speakers", expected, "Answers and (within 2, above 8) vs", *REFERENCES)
    for method in (*METHODS, "onset"):
        score([r for r in rows if isfinite(r[method])], method)
    for name in ("all6", "peaks"):
        group = [r for r in rows if isfinite(r[name])]
        if name == "all6":
            assert all(isfinite(r["peaks"]) for r in group)
        print("Matched coverage for", name)
        score(group, name)
        for base in ("pooled", "five", "random", "individual"):
            s = sorted(rows, key=lambda r: -r[base+"_gap"])[:len(group)]
            score(s, "pooled" if base == "individual" else base, base)
        if name == "all6":
            print("Fallback. Changed at all, by more than 2, by more than 8:",
                  *(sum(abs(r[name]-r["full"]) > size for r in group) for size in (0, 2, 8)))
            for ref in REFERENCES[:2]:
                gains = sum(abs(r[name]-r[ref]) <= 2 < abs(r["full"]-r[ref]) for r in group)
                losses = sum(abs(r["full"]-r[ref]) <= 2 < abs(r[name]-r[ref]) for r in group)
                print(ref, "gains", gains, "losses", losses)
    print("Six faults per pair. Original broadband reference. Answers, within 2, above 8, all six.")
    for key in METHODS[:3]:
        e = [[abs(r[key+"_"+str(i)]-r["full"]) for i in range(6)] for r in rows]
        errs = [v for a in e for v in a]
        print(key, sum(map(isfinite, errs)), sum(v <= 2 for v in errs), sum(v > 8 for v in errs),
              sum(all(v <= 2 for v in a) for a in e))
    print("all6 by setup (config, answers, within 2 vs geometry, onset, full)")
    for name in sorted(set(r["config"] for r in rows)):
        block = [r for r in rows if r["config"] == name and isfinite(r["all6"])]
        print(name, len(block), *(sum(abs(r["all6"]-r[k]) <= 2 for r in block) for k in REFERENCES))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("first", type=Path)
    parser.add_argument("transfer", type=Path)
    args = parser.parse_args()
    compare(args.first, "01")
    compare(args.transfer, "2")
