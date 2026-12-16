"""Test a frequency-ratio comparison on Iowa scales. See the design for scope.

The score overlaps() does not use the nominal note. Labels identify the
paired observations and supply pitch input to the earlier comparison rules.
"""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from statistics import median
from struct import unpack_from
from subprocess import run

import numpy as np

from octave_count import (SR, HALF, NFFT, NAMES, EQUAL, EVEN, SOURCES,
                          archive, midi, pcm, pitch, scores)


DIGESTS = {
    "Bassoon.ff.C3Bb3.aiff": "b7a7b1cffd76fcdeae017adb9099bd73b4b1348bbb47bc5740c7f8cfc455ccf7",
    "Bassoon.ff.C4B4.aiff": "a2861b018c01bd515d14c13136aa1407b11c118c4a361ec29f1fbd5de9b80e5a",
    "Bassoon.ff.C5D5.aiff": "4d33bcbf043b9112b3e918bf4f251a29a67b3fed78567ff7bb8deb27c1da1175",
    "Bassoon.mf.C3B3.aiff": "f6fa8ea22d1367dc86486927b8fad46c421c8cd5bd420740d88cc079f3969205",
    "Bassoon.mf.C4B4.aiff": "b5285b6f8a07986861f7ad82b65e96ee972a89df1bd4f547ab1716b31961eb20",
    "Bassoon.mf.C5D5.aiff": "ae6ef33984a50662d466144265c29c68caeaec981c9ecf205aeaada76e94be18",
    "Bassoon.pp.C3B3.aiff": "a6c4404661284e85a4977ba6217979914c918482c7214345f44ddddc7984a653",
    "Bassoon.pp.C4B4.aiff": "78f100957f7b9c8d8204009c5c58f226296b0a0bc80c248a404b2c3fcdb7345e",
    "Bassoon.pp.C5D5.aiff": "b5a7e7e66d1c759760e6ff21a58b235b7f7eb16aca69007d9ac2b87cc829f3b2",
    "BbClar.ff.C4B4.aiff": "9ad4480d94f73d214847e4146d5decaee0b8e2dac1232f78310ea7aea3bf5d5e",
    "BbClar.ff.C5B5.aiff": "559ce196d2b59b4b0291ff189210ff2dad105fdb0b3feb4cf1d9a4e6258e8b77",
    "BbClar.ff.D3B3.aiff": "1a1838ba4b0e2dd91671a116d4dab64eb148a77993cd7bfe6a9b6c5ec639f439",
    "BbClar.mf.C4B4.aiff": "8067fcdd3270b4f14f3b47f2580967d80bea936eefb72a4821bad575bfa10829",
    "BbClar.mf.C5B5.aiff": "62980b85c250db3dde3b6786b09efc1c4c3373e36130478c6e01471a6a1640a6",
    "BbClar.mf.D3B3.aiff": "0721e71dc09a96d1bec91f3fac96b6ff128695fa2b2e88f9672ffb7aa262280d",
    "BbClar.pp.C4B4.aiff": "7c217ed1363d6e639afe7f03dd790f22ba1e702b6d8b12025bbc4f4e5b7b90e6",
    "BbClar.pp.C5B5.aiff": "2023e770df3eb807a5c4ebf930d936f81db09671f67b37a76b1669c2510f1187",
    "BbClar.pp.D3B3.aiff": "59a112e3559f8e1f24806a9df561bef8cda64ef0c0cd67b98c8de921a8d2987c",
    "Oboe.ff.Bb3B3.aiff": "1cec33095dd208070ff3858971e9a6b04d67a86b7201f8528b8e3cd783d297b0",
    "Oboe.ff.C4B4.aiff": "2653dbab20b60a79e96d6aa43e27b50d1939e27edb664d1430cfc8466040abba",
    "Oboe.ff.C5B5.aiff": "4e458466d7a5743bfe5df76a05e12dee4ec6f4965f47314dcb67b91af9f72355",
    "Oboe.mf.Bb3B3.aiff": "77fb9d8a310d9d3ccdbbe1bd4be01228ffd3913eedf3f9ae3923bbb246c7ef3a",
    "Oboe.mf.C4B4.aiff": "dacfd06b2005acfa2414359282e123cdf0a5edf7a1884775bcfbeb71605122e5",
    "Oboe.mf.C5B5.aiff": "8520fa2444a4881e42aab857ee52ac52a2e00688812877f2f17ac15a8798fce9",
    "Oboe.pp.Bb3B3.aiff": "5a9568437383f5a4b4722a37d2518d7fa2482e2856fe5699b58dbb742c597d75",
    "Oboe.pp.C4B4.aiff": "d0a46849f8052ba4a487dce5bfc9e621bdaab104774b09b1db0c23adfe4c2289",
    "Oboe.pp.C5B5.aiff": "032a6caf220a814169537ff170514833a4c3f922afa52ad7ba81eccf482134d5",
}
BASE = "https://theremin.music.uiowa.edu/sound%20files/MIS/Woodwinds/"
FOLDERS = {"BbClar": "Bbclarinet", "Bassoon": "bassoon", "Oboe": "oboe"}
RANGES = {"D3B3": (50, 59), "C3B3": (48, 59), "C3Bb3": (48, 58),
          "Bb3B3": (58, 59), "C4B4": (60, 71), "C5D5": (72, 74),
          "C5B5": (72, 83)}


