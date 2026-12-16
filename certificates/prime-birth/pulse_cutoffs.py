"""Replay univariate threshold validation on R. Lyon's HTRU2 data.

Requires NumPy. No downloads. Supply the original UCI zip file.
"""

import argparse
import csv
import hashlib
from io import BytesIO, StringIO
from pathlib import Path
import subprocess
from zipfile import ZipFile

import numpy as np
from threshold_replay import Block, Errors, groups, leave_one_out


SIGNS = [-1, -1, 1, 1, 1, 1, -1, -1]
DIGEST = "ba442c076dd22a8952700f26e38499fc1806037dcf7bea0e125e6bfba393f379"
FRACTION = 4/(3*(2**(2/3)-1))
NAMES = ["training", "inverse_n", "cube", "leave_one_out"]


def read(path):
    blob = path.read_bytes()
    if hashlib.sha256(blob).hexdigest() != DIGEST:
        raise ValueError("Different archive from the protocol")
    with ZipFile(BytesIO(blob)) as z:
        # The pinned CSV uses carriage returns without line feeds.
        raw = z.read("HTRU_2.csv").replace(b"\r", b"\n")
    data = np.loadtxt(BytesIO(raw), delimiter=",")
    assert data.shape == (17898, 9) and np.isfinite(data).all()
    assert data[:, 8].sum() == 1639 and set(data[:, 8]) == {0, 1}
    return raw, data[:, :8]*SIGNS, data[:, 8].astype(np.int32)


def reference(raw, features, labels, binary):
    text = subprocess.run([str(binary.resolve())], input=raw,
                          stdout=subprocess.PIPE, check=True).stdout.decode()
    print(text, end="")
    seconds = np.zeros(2)
    count = 0
    for row in csv.DictReader(StringIO(text)):
        j, fn = int(row["column"])-1, int(row["fn"])
        sample = list(zip(features[:, j].tolist(), labels.tolist()))
        expected = Errors(*(int(row[field]) for field in Errors._fields))
        assert leave_one_out(sample, 1, fn) == expected
        if fn == 1:
            block = Block()
            for a, b in groups(sample):
                block = block.then(Block.group(a, b))
            assert block.loo_twice() == expected.doubled_loss()
        seconds += [float(row["slow_ms"])/1000, float(row["fast_ms"])/1000]
        count += 1
    assert count == 16
    print("Rows checked", count*len(labels), "kernel seconds", *seconds)


def population(t, y, fn):
    # scores t are dense consecutive integer codes starting at zero
    width = int(t.max())+1
    z = np.bincount(t[y == 0], minlength=width)
    p = np.bincount(t[y == 1], minlength=width)
    return np.r_[0, np.cumsum(fn*p-z)]+z.sum()


