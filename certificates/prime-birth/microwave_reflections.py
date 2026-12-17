#!/usr/bin/env python3
"""Reproduce a prospective test of one-bit bend signs on measured S11 sweeps.

Use in a directory with the three byte ranges named in the companion note.
The optional --fetch action downloads only those ranges of Zhou's public ZIP.
No archive content is executed or extracted as a local path.
"""
import argparse
import csv
import hashlib
import io
from pathlib import Path
import re
import struct
import sys
import urllib.request
import zipfile
import zlib

import numpy as np
from scipy.io import loadmat

from reflect_signs import PRE, Q, check_algorithm, measure

URL = ("https://api.drum.lib.umd.edu/server/api/core/bitstreams/"
       "6081b6e3-3a7e-49c2-a3c7-ece684819e6b/content")
SIZE = 4290482647
BLOCKS = {"directory": (4290210121, 4290482646),
          "low": (425510548, 600404400),
          "high": (2794661390, 2910762420)}
SUMS = {"directory": "22830753d474e3c1b20cd9dc343d7446e3cca5af912ee042c72feb0f808b505e",
        "low": "4a87b8d946e58f0880bde61e6e1a4cd9c9f9195508f0d55ce3abeed51ff51441",
        "high": "db22b3f4a4a347d2894629bcfe3a3fd904103bd9eb757a7528af0c539f1f2784"}
DATES = {"low": "20180125", "high": "20180419"}
POWERS = (-40, -30, -20, -10, -5)


def verified_path(root, name, fetch, blocks=BLOCKS, sums=SUMS):
    lo, hi = blocks[name]
    path = root/name
    if not path.exists() and fetch:
        req = urllib.request.Request(URL, headers={
            "Range": f"bytes={lo}-{hi}", "Accept-Encoding": "identity"})
        with urllib.request.urlopen(req, timeout=300) as response:
            expected = f"bytes {lo}-{hi}/{SIZE}"
            if response.status != 206 or response.headers["Content-Range"] != expected:
                raise RuntimeError("The server did not return the requested range.")
            with path.open("xb") as out:
                for block in iter(lambda: response.read(1024*1024), b""):
                    out.write(block)
    assert path.stat().st_size == hi-lo+1
    hashed = hashlib.sha256()
    with path.open("rb") as data:
        for block in iter(lambda: data.read(1024*1024), b""):
            hashed.update(block)
    assert hashed.hexdigest() == sums[name]
    return path


def read_member(data, start, info, *, complex_signal=False):
    # ZipFile was opened on the tail alone. Its local offsets are relative
    # to that tail. Read precisely the compressed member, verify both headers
    # and CRC, and pass only the numeric variables f and S to SciPy.
    pos = BLOCKS["directory"][0]+info.header_offset-start
    assert pos >= 0 and info.file_size < 8000000
    data.seek(pos)
    sig, _, flags, method, _, _, crc, ct, n, length, extra = struct.unpack(
        "<4s5H3I2H", data.read(30))
    assert sig == b"PK\x03\x04" and method == info.compress_type == 8
    assert not flags & 9
    assert data.read(length).decode("ascii") == info.filename
    assert (crc, ct, n) == (info.CRC, info.compress_size, info.file_size)
    data.read(extra)
    compressed = data.read(ct)
    assert len(compressed) == ct
    raw = zlib.decompress(compressed, -15)
    assert len(raw) == n and zlib.crc32(raw) == crc
    mat = loadmat(io.BytesIO(raw), variable_names=["f", "S"])
    f, s = mat["f"].ravel(), mat["S"].ravel()
    assert len(f) == len(s) and f[0] <= 4 and f[-1] >= 10
    assert np.isfinite(s).all() and np.iscomplexobj(s) and (np.diff(f) > 0).all()
    return f, s if complex_signal else s.real


def readers(signs, radius):
    scores = measure(signs, signs, radius, 2*radius/Q)
    mirror = PRE*(scores*scores).mean()
    equal = np.mean(signs[1:] == signs[:-1])
    return mirror, equal


def sweep(f, s, group, index, power, stride):
    results = []
    for b in range(4, 10):
        sample = b+np.arange(4000//stride+1)*(stride/4000)
        values = np.interp(sample, f, s)
        bends = values[:-2*Q]-2*values[Q:-Q]+values[2*Q:]
        radius = (len(bends)-3)//4
        bits = np.where(bends[:4*radius+3] >= 0, 1., -1.)
        values = list(readers(bits, radius))
        if stride == 4:
            seed = 9300000+100000*group+1000*index+10*abs(power)+b
            perm = np.random.Generator(np.random.PCG64(seed)).permutation(bits)
            values.extend(readers(perm, radius))
        results.append(values)
    avg = np.mean(results, axis=0)
    return [6*len(bits), *[f"{x:.10f}" for x in avg], *([""]*(4-len(avg)))]


def run(root, fetch):
    if fetch:
        root.mkdir(exist_ok=True, parents=True)
    files = {k: verified_path(root, k, fetch) for k in BLOCKS}
    with zipfile.ZipFile(files["directory"]) as z:
        listing = z.infolist()
    assert len(listing) == 1607 and listing[0].header_offset == -BLOCKS["directory"][0]
    table = csv.writer(sys.stdout, lineterminator="\n")
    table.writerow(("loss", "index", "file_dBm", "device_dBm", "stride_MHz",
                    "bits", "reflected", "agreement", "shuffled_reflected",
                    "shuffled_agreement"))
    for g, name in enumerate(DATES):
        pattern = (rf"Nonlinear port raw data for submission/{DATES[name]} "
                   rf"1 port {name} loss/with diode/(10[0-9])_(-[0-9]+)dBm\.mat")
        used = set()
        layouts = set()
        with files[name].open("rb") as data:
            for info in listing:
                match = re.fullmatch(pattern, info.filename)
                if not match:
                    continue
                i, p = map(int, match.groups())
                assert p in POWERS and (i, p) not in used
                used.add((i, p))
                f, s = read_member(data, BLOCKS[name][0], info)
                layouts.add((len(f), float(f[0]), float(f[-1]),
                             round(float(np.median(np.diff(f)))*1000, 8)))
                for stride in (4, 1, 2):
                    row = sweep(f, s, g, i, p, stride)
                    table.writerow([name, i, p, p+35, stride, *row])
        assert len(used) == 50
        print(name, "grid layouts (n, first GHz, last GHz, step MHz)",
              sorted(layouts), file=sys.stderr)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    check_algorithm()
    run(args.data, args.fetch)