def overlaps(samples):
    """Ratio of scaled products of nearby peak amplitudes, or NaN if empty."""
    mid = len(samples)//2
    clip = samples[mid-HALF:mid+HALF]
    assert len(clip) == 2*HALF
    bins = np.fft.rfft(clip*np.hanning(len(clip))[:, None], n=NFFT, axis=0)
    amp = np.sqrt(np.mean(np.abs(bins)**2, axis=1))
    hz = np.fft.rfftfreq(NFFT, 1/SR)
    cand = np.flatnonzero((hz >= 90) & (hz <= 5000) &
                          (amp > np.roll(amp, -1)) & (amp > np.roll(amp, 1)))
    if not len(cand):
        return float("nan")
    peaks = []
    cutoff = amp[cand].max()*.01
    for i in cand[np.argsort(-amp[cand])]:
        if amp[i] < cutoff:
            break
        if all(abs(hz[i]-hz[j]) >= 25 for j in peaks):
            peaks.append(i)

    def scaled(m):
        total = 0.0
        for i in peaks:
            targets = (amp[j] for j in peaks
                       if abs(hz[j]-m*hz[i]) <= max(4., m*hz[i]*.005))
            total += amp[i]*max(targets, default=0.)
        return m*total

    a, b = scaled(2), scaled(3)
    return a/(a+b) if a+b else float("nan")


def legacy(buf):
    """Decode the older, mono, 16-bit AIFF files, checking the header."""
    if buf[:4] != b"FORM" or buf[8:12] != b"AIFF":
        raise ValueError("AIFF required")
    idx, fields = 12, {}
    while idx+8 <= len(buf):
        key, length = unpack_from(">4sI", buf, idx)
        fields[key] = idx+8
        idx += 8+length+length%2
    ch, n, bits, rate = unpack_from(">HIH10s", buf, fields[b"COMM"])
    if (ch, bits, rate) != (1, 16, bytes.fromhex("400eac44000000000000")):
        raise ValueError("unexpected sample format")
    pos = fields[b"SSND"]
    start = pos+8+unpack_from(">I", buf, pos)[0]
    return np.frombuffer(buf, dtype=">i2", count=n, offset=start)[:, None]/32768


