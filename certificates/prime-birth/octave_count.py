"""Count harmonic peaks with their measured weights at three frequency ratios.

Python 3.10+, NumPy. Uses the public University of Iowa Electronic Music
Studios stereo archives cited in octave-count-design.md. No audio is included.
"""
from argparse import ArgumentParser
from hashlib import sha256
from math import sqrt
from pathlib import Path
from statistics import median
from struct import unpack_from
from subprocess import run
from zipfile import ZipFile

import numpy as np

BASE_URL = "https://theremin.music.uiowa.edu/sound%20files/MIS%20Pitches%20-%202014/Woodwinds/"
SOURCES = {
    "BbClarinet": ("Bb%20Clarinet", "da723cc694250d2411b03766e21ca16e508578dbb6877e387e015e45158675f9"),
    "Bassoon": ("Bassoon", "401558ac4116c79e177485f5493f51362b7e3bc1c0790068557ba4bb32225381"),
    "Oboe": ("Oboe", "3e273e46e0de5d59d81832665789727ae68fa705bde63dbf34f392605a8e83ea"),
}
NAMES = "C Db D Eb E F Gb G Ab A Bb B".split()
SR = 44100
HALF = SR//4
NFFT = 131072
EQUAL = 1/8
EVEN = (sqrt(5)-1)/2


def archive(cache, name, fetch):
    folder, digest = SOURCES[name]
    path = cache/(name+".ff.stereo.zip")
    if not path.exists() and fetch:
        cache.mkdir(exist_ok=True, parents=True)
        part = path.with_suffix(".part")
        run(["curl", "-fsSL", "--retry", "2", "--max-time", "120",
             BASE_URL+folder+"/"+path.name, "-o", str(part)], check=True)
        if sha256(part.read_bytes()).hexdigest() != digest:
            raise ValueError("unexpected archive: "+str(part))
        part.replace(path)
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError("archive digest mismatch: "+str(path))
    return ZipFile(path)


def pcm(buf):
    """The three verified archives contain 44.1 kHz stereo, signed 24-bit big-endian AIFF."""
    if buf[:4] != b"FORM" or buf[8:12] != b"AIFF":
        raise ValueError("AIFF required")
    idx, fields = 12, {}
    while idx+8 <= len(buf):
        key, n = unpack_from(">4sI", buf, idx)
        fields[key] = idx+8
        idx += 8+n+(n % 2)
    ch, n, bits, rate = unpack_from(">HIH10s", buf, fields[b"COMM"])
    if (ch, bits, rate) != (2, 24, bytes.fromhex("400eac44000000000000")):
        raise ValueError("unexpected sample format")
    pos = fields[b"SSND"]
    padding = unpack_from(">I", buf, pos)[0]
    raw = np.frombuffer(buf, dtype=np.uint8, count=n*ch*3, offset=pos+8+padding)
    b = raw.reshape(n, ch, 3).astype(np.int32)
    y = (b[:,:,0] << 16) | (b[:,:,1] << 8) | b[:,:,2]
    return ((y ^ (1 << 23))-(1 << 23))/(1 << 23)


def pitch(index):
    return 440*2**((index-69)/12)


def midi(note):
    return NAMES.index(note[:-1])+12*(int(note[-1])+1)


def lines(samples, reference):
    """Return locations in fundamental units, and linear amplitude at 16 harmonics."""
    mid = len(samples)//2
    clip = samples[mid-HALF:mid+HALF]
    assert len(clip) == HALF*2
    bins = np.fft.rfft(clip*np.hanning(len(clip))[:, None], n=NFFT, axis=0)
    amp = np.sqrt(np.mean(np.abs(bins)**2, axis=1))
    grid = np.fft.rfftfreq(NFFT, 1/SR)
    trials = np.linspace(0.97, 1.03, 601)*reference
    comb = sum(np.interp(j*trials, grid, amp) for j in range(1, 9))
    f = trials[int(np.argmax(comb))]
    loc, weight = [], []
    for j in range(1, 17):
        low, high = np.searchsorted(grid, [(j-.125)*f, (j+.125)*f])
        assert 0 < low < high < len(amp)
        k = low + int(np.argmax(amp[low:high]))
        loc.append(grid[k]/f)
        weight.append(amp[k])
    return np.array(loc), np.array(weight), f/reference


