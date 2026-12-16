"""Compare periodic delay readings with phase-correlation curves on SMARD.

See phase-delay-design.md. No audio is included. Input files are the ZIP
archives at Aalborg University credited in that design. Never extract files
from a downloaded archive or execute its contents.
"""
import argparse
import csv
import hashlib
import io
import re
import subprocess
import tempfile
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import dist, sqrt
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.io import wavfile
from scipy.signal import ZoomFFT

from phase_periods import feasible_extremes, repeat

DATA = "https://shares01.portal.aau.dk/smard/data/{}_estimated_ir.zip"
HASHES = Path(__file__).with_name("smard-ir-sha256.txt")
FS = 48_000
CHANNELS = (1, 6, 9, 14, 17, 22)
CLOCKS = (5, 7, 8, 9, 11, 13)
TICK, RES = 8, 8
P = tuple(TICK*m for m in CLOCKS)
RADIUS = Fraction(15, 8)  # in samples
WIDTH = 1152
LAGS = np.arange(-WIDTH*RES, WIDTH*RES+1)
LOOKUP = tuple(LAGS % (period*RES) for period in P)
METHODS = ("peaks", "pooled", "five", "fundamental", "random", "full")


def bins(n):
    return np.arange((300*n + FS-1)//FS, 12000*n//FS + 1)


NUM_TONES = len({Fraction(int(j), p) for p in P for j in bins(p)})


def archives(cache, keep, fetch):
    for entry in HASHES.read_text().splitlines():
        digest, name = entry.split()
        if name[0] not in keep:
            continue
        path = cache / (name + ".zip")
        if not path.is_file() and fetch:
            cache.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=cache) as tmp:
                partial = Path(tmp) / path.name
                subprocess.run(["curl", "-fsSL", "--max-time", "90", "--retry", "2",
                                "-o", str(partial), DATA.format(name)], check=True)
                if hashlib.sha256(partial.read_bytes()).hexdigest() != digest:
                    raise ValueError(f"archive changed: {name}")
                partial.rename(path)
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"archive changed: {name}")
        yield name, path


def read_config(name, path):
    pattern = r"Ch\. (\d+) \(([\d.]+) m, ([\d.]+) m, ([\d.]+) m\)"
    with ZipFile(path) as z:
        setup = z.read("setup.txt").decode("utf-8", errors="replace")
        assert f"Configuration number: {name}" in setup
        temp = float(re.search(r"temperature: ([\d.]+) C", setup)[1])
        coords = re.findall(pattern, setup.split("Dummy MIC")[0])
        position = {int(c): tuple(map(float, (x, y, h))) for c, x, y, h in coords}
        distance = [dist(position[8], position[c]) for c in CHANNELS]
        travel = FS*np.array(distance)/(331.3*sqrt(1 + temp/273.15))
        rows = []
        for c in CHANNELS:
            file, = [f for f in z.namelist() if f"_ch{c:02d}_" in f and f.endswith(".wav")]
            rate, samples = wavfile.read(io.BytesIO(z.read(file)))
            assert rate == FS and samples.ndim == 1 and np.isfinite(samples).all()
            rows.append(samples.astype(float))
        return np.stack(rows), travel


def phases(h1, h2):
    z = h2 * h1.conj()
    r = np.abs(z)
    return np.divide(z, r, out=np.zeros_like(z), where=r > 0)


def fold_fft(x, p):
    # Evaluating the response at multiples of 1/p cycles per sample
    # is exact by folding the time series into p bins.
    folded = np.pad(x, ((0, 0), (0, -x.shape[-1] % p)))
    return np.fft.rfft(folded.reshape(len(x), -1, p).sum(axis=1))


def curves(h1, h2, p):
    z = phases(h1, h2)
    which = bins(p)
    spec = np.zeros_like(z)
    spec[which] = z[which]
    assert which[0] == 1
    all_bins = np.fft.irfft(spec, p*RES)*(p*RES / (2*len(which)))
    spec[which[1:]] = 0
    single = np.fft.irfft(spec, p*RES)*(p*RES / 2)
    return all_bins, single


