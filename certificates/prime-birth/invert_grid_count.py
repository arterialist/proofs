#!/usr/bin/env python3
"""Independent estimate of the 4D lattice count by periodizing the inverse integral.

No zero data, wave coefficients or earlier count samples are inputs. Uses
python-flint (tested with 0.9.0). Run without -O to keep the interval checks.
See far-beyond-the-last-grid.md for the analytic error estimates.
"""
import csv
from math import factorial, prod
import sys

from flint import acb, arb, ctx

PERIOD, RATE = 720, 32
LENGTH = PERIOD*RATE
CUTOFF = 16*LENGTH
ORDER = 8
SIGMA = 3/8


def transform(s):
    z = 2**(-s)
    q = prod(1-z*2**j for j in range(5))
    kernel = q*factorial(16)/prod(s+j for j in range(17))
    return kernel*prod((s-j).zeta() for j in range(4))/(4*s).zeta()


def evaluate():
    step = 2*arb.pi()/PERIOD
    rows = [[acb(0)]*LENGTH for _ in range(ORDER+1)]
    mass = arb(0)
    for k in range(CUTOFF+1):
        if k % LENGTH == 0:
            print("frequency block", k//LENGTH, "of", CUTOFF//LENGTH, file=sys.stderr)
        it = acb(0, step*k)
        term = transform(SIGMA+it)*int(1 if k == 0 else 2)/PERIOD
        mass += abs(term)
        j = (-k) % LENGTH
        for n, row in enumerate(rows):
            row[j] = row[j]+term
            term = term*it/(n+1)
    print("absolute coefficient sum", mass, file=sys.stderr)
    return [acb.dft(row) for row in rows], mass


def run():
    ctx.prec = 160
    # Alias and frequency-cutoff estimates on 12 <= nominal log index <= 60.
    tail = 5*10**13*arb("15.25").exp()/(arb.pi()*arb("8.625")
                                       *(CUTOFF*2*arb.pi()/PERIOD)**arb("8.625"))
    alias = 10**14*arb("15.25").exp()/(arb("82.8").exp()-1)
    print("frequency tail", tail, "alias", alias, file=sys.stderr)
    assert tail+alias < arb("4.5e-12")
    rows, mass = evaluate()
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("step", "index", "estimate", "absolute_error_bound"))
    max_taylor = arb(0)
    for j in range(12*RATE, 60*RATE+1):
        y = arb(j)/RATE
        m = (y.exp()+arb(1)/2).floor().unique_fmpz()
        assert m is not None
        v = arb(m).log()
        assert v < 61
        displacement = v-y
        main = arb(0)
        for row in reversed(rows):
            main = main*displacement+row[j].real
        factor = (v/4).exp()
        main *= factor
        err = (abs(displacement)*2*arb.pi()*CUTOFF/PERIOD)**(ORDER+1)
        taylor = err*factor*mass/factorial(ORDER+1)
        max_taylor = max(max_taylor, taylor)
        written = main.str(18, radius=False)
        assert abs(main-arb(written))+taylor+tail+alias < arb("5e-12")
        out.writerow((j, m, written, "5e-12"))
    print("worst Taylor error bound", max_taylor, file=sys.stderr)


if __name__ == "__main__":
    run()
