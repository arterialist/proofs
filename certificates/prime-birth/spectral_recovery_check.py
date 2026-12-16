"""Numerical checks of unsupervised sum tests against public spectral labels.

Use 'python3 spectral_recovery_check.py CACHE --fetch' to download the public
source tables into CACHE. Without --fetch, access is local. The downloaded
files retain their original license terms. Requires Python 3.10+, numpy,
and pdftotext with the -layout flag for the D2O tables.

Sources and the experimental limitations are in the accompanying note.
"""
import argparse
import bz2
import hashlib
import re
import struct
import subprocess
import zlib
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

from one_use_per_combination import recover
from spectral_building_blocks import score_split

# The last two fields describe the v1 column (zero-based) and file size in rows.
EXO = {
    "H2-17O": ("H2O/1H2-17O/HotWat78",
               "38f9b05afa962dfcc5b5a5723f3c800cd56d047f1b9956345b6ac65089fb0544", 7, 222811),
    "H2-18O": ("H2O/1H2-18O/HotWat78",
               "f032436b1e55474cc33a01469b7cf51aff3b95373a5ca41ea7e014206b73b070", 7, 224311),
    "HDO": ("H2O/1H-2H-16O/VTT",
            "c6f63fa249601fac8d8f105f2223d72b64d0b16b685f025d219b583d0f693c23", 8, 163491),
    "H2S": ("H2S/1H2-32S/AYT2",
            "52cf071aee6af131bcf2dc950434e7e7b4756cdaf893a4a0e5fcb91d9b4cda13", 9, 220630),
    "SO2": ("SO2/32S-16O2/ExoAmes",
            "97f2ca4583640fe035f5eeb1a1dfc3227e0018837ad26887166fb3e720de7228", 7, 3270270),
    "SiH2": ("SiH2/28Si-1H2/CATS",
             "112d176a0d8f82ac258694aaa9a3c71851d512d9faafe775a5c928b042e0b2ac", 6, 593804)
}
WATER = "912e27a42e1ebab80aacd4910340d60f78a1d96e860b68fe6cbb3d925895512b"
HEAVY = "88e95cb8255d505d6d6a5ca388e4d3f45cc03184b72d1056a5b3b72ff5dec569"
UNIT = 10**10
FUND = {"100", "010", "001"}


def fetch_if_needed(dst, url, sha, fetch, water=False):
    if not dst.exists() and fetch:
        dst.parent.mkdir(exist_ok=True, parents=True)
        if water:
            # Only the energy table entry within the 2024 data archive.
            buf = subprocess.check_output(
                ["curl", "-fsSL", "--max-time", "150", "--max-filesize", "378606",
                 "--range", "133925181-134303786", url])
            assert buf[:4] == b"PK\x03\x04"
            _, _, method, _, _, crc, count, size, name, extra = struct.unpack(
                "<5H3I2H", buf[4:30])
            assert method == 8 and buf[30:30+name] == b"W2024/W2024_energy_levels.txt"
            i = 30+name+extra
            data = zlib.decompress(buf[i:i+count], -15)
            assert size == len(data) and zlib.crc32(data) == crc
        else:
            data = subprocess.check_output(
                ["curl", "-fsSL", "--max-time", "1800", "--max-filesize", "67000000", url])
        if hashlib.sha256(data).hexdigest() != sha:
            raise RuntimeError(f"Source revision differs for {url}")
        dst.write_bytes(data)
    if hashlib.sha256(dst.read_bytes()).hexdigest() != sha:
        raise RuntimeError(f"Unrecognized table {dst}")


def energy(s):
    scaled = Decimal(s)*UNIT
    assert scaled == int(scaled)
    return int(scaled)


def load_water(root, fetch):
    file = root / "W2024_energy_levels.txt"
    fetch_if_needed(file, "https://osf.io/download/4sgh7/", WATER, fetch, True)
    rows = []
    total = 0
    for line in file.read_text().splitlines():
        u = line.split()
        if u and u[0].isdigit():
            total += 1
            if u[3] == "0" and energy(u[6]) > 0:
                rows.append((energy(u[6]), "".join(u[:3])))
    assert (total, len(rows)) == (19027, 85)
    return sorted(rows)


def load_exomol(root, specimen, fetch):
    stem, sha, col, records = EXO[specimen]
    _, iso, dataset = stem.split("/")
    basename = f"{iso}__{dataset}.states.bz2"
    url = f"https://www.exomol.com/db/{stem}/{basename}"
    file = root / "exo" / basename
    fetch_if_needed(file, url, sha, fetch)
    all_rows, empirical = [], []
    with bz2.open(file, "rt") as f:
        for j, line in enumerate(f, start=1):
            fields = line.split()
            assert int(fields[0]) == j
            if fields[3] != "0" or energy(fields[1]) == 0:
                continue
            entry = energy(fields[1]), "".join(fields[col:col+3])
            all_rows.append(entry)
            if "Ma" in fields:
                empirical.append(entry)
    assert j == records
    return sorted(all_rows), sorted(empirical)


