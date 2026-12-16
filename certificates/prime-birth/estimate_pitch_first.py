"""Post-hoc pitch-blind comparator on the same quieter Iowa and Philharmonia notes.

This is a single-window version of the basic YIN lag selection, not the entire
YIN tracker. Values from either method are functions of the samples only.
"""
from argparse import ArgumentParser
from pathlib import Path

import numpy as np

from octave_count import SR, HALF, EVEN, pitch, scores
from ratios_without_pitch import old_recordings, overlaps
from philharmonia_ratios import sources, decode, RANGES, CONTROL


def lag_estimate(samples):
    """Normalized lag difference, constant window length for every lag."""
    mid = len(samples)//2
    x = samples[mid-HALF:mid+HALF, 0]
    lo, hi = round(SR/1000), round(SR/80)
    width = len(x)-hi-1
    n = 1 << (len(x)+width).bit_length()
    cross = np.fft.irfft(np.fft.rfft(x, n)*np.conj(np.fft.rfft(x[:width], n)), n)
    power = np.r_[0., np.cumsum(x*x)]
    lags = np.arange(1, hi+2)
    d = power[width]+power[width+lags]-power[lags]-2*cross[lags]
    norm = np.r_[1., d*lags/np.maximum(1e-20, np.cumsum(d))]
    pos = next((i for i in range(lo, hi+1)
                if norm[i] < .1 and norm[i-1] >= norm[i] < norm[i+1]), None)
    if pos is None:
        pos = lo+int(np.argmin(norm[lo:hi+1]))
    a, b, c = norm[pos-1:pos+2]
    offset = .5*(a-c)/(a+c-2*b) if a+c > 2*b else 0.
    return SR/(pos+np.clip(offset, -.5, .5))


def observations(cache):
    for inst, dyn, i, samples in old_recordings(cache, False):
        if dyn in {"pp", "mf"}:
            yield "Iowa", ("clarinet" if inst == "BbClar" else inst.lower(), dyn, i), samples
    for key, path in sources(cache, False).items():
        samples = decode(path)
        if len(samples) >= 2*HALF:
            yield "Phil", key, samples


def compare(cache, details):
    data = {"Iowa": {}, "Phil": {}}
    for label, key, x in observations(cache):
        fundamental = lag_estimate(x)
        ratio = scores(x, fundamental)[3]
        scale = overlaps(x)
        data[label][key] = ratio, scale
        if details:
            cents = 1200*np.log2(fundamental/pitch(key[2]))
            print(label, *key, f"{cents:+.2f}", f"{ratio:.6f}", f"{scale:.6f}")
    for label, readings in data.items():
        for region, indices in RANGES.items():
            for other in CONTROL:
                pairs = [(readings["clarinet", d, i], v)
                         for (k, d, i), v in readings.items()
                         if k == other and i in indices and ("clarinet", d, i) in readings]
                print(label, region, other, "pairs", len(pairs))
                for j, (cut, method) in enumerate(((EVEN, "estimate"), (.25, "ratios"))):
                    wins = sum(x[j] < y[j] for x, y in pairs)
                    correct = sum(x[j] < cut for x, _ in pairs)+sum(y[j] >= cut for _, y in pairs)
                    print(method, "wins", wins, "correct", correct, "of", 2*len(pairs))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    compare(args.cache, args.details)
