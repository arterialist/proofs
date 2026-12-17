#!/usr/bin/env python3
"""Post-target diagnostics for short-return ranging. Never execute archival code."""
import argparse
import csv
from pathlib import Path
import struct
import sys
import zipfile
import zlib

import numpy as np

from one_bit_wall import (
    WALL, HASHES, PREFIX, POWERS, FREQ, estimate, read_member, sign, verified_path,
)

RANGES = {**WALL, "linear": (422209320, 425510442),
          "figures-source": (4210879549, 4210881748)}
SHA = {**HASHES,
       "linear": "d22c426adc1e65b39fa76aa4d25cce0641044de9daaacb8e57a83a013ea19e00",
       "figures-source": "8f69949858ae74d89ab28adeccb370e938097b0487ee4b0c5df0dabb55d7fa0f"}


def inspect_source(path):
    raw = path.read_bytes()
    crc, ct, n, size, extra = struct.unpack_from("<3I2H", raw, 14)
    assert raw[30:30+size].endswith(b"/get_figures.m")
    start = 30+size+extra
    data = zlib.decompress(raw[start:start+ct], -15)
    assert len(data) == n and zlib.crc32(data) == crc
    lines = data.decode("latin1").splitlines()
    assert lines[81].strip().startswith("L_tot=42.4;")
    assert "L_tot)/100" in lines[83] and not lines[83].lstrip().startswith("%")
    print("Archival figure script, lines 82 and 84: effective length 42.4 cm",
          file=sys.stderr)


def run(root, fetch):
    if fetch:
        root.mkdir(exist_ok=True, parents=True)
    files = {k: verified_path(root, k, fetch, RANGES, SHA)
             for k in ("directory", "wall", "linear", "figures-source")}
    inspect_source(files["figures-source"])
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("file_dBm", "model", "real_cm", "real_sign_cm",
                     "imag_cm", "imag_sign_cm"))
    with zipfile.ZipFile(files["directory"]) as archive:
        def impedance(name, path):
            with files[name].open("rb") as fd:
                f, s = read_member(fd, RANGES[name][0], archive.getinfo(path),
                                   complex_signal=True)
            t = np.interp(FREQ, f, s)
            return (1+t)/(1-t)

        z = impedance("linear", PREFIX.replace("with diode/", "no diode/")+"Srad.mat")
        for p in POWERS:
            a, r = [impedance("wall", f"{PREFIX}{label}_{p}dBm.mat")
                    for label in ("Srad-SOA", "Srad")]
            dy = 1/a-1/r
            corrected = 1/(dy+1/z)-z
            for kind, values in (("impedance", a-r), ("admittance", dy),
                                 ("parallel", corrected)):
                readings = values.real, sign(values.real), values.imag, sign(values.imag)
                writer.writerow([p, kind, *[f"{100*estimate(v)[1]:.6f}" for v in readings]])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    run(args.data, args.fetch)