def sections(samples, n):
    """Choose by loudness, using the expected number of notes from the file."""
    level = np.mean(samples[:len(samples)//441*441].reshape(-1, 441)**2, axis=1)
    options = []
    for db in range(-35, -4):
        active = np.flatnonzero(level > level.max()*10**(db/10))
        parts = np.split(active, np.flatnonzero(np.diff(active) > 12)+1)
        blocks = [(int(g[0])*441, int(g[-1]+1)*441) for g in parts if len(g) >= 25]
        if len(blocks) == n:
            options.append((min(j-i for i, j in blocks), blocks))
    if not options:
        raise ValueError("unexpected number of notes")
    return max(options, key=lambda s: s[0])[1]


def old_recordings(cache, fetch):
    for name, digest in DIGESTS.items():
        path = cache/name
        inst, dyn, region, _ = name.split(".")
        if not path.exists() and fetch:
            cache.mkdir(exist_ok=True, parents=True)
            part = path.with_suffix(".part")
            run(["curl", "-fsSL", "--retry", "2", "--max-time", "90",
                 BASE+FOLDERS[inst]+"/"+name, "-o", str(part)], check=True)
            if sha256(part.read_bytes()).hexdigest() != digest:
                raise ValueError("unexpected audio file: "+str(part))
            part.replace(path)
        buf = path.read_bytes()
        if sha256(buf).hexdigest() != digest:
            raise ValueError("digest mismatch: "+name)
        samples = legacy(buf)
        first, last = RANGES[region]
        indices = list(range(first, last+1))
        if name == "Oboe.pp.C4B4.aiff":
            indices.remove(61)  # missing Db4, see the pitch and segmentation check
        for index, (i, j) in zip(indices, sections(samples, len(indices))):
            if 50 <= index <= 65 or 69 <= index <= 74:
                yield inst, dyn, index, samples[i:j]


def alignment(segment, raw):
    """Max normalized sliding dot product, after subtracting the segment mean."""
    mid = len(segment)//2
    s = segment[mid-HALF:mid+HALF, 0]
    s = s-s.mean()
    y = raw[:, 0]
    w = 1 << (len(y)+len(s)).bit_length()
    c = np.fft.irfft(np.fft.rfft(y, w)*np.conj(np.fft.rfft(s, w)), w)
    p = np.r_[0., np.cumsum(y*y)]
    yy = p[len(s):]-p[:-len(s)]
    corr = c[:len(yy)]/np.sqrt(np.maximum(1e-13, yy*np.sum(s*s)))
    return float(corr.max())


def measure(data, key, samples):
    assert key not in data
    value = overlaps(samples)
    k, _, _, ratio, tuning = scores(samples, pitch(key[2]))
    data[key] = (value, k, ratio, tuning)


def observations(cache, fetch):
    data = {}
    for inst, dyn, index, samples in old_recordings(cache, fetch):
        measure(data, (inst, dyn, index), samples)
        if (inst, dyn, index) == ("Bassoon", "ff", 60):
            with archive(cache, inst, fetch) as z:
                raw = pcm(z.read("Bassoon.ff.C4.stereo.aif"))
                print("C4 ff bassoon, lag-max normalized dot product:", alignment(samples, raw))
    for name in SOURCES:
        with archive(cache, name, fetch) as z:
            for member in sorted(z.namelist()):
                if not member.endswith(".aif") or member.startswith("__MACOSX/"):
                    continue
                index = midi(Path(member).name.split(".")[2])
                if 50 <= index <= 65 or 69 <= index <= 74:
                    inst = "BbClar" if name == "BbClarinet" else name
                    measure(data, (inst, "zip", index), pcm(z.read(member)))
    return data


def report(data, details):
    if details:
        for (name, dyn, i), values in sorted(data.items()):
            note = NAMES[i%12]+str(i//12-1)
            print(name, dyn, note, *(f"{v:+.6f}" for v in values))
    print("fits hitting pitch-search boundary:", sum(
        abs(t-1) >= .02999 for _, _, _, t in data.values()))
    for dyns in (["pp", "mf"], ["pp"], ["mf"], ["ff"], ["zip"]):
        for r, region in (("low", range(50, 66)), ("high", range(69, 75))):
            for inst in ("Bassoon", "Oboe"):
                pairs = [(data["BbClar", d, i], data[inst, d, i]) for d in dyns
                         for i in region if ("BbClar", d, i) in data and (inst, d, i) in data]
                print(" ".join(dyns), r, inst, len(pairs))
                for j, (name, cutoff) in enumerate(
                        (("no pitch", .25), ("K2", EQUAL), ("even/odd", EVEN))):
                    c = [x[j] for x, _ in pairs]
                    o = [y[j] for _, y in pairs]
                    wins = sum(x < y for x, y in zip(c, o))
                    success = sum(x < cutoff for x in c)+sum(x >= cutoff for x in o)
                    missing = sum(not np.isfinite(x) for x in c+o)
                    print(f"{name:8s} wins {wins:2d}, notes {success:2d}, abstain {missing:2d}, "
                          f"medians {median(c):.4f} {median(o):.4f}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    report(observations(args.cache, args.fetch), args.details)