def delay_estimate(indices, faults=1):
    y = [Fraction(int(i), RES*TICK) for i in indices]
    out = feasible_extremes(CLOCKS, y, RADIUS/TICK, faults, -WIDTH//TICK, WIDTH//TICK)
    if out is None:
        return np.nan
    a, b = out
    assert b - a <= 2*RADIUS/TICK
    return float((a+b)*TICK/2)


def scan(curve):
    return float(LAGS[curve.argmax()])/RES


def gap(curve, circular=False):
    best = curve.argmax()
    distance = np.abs(np.arange(len(curve)) - best)
    if circular:
        distance = np.minimum(distance, len(curve)-distance)
    return curve[best] - curve[distance > 8*RES].max()


def curved_estimates(scores):
    full = scores.sum(axis=0)
    five = full - scores.min(axis=0)
    return scan(full), scan(five)


@lru_cache(maxsize=2)
def broadband_grid(n):
    idx = bins(n)
    # Evaluate just the required lags of the 8*n point inverse DFT.
    # The real part of the transform of the conjugated spectrum has
    # the required positive lag convention. Omitting 1/n preserves argmax.
    zoom = ZoomFFT(int(idx[-1])+1, [-WIDTH/n, WIDTH/n], m=len(LAGS), fs=1, endpoint=True)
    chosen = np.random.default_rng(1729).choice(idx, NUM_TONES, replace=False)
    exponent = np.exp(2j*np.pi*np.outer(LAGS/(RES*n), chosen))
    return idx, chosen, exponent, zoom


def cross_spectrum(x):
    n = 1 << (max(16_384, 2*x.shape[-1])-1).bit_length()
    idx, chosen, exponent, zoom = broadband_grid(n)
    h = np.stack([np.fft.rfft(row, n)[:idx[-1]+1].copy() for row in x])
    h[:, :idx[0]] = 0
    return h, chosen, exponent, zoom


def measure(name, path):
    x, travel = read_config(name, path)
    onset = np.argmax(5*np.abs(x) >= np.max(np.abs(x), axis=1, keepdims=True), axis=1)
    folded = [fold_fft(x, p) for p in P]
    h, chosen, exponent, zoom = cross_spectrum(x)
    for i, j in combinations(range(len(CHANNELS)), 2):
        ref = travel[j] - travel[i]
        assert -WIDTH <= ref <= WIDTH
        data = dict(config=name, speaker=name[0], mic1=CHANNELS[i], mic2=CHANNELS[j],
                    local=int(i//2 == j//2), geometry=ref)
        cs = phases(h[i], h[j])
        data["onset"] = int(onset[j] - onset[i])
        sparse = (exponent @ cs[chosen]).real
        data["random"] = scan(sparse)
        data["random_gap"] = gap(sparse)
        data["full"] = scan(zoom(cs.conj()).real)
        multi, mono = zip(*(curves(f[i], f[j], p) for f, p in zip(folded, P)))
        ix = [int(c.argmax()) for c in multi]
        data["fundamental"] = delay_estimate(c.argmax() for c in mono)
        errors = [abs((k/RES-ref+p/2) % p - p/2) for k, p in zip(ix, P)]
        data["fit"] = sum(d <= float(RADIUS) for d in errors)
        data["peaks"] = delay_estimate(ix)
        data["all6"] = delay_estimate(ix, faults=0)
        scores = np.stack([v[a] for v, a in zip(multi, LOOKUP)])
        data["pooled"], data["five"] = curved_estimates(scores)
        data["pooled_gap"] = gap(scores.sum(axis=0))
        data["five_gap"] = gap(scores.sum(axis=0)-scores.min(axis=0))
        data["individual_gap"] = np.mean([gap(c, circular=True) for c in multi])
        if data["fit"] >= 5:
            assert abs(data["peaks"] - ref) <= float(RADIUS) + 1e-10
        for k, p in enumerate(P):
            data[f"peak{k}"] = ix[k]/RES
            target = ix.copy()
            target[k] = (ix[k]+p*RES//2) % (p*RES)
            data[f"peaks_{k}"] = delay_estimate(target)
            if data["fit"] == 6:
                assert abs(data[f"peaks_{k}"]-ref) <= float(RADIUS) + 1e-10
            saved = scores[k].copy()
            scores[k] = np.roll(multi[k], p*RES//2)[LOOKUP[k]]
            data[f"pooled_{k}"], data[f"five_{k}"] = curved_estimates(scores)
            scores[k] = saved
        yield data


def report(group, rows):
    assert len(rows)
    print(group, "pairs", len(rows), "fit>=5", sum(r["fit"] >= 5 for r in rows),
          "fit6", sum(r["fit"] == 6 for r in rows))
    for stress, keys in [(False, METHODS), (True, METHODS[:3])]:
        for key in keys:
            fields = [f"{key}_{k}" for k in range(6)] if stress else [key]
            e = np.array([[abs(r[f]-r["geometry"]) for f in fields] for r in rows])
            print("fault" if stress else "plain", f"{key:>11}",
                  e.size, np.isfinite(e).sum(), (e <= 2).sum(), (e > 8).sum(),
                  (e <= 2).all(axis=1).sum())


def self_test():
    assert repeat(CLOCKS, 1) == 2520 and NUM_TONES > 6
    n = 16384
    rng = np.random.default_rng(123)
    idx, chosen, exponent, zoom = broadband_grid(n)
    z = np.zeros(idx[-1]+1, dtype=complex)
    z[idx] = np.exp(1j*rng.uniform(0, 2*np.pi, len(idx)))
    expected = np.fft.irfft(z, RES*n)[LAGS]*(RES*n/2)
    assert np.max(np.abs(expected-zoom(z.conj()).real)) < 1e-6
    z2 = z.copy()
    z2[chosen] = 0
    assert np.max(np.abs((exponent @ z[chosen]).real -
                         (expected - np.fft.irfft(z2, RES*n)[LAGS]*(RES*n/2)))) < 1e-7
    for delay in (-1152, -291, -1, 0, 119, 944, 1152):
        x = np.zeros((2, 2600))
        x[0, 1200] = x[1, 1200+delay] = 1
        scores = []
        for p in P:
            f, g = fold_fft(x, p)
            all_peaks, one_peak = curves(f, g, p)
            assert all_peaks.argmax() == one_peak.argmax() == (delay % p)*RES
            scores.append(all_peaks)
        # At either endpoint the feasible interval is clipped on one side.
        want = delay if abs(delay) < WIDTH else np.sign(delay)*(WIDTH - float(RADIUS)/2)
        assert delay_estimate(c.argmax() for c in scores) == want
        assert curved_estimates(np.stack([c[k] for c, k in zip(scores, LOOKUP)])) == (delay, delay)
        h, chosen, exponent, zoom = cross_spectrum(x)
        cross = phases(*h)
        assert scan(zoom(cross.conj()).real) == scan((exponent @ cross[chosen]).real) == delay
    print("DFT grid and pure-delay checks passed. Distinct comb frequencies:", NUM_TONES)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path, nargs="?")
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--speakers", choices=("01", "2", "012"), default="012")
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Assertions required")
    self_test()
    if args.cache is None:
        return
    rows = []
    for name, path in archives(args.cache, args.speakers, args.fetch):
        batch = list(measure(name, path))
        assert len(batch) == 15
        rows.extend(batch)
        print(name, *(sum(abs(r[k]-r["geometry"]) <= 2 for r in batch) for k in METHODS),
              flush=True)
    if args.csv:
        with args.csv.open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    assert len(rows) == len(args.speakers)*240
    print("Columns per method: trials, answers, within two, misses above eight, all rotations right")
    for speaker in (*args.speakers, "all"):
        selected = [r for r in rows if speaker == "all" or r["speaker"] == speaker]
        report(speaker, selected)
        if speaker == "all":
            for local in (1, 0):
                report("local" if local else "cross", [r for r in selected if r["local"] == local])


if __name__ == "__main__":
    main()
