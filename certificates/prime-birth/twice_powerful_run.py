#!/usr/bin/env python3
"""Run the full 2 mod 4 triple search with ordered, resumable output.

Compile twice_powerful_product.cpp with signed overflow trapping. Each subprocess
gets the full squarefree b range, and a disjoint block of leading coefficients.
By default start with a new scratch directory or a previous run of this binary.
The verification script takes the resulting all.txt as input.
"""
import argparse
import concurrent.futures as cf
import hashlib
from pathlib import Path
import subprocess
import time


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ranges():
    a = 1
    while a <= 1847:
        step = 1 if a < 12 else 4 if a < 60 else 12 if a < 192 else (
            24 if a < 528 else 40 if a < 1128 else 72 if a < 2200 else 148)
        end = min(a+step-1, 1847)
        yield a, end
        a = end+1


def check(path, start, end):
    expected = start
    counts = [0]*4
    hits = 0
    for line in path.read_text().splitlines():
        fields = line.split()
        if fields[0] == 'hit' and len(fields) == 10:
            hits += 1
        elif fields[0] == 'row' and len(fields) == 6:
            a, *data = [int(n) for n in fields[1:]]
            if a != expected or hits != data[-1] or min(data) < 0:
                raise ValueError((path, expected, data))
            expected += 1
            hits = 0
            counts = [x+y for x, y in zip(data, counts)]
        else:
            raise ValueError((path, line))
    if expected != end+1 or hits:
        raise ValueError((path, expected, end))
    return counts


def main():
    p = argparse.ArgumentParser()
    p.add_argument('binary', type=Path)
    p.add_argument('scratch', type=Path)
    p.add_argument('-j', type=int, default=2)
    args = p.parse_args()
    start = time.monotonic()
    engine = args.binary.resolve()
    work = args.scratch
    work.mkdir(parents=True, exist_ok=True)
    src = Path(__file__).with_name("twice_powerful_product.cpp")
    stamp = f'engine {digest(engine)}\nsource {digest(src)}\nheader {digest(src.with_name("powerful_lattice.hpp"))}\nrunner {digest(Path(__file__))}\n'
    meta = work / 'build.txt'
    if meta.exists():
        if meta.read_text() != stamp:
            raise ValueError('Use a fresh directory for a different build')
    elif any(work.iterdir()):
        raise ValueError('Pass an empty directory')
    else:
        meta.write_text(stamp)

    def block(bounds):
        lo, hi = bounds
        path = work / f'block_{lo:04d}_{hi:04d}.txt'
        if not path.exists():
            tmp = path.with_suffix('.tmp')
            with tmp.open('w') as out:
                subprocess.run([str(engine), '1', '2560000', str(lo), str(hi), '0'],
                               stdout=out, check=True)
            check(tmp, lo, hi)
            tmp.replace(path)
        result = check(path, lo, hi)
        print(f'{time.monotonic()-start:.1f}s {lo}..{hi}  {result}', flush=True)
        return path

    with cf.ThreadPoolExecutor(max_workers=args.j) as pool:
        files = list(pool.map(block, ranges()))
    path = work / 'all.txt'
    path.write_bytes(b''.join(f.read_bytes() for f in files))
    print('totals:', check(path, 1, 1847), 'sha256:', digest(path))


if __name__ == '__main__':
    main()
