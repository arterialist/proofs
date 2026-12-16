"""Locked replay of the Iowa methods on 1-second normal Philharmonia samples.

Requires Python 3.10+, NumPy and ffmpeg. Optional audio download uses curl.
The official credit, use terms and public mirror are in the accompanying design.
"""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
import json
from pathlib import Path
from statistics import median
from subprocess import run, PIPE

import numpy as np

from octave_count import EQUAL, EVEN, SR, HALF, NFFT, pitch
from ratios_without_pitch import measure

REPO = "skratchdot/philharmonia-samples"
TREE = "717b7de2bcae05e44aa8a3dde143c8d093b8f6c8"
DYNAMICS = ("piano", "forte", "fortissimo")
CONTROL = ("bassoon", "oboe")
RANGES = {"low": range(50, 66), "high": range(69, 75)}
NAMES = "C Cs D Ds E F Fs G Gs A As B".split()


def selected(tree):
    if tree.get("truncated") or tree["sha"] != TREE:
        raise ValueError("incomplete or unexpected tree")
    index = {row["path"]: row for row in tree["tree"]}
    selection = {}
    for d in DYNAMICS:
        for region in RANGES.values():
            for i in region:
                n = NAMES[i%12]+str(i//12-1)
                paths = {k: f"audio/{k}/{k}_{n}_1_{d}_normal.mp3"
                         for k in ("clarinet", *CONTROL)}
                for inst in CONTROL:
                    if paths["clarinet"] in index and paths[inst] in index:
                        for k in ("clarinet", inst):
                            selection[k, d, i] = index[paths[k]]
    return selection


def fingerprint(rows):
    records = sorted(row["path"]+" "+row["sha"]+"\n" for row in rows.values())
    return sha256("".join(records).encode()).hexdigest()


def retrieve(url, path):
    run(["curl", "-fsSL", "--max-time", "45", "--retry", "2", url,
         "-o", str(path)], check=True)


def sources(cache, fetch):
    listing = cache/"phil-tree.json"
    if not listing.exists() and fetch:
        cache.mkdir(parents=True, exist_ok=True)
        temp = cache/"phil-tree.part"
        retrieve(f"https://api.github.com/repos/{REPO}/git/trees/{TREE}?recursive=1", temp)
        json.loads(temp.read_text())
        temp.replace(listing)
    rows = selected(json.loads(listing.read_text()))
    if fingerprint(rows) != "2d519fbbcf2bdc17e4863259a6f5cff4451e4692d7ff0311d49093a93d6805d1":
        raise ValueError("source manifest mismatch")

    def verify(row):
        path = cache/Path(row["path"]).name
        if not path.exists() and fetch:
            temp = path.with_suffix(".part")
            retrieve(f"https://raw.githubusercontent.com/{REPO}/{TREE}/"+row["path"], temp)
        else:
            temp = path
        raw = temp.read_bytes()
        blob = b"blob "+str(len(raw)).encode()+b"\0"+raw
        if sha1(blob).hexdigest() != row["sha"]:
            raise ValueError("blob mismatch: "+str(path))
        if temp != path:
            temp.replace(path)
        return path

    with ThreadPoolExecutor(max_workers=4) as pool:
        return dict(zip(rows, pool.map(verify, rows.values())))


def decode(path):
    cmd = ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error",
           "-i", str(path), "-ar", str(SR), "-ac", "1", "-f", "f32le", "pipe:1"]
    raw = run(cmd, stdout=PIPE, check=True).stdout
    return np.frombuffer(raw, dtype="<f4").astype(np.float64)[:, None]


def pitch_check(samples, key):
    mid = len(samples)//2
    clip = samples[mid-HALF:mid+HALF, 0]
    a = np.abs(np.fft.rfft(clip*np.hanning(len(clip)), n=NFFT))
    hz = np.fft.rfftfreq(NFFT, 1/SR)
    cents = np.arange(-300, 301)
    f = pitch(key[2])*np.exp2(cents/1200)
    sums = sum(np.interp(j*f, hz, a) for j in range(1, 9))
    return int(cents[np.argmax(sums)])


def acquire(paths, check):
    def read(item):
        key, path = item
        raw = decode(path)
        if len(raw) < 2*HALF:
            return key, None
        if check:
            return key, pitch_check(raw, key)
        data = {}
        measure(data, key, raw)
        return key, data[key]

    with ThreadPoolExecutor(max_workers=3) as pool:
        return dict(pool.map(read, paths.items()))


def summary(data, details):
    if details:
        for key, v in sorted(data.items()):
            print(*key, *([f"{t:+.5f}" for t in v] if v is not None else ["short"]))
    print("fits at search boundary:", sum(
        v is not None and abs(v[-1]-1) >= .02999 for v in data.values()))
    for region, indices in RANGES.items():
        for inst in CONTROL:
            for group in [DYNAMICS]+[(d,) for d in DYNAMICS]:
                keys = [(("clarinet", d, i), (inst, d, i)) for d in group for i in indices
                        if (inst, d, i) in data]
                pairs = [(data[c], data[o]) for c, o in keys
                         if data[c] is not None and data[o] is not None]
                print(region, inst, "+".join(group), len(pairs), "of", len(keys), "pairs")
                if not pairs:
                    continue
                for j, (cut, name) in enumerate(
                        ((.25, "no pitch"), (EQUAL, "K2"), (EVEN, "even/odd"))):
                    c, o = ([p[k][j] for p in pairs] for k in range(2))
                    wins = sum(x < y for x, y in zip(c, o))
                    a, b = sum(x < cut for x in c), sum(x >= cut for x in o)
                    missing = sum(not np.isfinite(x) for x in c+o)
                    print(f"{name:8s} lower {wins:2d}, correct {a:2d}+{b:2d} = {a+b:2d}, "
                          f"abstain {missing:2d}, medians {median(c):.4f} {median(o):.4f}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--check-pitch", action="store_true")
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    results = acquire(sources(args.cache, args.fetch), args.check_pitch)
    print(len(results), "files,", sum(x is None for x in results.values()), "too short")
    if args.check_pitch:
        for inst in ("clarinet", *CONTROL):
            cent = [v for k, v in results.items() if k[0] == inst and v is not None]
            print(inst, len(cent), min(cent), median(cent), max(cent), "cents")
        for key, v in results.items():
            if v is None or abs(v) >= 50 or args.details:
                print(*key, v)
    else:
        summary(results, args.details)
