"""Certified inputs to the lower bound on hidden prime corners.

Run beside zeros_to_clock.py with python-flint 0.9.0 and NumPy.
The sorted list occupies about 9 MB. Only scalar Arb calculations
are used after the finite test for coincidences.
"""

import argparse
from fractions import Fraction
from pathlib import Path

import numpy as np
from flint import acb, arb, ctx

from zeros_to_clock import HEIGHT, load, verify_frequencies

COUNT = 1024
SINGLES = 2600
SCALE = 10**15


def nonresonance(table):
    """Exclude nontrivial signed relations with at most four summands."""
    integers = []
    for i, y in enumerate(table[:SINGLES], 1):
        u = acb.zeta_zero(i).imag
        assert abs(u-y) < arb("4e-9")
        nearest = (u*SCALE + arb(1)/2).floor().unique_fmpz()
        assert nearest is not None
        num = int(nearest)
        assert abs(u*SCALE-num) < arb(1)/2
        assert 0 < num < 2**62 and (not integers or num > integers[-1])
        integers.append(num)

    # One positive representative of every signed form of length 1 or 2.
    # Pairing opposite signs at the same index produces only the zero form.
    a = np.asarray(integers, dtype=np.int64)
    assert integers[-1] > 2*integers[COUNT-1]+2
    forms = np.empty(COUNT**2+SINGLES, dtype=np.int64)
    forms[:SINGLES] = a
    offset = SINGLES
    for i in range(COUNT):
        forms[offset:offset+i+1] = a[i]+a[:i+1]
        offset += i+1
        forms[offset:offset+i] = a[i]-a[:i]
        offset += i
    assert offset == len(forms)
    forms.sort()
    space = int(np.min(np.diff(forms)))
    assert forms[0] > 2 and space > 2
    print("Positive forms, least rounded separation, scale", offset, space, SCALE)


def second_moments(table):
    h = arb(3)/1000
    main = rest = counted_mass = arb(0)
    for i, y in enumerate(table):
        u = y + arb(0, arb("4e-9"))
        a = (u*h/2).sinc()**2
        if i < COUNT:
            main += a*a/2
        else:
            rest += a*a/2
        counted_mass += 2/(u*u+arb(1)/4)

    # Positive ordinates only. The identity counts both signs.
    mass = 2 + arb.const_euler() - (4*arb.pi()).log() - counted_mass
    tail_mass = mass*(1+arb(1)/(4*HEIGHT**2))/2
    tail = 8/h**4 * (4*arb(HEIGHT).log()/HEIGHT**2) * tail_mass
    print("Main variance", main)
    print("Remaining variance to cutoff", rest)
    print("Tail variance upper estimate", tail)
    assert main > 210
    assert rest + tail < arb(11)/5


def minorant():
    c = Fraction(1, 28)
    b, d, k = c-Fraction(7, 4), c+Fraction(7, 4), c+Fraction(21, 8)
    norm = (d-b)**2*(d-c)*(k-d)
    assert norm == Fraction(2401, 128)
    p = (-3-b*b-2*b*(k+c)-c*k-c*k*b*b)/norm
    assert p == Fraction(901036, 5764801)
    loss = Fraction(9, 8)*Fraction(11, 5)/210*Fraction(4, 7)**2
    bound = p - loss
    assert bound > Fraction(15, 100)
    print("Lower bound", bound, float(bound))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path)
    parser.add_argument("--reuse-isolation", action="store_true",
                        help="after running zeros_to_clock.py on the same file")
    args = parser.parse_args()
    ctx.prec = 96
    data = load(args.table)
    if not args.reuse_isolation:
        verify_frequencies(data)
    nonresonance(data)
    second_moments(data)
    minorant()