def load_deuterated(root, fetch):
    file = root / "iv.pdf"
    url = "https://planetary.aeronomie.be/ProjectDir/Publications/Tennyson_14b.pdf"
    fetch_if_needed(file, url, HEAVY, fetch)
    text = subprocess.check_output(["pdftotext", "-layout", str(file), "-"], text=True)
    a = text.index("Table 5\nMARVEL")
    b = text.index("The VBOs are grouped", a)
    chunks = [text[a:b]]
    for i in (6, 7):
        chunks.append(text[text.index(f"Table {i}", b):].split("See footnote a")[0])
    for i, (chunk, expected) in enumerate(zip(chunks, (38, 2, 14))):
        rows = []
        for line in chunk.split("\n"):
            # First table is two-column. Tables 6 and 7 use just the left column.
            columns = [line[:76], line[76:]] if i == 0 else [line[:76]]
            for field in columns:
                # Omit the bracketed, calculated entries and absent assignments.
                match = re.search(r"(?<!\d)(\d ?\d ?\d)\s{2,}(\d{1,2} ?\d{2,3}\.\d{4,})", field)
                if match:
                    lab, value = (t.replace(" ", "") for t in match.groups())
                    rows.append((energy(value), lab))
        assert len(rows) == expected and len(set(rows)) == expected
        yield f"D2-{16+i}O", sorted(rows)


def certify_closure(x, pair_scores):
    """Avoid listing huge numbers of sums on the longer tables.

    Every closure score is at most its pair score. Compute the exact small
    prefix and accept only when every possible tail below those upper bounds
    leads to the same split. A None result is an abstention.
    """
    for k in (4, 6, 8, 10, 12, 14):
        size = sum(y <= k*x[0] for y in x)
        if size < 3:
            continue
        guess, scores, cut = score_split(x[:size], "closure")
        if size == len(x):
            return guess
        max_tail = max(d for d, j in pair_scores if j >= size)
        for i in range(len(scores)):
            hi = scores[i][0]
            prev = scores[i-1][0] if i else Fraction(0)
            up = max(prev, max_tail)
            if hi <= up:
                continue
            # Adding any number of scores below 'up' can only subdivide
            # the intervals between 0, known lower scores, and 'up'.
            below = [Fraction(0)] + [v for v, _ in scores[:i]] + [up]
            above = [v for v, _ in scores[i:]]
            other = max(b-a for arr in (below, above) for a, b in zip(arr, arr[1:]))
            if hi-up > other:
                return sorted([0]+[i for _, i in scores[i:]])
    return None


def ranks(indices):
    return "-" if indices is None else ",".join(str(i+1) for i in indices)


def run_one(tag, rows):
    x, labels = zip(*rows)
    if len(rows) < 3:
        print(tag, len(rows), "too few entries")
        return
    base, sure, maybe, scores, cut = recover(x)
    alternate = certify_closure(x, scores)
    expected = [i for i, lab in enumerate(labels) if lab in FUND]
    assert len(expected) == len(set(labels[i] for i in expected))
    result = ranks(sure) if sure == maybe else f"{ranks(sure)} to {ranks(maybe)}"
    print(f"{tag:10} {len(x):4} reference {ranks(expected):8} pair {ranks(base):20} "
          f"closure {ranks(alternate):18} single-use {result}")
    if len(x) <= 100 or tag == "SiH2":
        # The direct implementation has no pair-sorting shortcut.
        assert score_split(x) == (base, scores, cut)
    if tag == "W2024":
        interactions(rows)
        low, high = scores[cut-1][0], scores[cut][0]
        gaps = sorted((scores[j][0]-scores[j-1][0] for j in range(1, len(scores))),
                      reverse=True)
        margin = gaps[0]-gaps[1]
        print("  separation", float(low), float(high), "gap margin", float(margin))
        print("  inferred energies", [x[i]/UNIT for i in base])
        # A strict sufficient margin under independent relative perturbations.
        eps = Fraction(1, 250)
        assert margin > 16*eps/(1-eps)
        assert all((1+eps)*min(x[i], x[j]) < (1-eps)*max(x[i], x[j])
                   for i in base for j in range(len(x)) if j not in base)
        bad = []
        for i, (_, label) in enumerate(rows):
            if i in expected:
                continue
            xx, yy = zip(*(rows[:i]+rows[i+1:]))
            a, b, c, vv, _ = recover(xx)
            t = [j for j, lab in enumerate(yy) if lab in FUND]
            alt = certify_closure(xx, vv)
            if a != t or b != t or c != t or alt != t:
                bad.append((label, a != t, alt != t, b != t or c != t))
        print("  nonfundamental deletions failing (pair, closure, single-use)", bad)
        assert bad == [("020", True, False, True)]


def interactions(rows):
    """Predict assigned higher levels without using them in the fit."""
    from itertools import combinations, combinations_with_replacement
    def modes(tag):
        return tuple(j for j, v in enumerate(tag) for _ in range(int(v)))
    levels = {modes(tag): y for y, tag in rows if len(tag) == 3 and tag.isdigit()}
    fit = {(i,): levels[(i,)] for i in range(3)}
    diff = {(i,j): levels[(i,j)]-fit[(i,)]-fit[(j,)]
            for i, j in combinations_with_replacement(range(3), 2)}
    err = []
    for m in combinations_with_replacement(range(3), 3):
        harmonic = sum(fit[(i,)] for i in m)
        paired = harmonic + sum(diff[p] for p in combinations(m, 2))
        err.append((abs(levels[m]-harmonic)/UNIT, abs(levels[m]-paired)/UNIT))
    print("  pair shifts", {k: round(v/UNIT, 4) for k, v in diff.items()})
    print("  triples", len(err), "improved", sum(b < a for a,b in err),
          "mean absolute errors", *(round(sum(v)/len(v), 5) for v in zip(*err)),
          "worst errors", *(round(max(v), 5) for v in zip(*err)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    run_one("W2024", load_water(args.cache, args.fetch))
    for specimen in EXO:
        all_rows, empirical = load_exomol(args.cache, specimen, args.fetch)
        run_one(specimen, all_rows)
        if empirical:
            run_one(specimen+"-Ma", empirical)
    for specimen, rows in load_deuterated(args.cache, args.fetch):
        run_one(specimen, rows)


if __name__ == "__main__":
    main()