def pair_weights(amp):
    pairs = amp.reshape(-1, 2)
    total = pairs.sum(axis=1, keepdims=True)
    if np.any(total <= 0):
        raise ValueError("silent pair")
    return (2*pairs/total).ravel()


def correlation(loc, weights, multiplier, stop=4):
    """Integrate the two centered piecewise linear errors exactly up to rounding."""
    bounds = np.unique(np.clip(np.r_[0., loc, loc/multiplier, stop], 0, stop))
    mids = (bounds[1:]+bounds[:-1])/2
    length = np.diff(bounds)
    cumulative = np.r_[0., np.cumsum(weights)]
    y = cumulative[np.searchsorted(loc, mids)]-mids
    z = cumulative[np.searchsorted(loc, multiplier*mids)]-multiplier*mids
    y -= length@y/stop
    z -= length@z/stop
    cube = np.sum(length**3)/12
    yy = length@(y*y)+cube
    zz = length@(z*z)+multiplier**2*cube
    yz = length@(y*z)+multiplier*cube
    return yz/sqrt(yy*zz)


def scores(samples, reference):
    loc, amp, tuning = lines(samples, reference)
    weight = pair_weights(amp)
    results = [correlation(loc, weight, m) for m in (2, 3, 4)]
    return (*results, amp[1:8:2].sum()/amp[:8:2].sum(), tuning)


def ideal_checks():
    loc = np.arange(1., 17.)
    for b in (0., .25, .5, EVEN, 1., 1.5):
        w = pair_weights(np.tile([1., b], 8))
        K2 = (2*b-1)*(b+1)/(4*(1-b+b*b))
        for m, goal in [(2, K2), (3, 1/3), (4, K2/2)]:
            assert abs(correlation(loc, w, m)-goal) < 1e-12
    print("six ideal amplitude ratios, three probes each: passed")


def recordings(cache, fetch):
    data = {}
    for name in SOURCES:
        with archive(cache, name, fetch) as z:
            for member in sorted(z.namelist()):
                if not member.endswith(".aif") or member.startswith("__MACOSX/"):
                    continue
                note = Path(member).name.split(".")[2]
                index = midi(note)
                if not (50 <= index <= 65 or 69 <= index <= 74):
                    continue
                assert (name, index) not in data
                data[name, index] = scores(pcm(z.read(member)), pitch(index))
    return data


def report(data):
    print("instrument, pitch, K2, K3, K4, even/odd, fitted/nominal")
    for (name, index), values in sorted(data.items()):
        note = NAMES[index % 12]+str(index//12-1)
        print(f"{name:11s} {note:3s}", *(f"{v:+.5f}" for v in values))
    for label, region in (("lower", range(50, 66)), ("upper", range(69, 75))):
        for other in ("Bassoon", "Oboe"):
            ids = [i for i in region if ("BbClarinet", i) in data and (other, i) in data]
            clar = [data["BbClarinet", i] for i in ids]
            ctrl = [data[other, i] for i in ids]
            print(label, other, "paired pitches:", len(ids))
            for j, threshold, title in ((0, EQUAL, "K2"), (3, EVEN, "even/odd")):
                wins = sum(a[j] < b[j] for a, b in zip(clar, ctrl))
                ca = sum(a[j] < threshold for a in clar)
                cb = sum(b[j] >= threshold for b in ctrl)
                print(title, "lower for clarinet:", wins,
                      "correct clarinet/control:", ca, cb)
            for x in (clar, ctrl):
                print("medians", *(f"{median(y[j] for y in x):+.4f}" for j in range(4)))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    ideal_checks()
    if not args.check_only:
        report(recordings(args.cache, args.fetch))
