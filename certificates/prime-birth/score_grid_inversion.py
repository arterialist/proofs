#!/usr/bin/env python3
"""Compare long grid counts to true integers, wave predictions and FFT peaks."""
import csv
from math import floor
from pathlib import Path

from flint import acb, arb, ctx
import numpy as np

from find_remainder_peaks import peaks

HERE = Path(__file__).resolve().parent
RATE = 32
FFT = 2**17


def read(name):
    with (HERE/name).open() as f:
        return list(csv.DictReader(f))


def trusted_integer(row):
    m = arb(int(row["index"]))
    return arb(int(row["integer"]))/(m**16*m**arb(".125"))


def check_peak_order(data, expected):
    # Compute amplitude enclosures. Handle input uncertainty separately
    # from the DFT to avoid needless growth in interval radii.
    w = [(arb(j)/(len(data)-1)).sin_pi()**2 for j in range(len(data))]
    total = sum(w)
    radius = 2*sum(wj*t.rad() for wj, t in zip(w, data))/total
    transform = acb.dft([acb(wj*t.mid()) for wj, t in zip(w, data)]
                        +[acb(0)]*(FFT-len(data)))
    step = 2*arb.pi()*RATE*4/FFT
    inside = list(range(floor(8/float(step))+1, floor(50/float(step))+1))
    assert (inside[0]-1)*step < 8 and inside[0]*step > 8
    assert inside[-1]*step < 50 and (inside[-1]+1)*step > 50
    amp = {i: 2*abs(transform[i])/total+arb(0, radius)
           for i in range(inside[0]-1, inside[-1]+2)}
    possible = [i for i in inside if not (amp[i] < amp[i-1] or amp[i] < amp[i+1])]
    # The next accepted peak is certain if its lower bound dominates both
    # neighbors and every other potential peak not already suppressed.
    spacing = floor(.9/float(step))
    assert spacing*step < arb(".9") and (spacing+1)*step > arb(".9")
    for loc, _ in expected:
        i = round(loc/float(step))
        assert i in possible and amp[i] > amp[i-1] and amp[i] > amp[i+1]
        assert all(amp[i] > amp[j] for j in possible if i != j)
        possible = [j for j in possible if abs(i-j) > spacing]
    return [step*round(loc/float(step)) for loc, _ in expected]


def run():
    ctx.prec = 160
    earlier = {128+int(r["step"])//2: r for r in read("lattice_profiles.csv")
               if r["dimension"] == "4" and int(r["step"]) >= 0 and int(r["step"]) % 2 == 0}
    observed = read("grid_long_range.csv")
    assert [int(r["step"]) for r in observed] == list(range(384, 1921))
    truth = {j: trusted_integer(r) for j, r in earlier.items() if j < 384}
    worst = arb(0)
    logs = []
    for row in observed:
        j = int(row["step"])
        m = int(row["index"])
        assert (arb(j/RATE).exp()+arb(".5")).floor().unique_fmpz() == m
        err = arb(row["absolute_error_bound"])
        assert row["absolute_error_bound"] == "5e-12"
        x = arb(row["estimate"])
        truth[j] = x+arb(0, err)
        logs.append(float(arb(m).log()))
        if j in earlier:
            assert int(earlier[j]["index"]) == m
            diff = abs(x-trusted_integer(earlier[j]))
            assert diff < err
            worst = max(worst, diff)
    print("counts checked", len(earlier)-256, "worst discrepancy", worst)
    waves = [r for r in read("lattice_waves.csv") if r["dimension"] == "4"]
    z = np.array(logs)
    normalized = np.array([float(truth[j]) for j in range(384, 1921)])
    pred = np.zeros(len(z))
    for row in waves:
        j = int(row["term"])
        c = complex(float(row["a_real"]), float(row["a_imag"]))
        if j <= 0:
            pred += c.real*np.exp((float(row["real_exponent"])-.125)*z)
        else:
            pred += 2*(c*np.exp(1j*float(row["angular"])*z)).real
        if j in (10, 30, 100, 300):
            print(j, "relative error", np.linalg.norm(normalized-pred)/np.linalg.norm(normalized),
                  "max absolute", max(abs(normalized-pred)))
    zeros = [v.imag for v in acb.zeta_zeros(1, 11)]
    assert zeros[-1] > arb("50.3")
    for end in (18, 32, 60):
        samples = [truth[j] for j in range(128, RATE*end+1)]
        chosen, _ = peaks(np.array([float(v) for v in samples]), RATE, 4)
        assert len(chosen) == 10
        resolved = check_peak_order(samples, chosen)
        matches = []
        for peak in resolved:
            for j, gamma in enumerate(zeros):
                delta = abs(peak-gamma)
                if delta < arb(".30"):
                    matches.append(j+1)
                else:
                    assert delta > arb(".30")
        assert len(set(matches)) == len(matches)
        print(end, "peaks", " ".join(f"{float(a):.5f}" for a in resolved))
        print(end, "matches", matches)


if __name__ == "__main__":
    run()