def summary(t, y, fn, pop, norm, partitions, verify=False):
    """Independent draws in the rows, whole groups tied at a score."""
    batch, n = t.shape
    r = np.arange(batch)
    order = np.argsort(t, axis=1, kind="stable")
    x = t[r[:, None], order]
    labels = y[r[:, None], order]
    valid = x[:, 1:] != x[:, :-1]
    delta = (1+fn)*labels-1
    huge = (fn+2)*n

    def levels(d):
        z = np.zeros((batch, n+1), dtype=np.int32)
        np.cumsum(d, axis=1, out=z[:, 1:])
        z[:, 1:-1][~valid] = huge
        return z

    value = levels(delta)
    best = value.min(axis=1)
    neg = n-labels.sum(axis=1)
    train = (best+neg)/n
    gap = value-best[:, None]
    lo = np.argmin(gap, axis=1)
    hi = n-np.argmin(gap[:, ::-1], axis=1)
    # Left extreme is strictly above the last rejected score, and the
    # right extreme includes every score from the first accepted onward.
    left = np.where(lo == 0, 0, x[r, lo-1]+1)
    right = np.where(hi == n, len(pop)-1, x[r, hi % n])
    truth = (pop[left]+pop[right])/(2*norm)
    positives = np.zeros_like(value)
    np.cumsum(labels, axis=1, out=positives[:, 1:])
    fp1 = np.argmax(gap <= 1, axis=1)
    fn0 = n-np.argmax(gap[:, ::-1] < fn, axis=1)
    fn1 = n-np.argmax(gap[:, ::-1] <= fn, axis=1)
    errors = np.array([neg-fp1+positives[r, fp1], positives[r, fn0],
                       neg-lo+positives[r, lo], positives[r, fn1]])
    loo = ((errors[0]+errors[2])+fn*(errors[1]+errors[3]))/(2*n)
    if verify:
        for i in range(min(4, batch)):
            assert tuple(errors[:, i]) == leave_one_out(list(zip(t[i], y[i])), 1, fn)
    # The complementary half-samples average out the starting cost.
    penalty = np.zeros(batch)
    for mask in partitions:
        prefix = np.zeros_like(value)
        np.cumsum(delta*mask[order], axis=1, out=prefix[:, 1:])
        suffix = value-prefix
        prefix[:, 1:-1][~valid] = huge
        suffix[:, 1:-1][~valid] = huge
        penalty += best-(prefix.min(axis=1)+suffix.min(axis=1))
    penalty /= n*len(partitions)
    assert (penalty >= 0).all()
    results = np.stack([train, train+2*penalty, train+FRACTION*penalty, loo], axis=1)
    # At a fixed reference cutoff the sample error minus population
    # error has mean zero. Removing it reduces Monte Carlo noise in bias.
    fixed = int(pop.argmin())
    mistakes = np.where(labels == 0, x >= fixed, fn*(x < fixed))
    control = mistakes.mean(axis=1)-pop[fixed]/norm
    return results-truth[:, None], control[:, None], truth


def run(features, labels, output, sizes=(128, 512, 2048), reps=1024):
    rng = np.random.Generator(np.random.PCG64(20261217))
    rows = []
    batch = 64
    num = len(labels)
    ranks = np.stack([np.unique(column, return_inverse=True)[1].ravel()
                      for column in features.T], axis=1)
    assert reps % batch == 0
    for n in sizes:
        # The same rows and random half-splits are used for each score.
        indices = rng.integers(num, size=(reps, n))
        masks = [rng.permutation(n) < n//2 for _ in range(8)]
        for col, scores in enumerate(ranks.T):
            for fn in (1, 10):
                pop = population(scores, labels, fn)
                norm = num/(num+(fn-1)*int(labels.sum()))
                blocks = []
                for start in range(0, reps, batch):
                    take = indices[start:start+batch]
                    blocks.append(summary(scores[take], labels[take], fn, pop,
                                          num, masks, start == 0))
                raw, control, truth = (np.concatenate(values, axis=0)*norm
                                       for values in zip(*blocks))
                bias = (raw-control).mean(axis=0)
                mc = (raw-control).std(axis=0, ddof=1)/np.sqrt(reps)
                rms = np.sqrt((raw**2).mean(axis=0))
                rows.append([n, col+1, fn, truth.mean(), *bias, *mc, *rms])
    if output:
        with output.open("x", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["n", "column", "fn", "mean_truth"]+
                       [stat+"_"+v for stat in ("bias", "mc", "rms") for v in NAMES])
            w.writerows(rows)
    print("Each group in order", *NAMES)
    print("size | mean absolute bias by cell | root mean squared prediction error")
    rows = np.array(rows)
    for size in [*sizes, 0]:
        d = rows[rows[:, 0] == size] if size else rows
        print(size or "all", *(f"{v:.7f}" for v in np.abs(d[:, 4:8]).mean(axis=0)),
              "|", *(f"{v:.7f}" for v in np.sqrt((d[:, 12:]**2).mean(axis=0))))


def synthetic():
    rng = np.random.default_rng(2026)
    x = rng.integers(12, size=(97, 3))
    y = (rng.random(97) < x[:, 0]/12).astype(np.int32)
    run(x, y, None, sizes=(16, 32), reps=128)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, nargs="?")
    parser.add_argument("--direct", type=Path)
    parser.add_argument("--simulate", action="store_true")
    parser.add_argument("--save", type=Path)
    args = parser.parse_args()
    if not args.archive:
        synthetic()
    else:
        contents, x, y = read(args.archive)
        if args.direct:
            reference(contents, x, y, args.direct)
        if args.simulate:
            run(x, y, args.save)
